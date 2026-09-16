# Diversity study: why 100 stories landed in the same places, and what changed

Five runs of 100 cold-start stories, each written by an independent Haiku agent that read `SKILL.md` and `PROMPT.md` and was asked for one story with no further instruction. Each run used a different prompt version. The stories, the prompt versions, the tag sheets, and the metrics script are in this folder.

| run | prompt | stories | tags |
|---|---|---|---|
| run1 | v1.0.0 (the original) | `stories/run1-v1.0.0/` | `tags/run1-opus-tags.csv`, `tags/run1-manual-tags.csv` |
| run2 | v2.0.0 | `stories/run2-v2.0.0/` | `tags/run2-opus-tags.csv` |
| run3 | v2.1.0 | `stories/run3-v2.1.0/` | `tags/run3-opus-tags.csv` |
| run4 | v2.2.0 | `stories/run4-v2.2.0/` | `tags/run4-opus-tags.csv` |
| run5 | v2.3.0 (shipped) | `stories/run5-v2.3.0/` | `tags/run5-opus-tags.csv` |

Tags were assigned by an Opus annotator per run using the fixed rubric in `tags/RUBRIC.md` (setting, narrator position, main relation, occasion, tone, ending, and a few yes/no flags). Lexical counts come from `analyze.py`, which runs regexes over the raw stories. Run it from this folder with `python3 analyze.py` (it reads `stories/runN-*/NNN.md` and `tags/runN-opus-tags.csv`).

## 1. The clustering was real

Under the original prompt, 100 independent agents converged on one story. Read side by side, run1 groups like this:

| group | stories (of 100) | shape |
|---|---|---|
| A. The commuter who notices | ~45 | First-person passenger or platform worker; a stranger who appears at the same time every day; one day the stranger is gone or leaves an object; the narrator returns to the routine. |
| B. The night post | ~20 | Parking attendant, security desk, night cleaner, hotel desk, mail room; fluorescent light, hum of a machine; a regular stops coming. |
| C. The office of small papers | ~13 | Lost-and-found, claims desk, print room; a form or an object is filed wrong on purpose. |
| D. The diner or café regular | ~10 | The same booth at the same clock time for years; the order is wrong once. |
| E. Everything else | ~12 | A library, a stairwell, a garage, a school corridor. |

The tags say the same thing in numbers. Setting: transit 45, office 13, garage 10. Narrator: service provider 39, stranger who observes 35. Main other person: a stranger 50. Tone: elegiac 69, comic 0. Ending: returns to routine 36. Seventy stories name a weekday, forty-eight of them Tuesday; fifty-six give a clock time, and thirty-four of those end in :47. Sixty-three narrators say how many years they have done this. Only nineteen narrators do anything that changes another person's situation. The median story has one line of dialogue. Eleven pairs share a title, and Marcus turns up in fourteen stories.

## 2. What in the wording did it

Every attractor traces back to a phrase in v1.0.0. None of them was an instruction to write that story; each was an example, a negation, or a gap that Haiku filled with its most probable story.

- **The avoid-list primed its own opposite.** "Avoid the typical cozy café, the bohemian bookstore, or the laundromat" put three interiors in the model's mind and told it to look elsewhere. The nearest "elsewhere" to a café is a diner; the nearest non-interior is the street and the platform. Negations name the pole they forbid.
- **One noun did the casting.** The setting line listed "streets, transportation, buildings, sounds". Of those four, only transportation names a scene with people in it, so the model took it. Forty-five transit stories came from one word.
- **The signal examples were copied, not imitated.** "Clock exactly 4 minutes slow", "routine that fails on the least significant day", "a barely audible hum that appears where it shouldn't", "a color that only exists in reflections" were offered as orientative examples. Haiku reproduced them nearly verbatim: :47 timestamps, hums in twenty-five stories, fluorescence in twenty-five, a routine that fails in twenty-nine. A concrete example in a prompt is a premise, whatever the prompt calls it.
- **The axis lists leaned one way.** "Memory↔forgetting, routine↔unexpected, beginning↔farewell, waiting↔urgency": three of the four families' first examples are about loss and time, and Haiku takes the first item in a list far more often than the fifth. The secret story became elegy by default, so the visible story became a farewell.
- **Nothing asked the narrator to act, or anyone else to speak.** The prompt asked for a "significant moment" and a "residue", and said nothing about the narrator doing anything or another person wanting anything. A watcher at a window is the cheapest way to satisfy that, so the narrator watched, and the other person was a stranger with no lines.
- **Nothing chose the people before the mood.** The prompt went straight from "first person, unnamed city" to the secret story. With no occasion, no other people, and no time of day settled first, the model settled them from its prior, and its prior is one story.

The same mechanism repeated at every later iteration, which is the most useful thing this study found: each new concrete example added to the prompt became the next cluster. v2.0.0 mentioned "a wedding-dress alteration" and "a piano tuner" as examples of a corner of the city; run2 has twenty-three sewing stories and eight piano stories. v2.1.0 moved those examples to the middle of the list; run3 still had nineteen and seven. v2.2.0 removed them; run4 still had fourteen and three, because "a garment" and "a piece of music" survived in the vehicle list and "a wedding" sat second in the occasion list. Position in a list matters less than presence.

## 3. What was tried, run by run

**v2.0.0 (run2).** Added a casting step (world, occasion, other people, names, time, tone), asked the narrator to act and for one exchange of dialogue between people who want different things, broadened the axis families, and abstracted the signal examples. It fixed the plot: median dialogue went from 1 to 11 lines, narrators who act from 19 to 53, the transit cluster from 55 to 22 stories, :47 from 34 to 14. It also created new clusters. The casting step's own examples (a tailor's, a pharmacy, a piano tuner, "a customer of years") made 86 narrators service providers, 87 main others their clients, and 87 stories about a regular of years. "Aim for 3,000 to 3,900 characters; use most of that room" pushed 28 stories over the hard limit. "The Last" opened 21 titles.

**v2.1.0 (run3).** Lowered the target length, reordered the examples, told the model that a story told by the one being served is as natural as one told by the one serving, and made comedy explicit in the tone list. Service providers dropped only to 78, elegiac to 62, and 36 stories still ran over 4,000 characters. Moving an example does not remove it.

**v2.2.0 (run4).** Put the narrator's position first ("who in the room has the most to lose"), removed the strong attractor examples from the place list, required the occasion to come from a different sphere of life than the place (a family matter in a workplace, a money matter at a family table), and gave a method for names (each from somewhere specific in that person's life). Duplicate titles fell to 4 pairs and sewing to 14, but service providers were still 68, elegiac 60, Rosa and Marcus and Mrs. Chen still led the cast, and 40 stories ran over the limit. "Most to lose" was read as "the professional whose livelihood is on the line", and character counts were being estimated, not counted.

**v2.3.0 (run5, shipped).** Four changes, all of them positive rules that give the model something else to generate, rather than something to avoid:

1. **Occasion first, and the narrator is the person it is happening to.** "The one being married, examined, interviewed, evicted, tested, promoted, sued, bet against, apologized to, picked up, or fed." The service worker remains available when the occasion is the worker's own (a first day, a promotion, a mistake to be covered). This is the change that moved the narrator: service providers went from 68 to 9, customers and family members from 14 to 81.
2. **A part of the world, decided but unnamed.** "The city is never named, but it is somewhere. Decide which region of the world it is in, treating every inhabited region as equally likely, and let everything that follows be that region's: the names, the foods, the prices and currency, the weather, the paperwork, the sports, the faiths, the slang." This is what finally moved the names. Marcus went from 29 to 6 stories, Mrs. Chen from 16 to 1; the cast is now Priya, Zainab, Miguel, Henrique, Somchai, Dorcas, Feroz. It also dissolved the generic Anglo-American city that every earlier run defaulted to, because a generic city has no particulars and the skill's whole method depends on particulars.
3. **Length in words, counted.** "Between 450 and 600 words, title included. That is roughly 2,600 to 3,400 characters, and the hard limit is 4,000 characters. Count before you finish." The "use most of that room" line was removed from `SKILL.md`. Stories over 4,000 characters went from 40 to 0; the mean is 2,840.
4. **Two smaller rules.** "Decide how long the narrator has known this place and these people: anywhere from a few minutes to a lifetime, with a first visit as natural as a habit of years." And "Choose the title last, from a thing handled, a price paid, or a phrase said in the story." Titles beginning "The Last" went from 16 to 6.

## 4. Numbers across the five runs

Lexical counts (stories matching, out of 100):

| metric | v1.0.0 | v2.0.0 | v2.1.0 | v2.2.0 | v2.3.0 |
|---|---|---|---|---|---|
| transit vocabulary | 55 | 22 | 19 | 27 | 18 |
| garage / parking | 16 | 4 | 4 | 16 | 11 |
| fluorescent | 25 | 8 | 14 | 10 | 7 |
| hum | 25 | 12 | 18 | 12 | 7 |
| weekday named | 70 | 68 | 83 | 76 | 67 |
| Tuesday | 48 | 39 | 33 | 42 | 24 |
| clock time N:NN | 56 | 29 | 18 | 30 | 11 |
| time ending :47 | 34 | 14 | 7 | 8 | 4 |
| "three years" | 31 | 25 | 28 | 21 | 18 |
| Marcus / Marco | 15 | 46 | 36 | 29 | 11 |
| Chen | 7 | 30 | 10 | 27 | 2 |
| sewing / dress vocabulary | 4 | 23 | 19 | 14 | 7 |
| piano / luthier | 1 | 8 | 7 | 3 | 2 |
| pharmacy | 5 | 18 | 8 | 6 | 8 |
| laughter / joke word | 8 | 10 | 17 | 14 | 21 |
| ending returns to ritual | 21 | 23 | 20 | 21 | 13 |
| duplicate titles (stories sharing one) | 11 | 17 | 13 | 4 | 8 |
| titles starting "The Last" | 4 | 21 | 12 | 16 | 6 |
| mean length (characters) | 2004 | 3714 | 3691 | 3915 | 2840 |
| over 4,000 characters | 0 | 28 | 36 | 40 | 0 |
| under 2,000 characters | 59 | 1 | 0 | 0 | 0 |
| first-person opening | 100 | 100 | 96 | 97 | 99 |

Tags (Opus annotator, same rubric; entropy in bits, top-1 share is the largest category):

| dimension | v1.0.0 | v2.0.0 | v2.1.0 | v2.2.0 | v2.3.0 |
|---|---|---|---|---|---|
| setting: entropy / top-1 | 2.61 / transit 45 | 3.05 / retail 29 | 2.87 / retail 33 | 3.07 / retail 28 | 2.84 / retail 38 |
| narrator position: entropy / top-1 | 2.06 / service 39 | 0.85 / service 86 | 1.13 / service 78 | 1.54 / service 68 | 1.84 / customer 42 |
| narrator is a service provider | 39 | 86 | 78 | 68 | 9 |
| main other person: entropy / top-1 | 2.09 / stranger 50 | 0.77 / client 87 | 1.40 / client 72 | 1.58 / client 64 | 1.85 / family 44 |
| occasion: entropy / top-1 | 2.85 / routine break 29 | 3.08 / farewell 22 | 2.77 / transaction 42 | 2.90 / transaction 29 | 3.03 / other 24 |
| tone: entropy / elegiac | 1.41 / 69 | 1.75 / 57 | 1.56 / 62 | 1.74 / 60 | 2.00 / 41 |
| ending: returns to routine | 36 | 43 | 45 | 50 | 12 |
| regular of years (explicit count) | 63 | 87 | 75 | 73 | 64 |
| exact clock time | 75 | 73 | 75 | 78 | 56 |
| narrator acts on someone else | 19 | 53 | 38 | 41 | 22 |
| median dialogue lines | 1 | 11 | 15 | 16 | 12 |
| top names | Marcus 14, Mrs. Chen 4 | Marcus 29, Mrs. Chen 18 | Elena 23, Marcus 20 | Rosa 19, Marcus 18, Mrs. Chen 16 | Rosa 18, Maria 7, Lucia 7 |

Two readings of that table. First, v2.0.0 improved the plot but concentrated the cast: it is the least diverse run on narrator position and relation, which is why the intermediate versions were not kept. Second, v2.3.0 is the most spread on narrator, relation, tone, and names, keeps most of v2.0.0's gains in dialogue, and is the only version that respects the length limit. "Narrator acts" fell back to 22 under v2.3.0; the rubric counts only interventions that change another person's situation, and a narrator who is the subject of the day (the one being examined, interviewed, buried) acts on their own situation more often than on someone else's. The stories were read for this and the narrators are not passive; the flag measures something narrower than it sounds.

## 5. What is still clustered, and what was left alone

- **Retail counters and market stalls** are still the most common setting (38 of 100 by the annotator's grouping, which puts salons, cafés, bakeries, and market stalls in one bucket). The region rule pulls toward markets and food, because food is the easiest particular to render. The place list already treats eleven groups as equally likely; adding more examples would only seed new attractors, so this is left as is.
- **Rosa** replaced Marcus as the most frequent name (18 stories). It comes with the Latin American and Iberian regions the model now picks often. The naming rule asks for a specific source per name; a per-region name prior is what remains.
- **Weekday named** stays near 70 because the prompt asks for the day of the week. Tuesday fell from 48 to 24.
- **The city's name.** With a region decided, 15 to 20 stories in run5 name their city (São Paulo, Lisbon, Lagos, Hanoi) against the "never named" rule. The shipped v2.3.0 adds one clause after run5 was written: "let a street, a market, a dish, or a currency carry the place on the page while the city's own name stays unsaid." That clause was not part of the run5 sample and is the only untested wording in the shipped prompt.
- **Region spread.** By a rough cue count (currencies, kin terms, dishes), run5 spans South and Southeast Asia, Latin America, the Middle East, Europe, and West Africa, where runs 1 to 4 were a generic city with East Asian and South Asian names dropped in. The count is a heuristic and is not in the tables above.

## 6. Method notes and caveats

- Each story was a cold start: a fresh Haiku agent, the two skill files, and one instruction to write and save a story. No agent saw another agent's story or any note about diversity.
- The tag rubric was fixed before tagging began; each run was tagged by one Opus annotator, and runs 3 and 4 were resumed by a second annotator after a rate-limit interruption, reading the first annotator's rows to match standards. Category boundaries (what counts as a retail counter, what counts as acting) shift a little between annotators, so differences of a few points between runs are noise; differences of twenty or more are not.
- The regex counts are deliberately blunt (a story "mentions a mother" if the word appears once). They are there to catch verbatim tics, not to grade stories.
- Run5 has one story in third person out of 100; runs 3 and 4 had three or four each.
- Quality was checked by reading, not scored. A dozen run5 stories read in full hold the two-plane structure, the dialogue of conflicting wants, and the residue ending; several are better than anything in run1 because the narrator has something at stake.

## 7. The principle, for the next edit

Every cluster in this study came from something the prompt said, and no cluster was removed by telling the model what to avoid. What removed clusters was giving the model a different decision to make first (the occasion, the region, the person it is happening to) and stating that every option is equally likely. When the skill next needs adjusting, add a decision, not an example, and check a hundred cold starts before trusting the change.
