import re, glob, os, sys, csv, math, collections

BASE = os.path.dirname(os.path.abspath(__file__))

def run_dir(run):
    # accepts either <BASE>/<run>/ or <BASE>/stories/<run>-<version>/
    if os.path.isdir(os.path.join(BASE, run)): return os.path.join(BASE, run)
    m = sorted(glob.glob(os.path.join(BASE, 'stories', run + '-*')))
    return m[0] if m else None

def tags_path(run):
    for cand in (os.path.join(BASE, 'tags', run + '.csv'), os.path.join(BASE, 'tags', run + '-opus-tags.csv')):
        if os.path.exists(cand): return cand
    return None

def lexical(run):
    files = sorted(glob.glob(os.path.join(run_dir(run), '*.md')))
    texts = {os.path.basename(f): open(f, encoding='utf-8').read() for f in files}
    n = len(texts)
    def count(pat, flags=re.I):
        rx = re.compile(pat, flags)
        return sum(1 for t in texts.values() if rx.search(t))
    checks = [
        ("platform|train|subway|metro|\\bbus\\b|tram|depot|station|escalator|turnstile|commut", "transit vocabulary"),
        ("garage|parking", "garage/parking"),
        ("fluorescent", "fluorescent"),
        ("\\bhum(s|med|ming)?\\b", "hum"),
        ("\\b(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)s?\\b", "weekday named"),
        ("\\bTuesdays?\\b", "Tuesday"),
        ("\\b\\d{1,2}:\\d{2}\\b", "clock time N:NN"),
        ("\\d:47\\b", "time ending :47"),
        ("(three|3) years", "'three years'"),
        ("\\bMarcus\\b|\\bMarco\\b|\\bMarcos\\b|\\bMarko\\b", "Marcus/Marco"),
        ("\\bChen\\b", "Chen"),
        ("\\bMaya\\b", "Maya"),
        ("\\bElena\\b", "Elena"),
        ("\\bSofia\\b|\\bSophia\\b", "Sofia"),
        ("\\bDavid\\b", "David"),
        ("\\bRita\\b", "Rita"),
        ("Sacramento|Vancouver|Portland|Toronto", "daughter-in-another-city places"),
        ("\\bseam|\\bhem\\b|\\bstitch|alteration|tailor|wedding dress|\\bgown", "sewing/dress vocabulary"),
        ("piano|tuning|luthier|violin", "piano/luthier vocabulary"),
        ("pharmac|prescription|refill", "pharmacy vocabulary"),
        ("bakery|dough|loaves|croissant|sourdough", "bakery vocabulary"),
        ("(mother|mom)\\b", "mother mentioned"),
        ("(I('ll| will) (come|be) back|next (Tuesday|Wednesday|Thursday|week)|same time tomorrow)", "ending returns to ritual"),
        ("\\bha ha\\b|laugh|joke|grin|snort", "laughter/joke word"),
    ]
    out = {label: count(pat) for pat, label in checks}
    titles = collections.Counter(t.splitlines()[0].strip() for t in texts.values())
    out['duplicate titles (stories sharing a title)'] = sum(v for v in titles.values() if v > 1)
    out['titles starting "The Last"'] = sum(v for k, v in titles.items() if k.startswith('The Last'))
    out['titles with clock time'] = sum(v for k, v in titles.items() if re.search(r'\d:\d\d', k))
    lens = [len(t) for t in texts.values()]
    out['mean length (chars)'] = sum(lens)//len(lens)
    out['stories over 4000 chars'] = sum(l > 4000 for l in lens)
    out['stories under 2000 chars'] = sum(l < 2000 for l in lens)
    # first-person check on the first 400 chars of body
    fp = 0
    for t in texts.values():
        body = t.split('\n', 1)[1] if '\n' in t else ''
        head = body[:500]
        if re.search(r"\bI\b|\bI'|\bmy\b|\bme\b", head): fp += 1
    out['first-person opening'] = fp
    return n, out

def entropy(counter):
    tot = sum(counter.values())
    return -sum((v/tot)*math.log2(v/tot) for v in counter.values() if v)

def tags(run):
    p = tags_path(run)
    if not p: return None
    rows = list(csv.DictReader(open(p, encoding='utf-8')))
    res = {}
    for col in ['setting_category','narrator_position','main_other_relation','occasion','tone','ending']:
        c = collections.Counter(r[col].strip() for r in rows)
        top = c.most_common(3)
        res[col] = {'n': len(rows), 'top': top, 'entropy_bits': round(entropy(c),2), 'top1_share': round(top[0][1]/len(rows),2)}
    for col in ['weekday_named','exact_clock_time','regular_of_years','narrator_acts']:
        res[col] = sum(1 for r in rows if r[col].strip().lower()=='yes')
    dl = [int(r['dialogue_lines']) for r in rows if r['dialogue_lines'].strip().isdigit()]
    res['median_dialogue_lines'] = sorted(dl)[len(dl)//2] if dl else None
    names = collections.Counter()
    for r in rows:
        for nm in r['names'].split(';'):
            nm = nm.strip()
            if nm and nm.lower() != 'none': names[nm] += 1
    res['top_names'] = names.most_common(8)
    return res

if __name__ == '__main__':
    runs = sys.argv[1:] or ['run1','run2','run3','run4','run5']
    lex = {r: lexical(r) for r in runs if run_dir(r)}
    labels = list(next(iter(lex.values()))[1].keys())
    print("LEXICAL METRICS (stories matching, out of n)")
    print(f"{'metric':46s}" + "".join(f"{r:>10s}" for r in lex))
    print(f"{'n':46s}" + "".join(f"{lex[r][0]:>10d}" for r in lex))
    for lab in labels:
        print(f"{lab:46s}" + "".join(f"{lex[r][1][lab]:>10}" for r in lex))
    print()
    for r in runs:
        t = tags(r)
        if not t: 
            print(f"[{r}] no tags yet"); continue
        print(f"TAGS {r} (n={t['setting_category']['n']})")
        for col in ['setting_category','narrator_position','main_other_relation','occasion','tone','ending']:
            d = t[col]
            print(f"  {col:22s} entropy={d['entropy_bits']:>4} top1={d['top1_share']:.2f}  top3={d['top']}")
        for col in ['weekday_named','exact_clock_time','regular_of_years','narrator_acts','median_dialogue_lines']:
            print(f"  {col:22s} {t[col]}")
        print(f"  top names            {t['top_names']}")
        print()
