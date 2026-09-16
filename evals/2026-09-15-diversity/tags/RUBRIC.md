# Story tagging rubric

Tag EVERY story file in the given directory (files 001.md ... 100.md; some numbers may be missing). Read each file in full. Output ONE CSV row per story to the output path given, with this exact header and column order:

id,title,setting_category,narrator_position,main_other_relation,occasion,tone,ending,weekday_named,exact_clock_time,regular_of_years,narrator_acts,dialogue_lines,names,one_line_summary

Column definitions (choose exactly one value from the allowed set for categorical columns):

- id: the file number, e.g. 001
- title: first line of the file
- setting_category (where most of the action happens):
  transit | garage_parking | retail_counter | workshop_trade | food_kitchen | medical_care | office_bureaucracy | home_domestic | school_education | religious | sport_leisure | street_public | night_post_building | arts_performance | law_court | other
  (retail_counter = shop, salon, pharmacy counter, laundromat, café/bar, dry cleaner, tailor's counter; workshop_trade = luthier, repair shop, printing, locksmith, sewing room, mechanic; food_kitchen = bakery/restaurant kitchen line; night_post_building = security desk, cleaner, lobby desk, hotel night desk)
- narrator_position (what the narrator is to the other people in the story):
  service_provider | customer_client | coworker_apprentice | family_member | friend_lover | stranger_observer | other
- main_other_relation (the most important other character's relation to the narrator):
  client_customer | coworker_boss | family | friend_lover | ex_partner | stranger | none
- occasion (what kind of event the story is built on):
  farewell_last_time | death_grief | routine_break | service_transaction | lesson_apprenticeship | wedding_celebration | dispute_conflict | reunion | medical_event | found_object | uncanny | other
- tone: elegiac | warm | comic | tense | dry | bleak | other
- ending: returns_to_routine | someone_departs | narrator_decides | open_question | other
- weekday_named: yes if any weekday (Monday..Sunday) is named, else no
- exact_clock_time: yes if a clock time like 6:47 or 2 p.m. or "eleven o'clock" appears, else no
- regular_of_years: yes if a character has been coming/working/doing the same thing for a stated number of months or years (e.g. "for three years", "every Tuesday for a decade"), else no
- narrator_acts: yes if the narrator makes a choice or takes an action that changes what happens to someone else in the story (beyond watching, noticing, or returning), else no
- dialogue_lines: integer count of lines of quoted spoken dialogue (count each quoted utterance)
- names: all proper first names and surnames of characters, separated by semicolons (e.g. "Marcus;Mrs. Chen;Maya"); write none if there are none
- one_line_summary: at most 15 words, no commas (use semicolons instead)

Rules: read every file; do not skip; wrap the title and summary in double quotes if they contain commas; write the CSV with a plain text write; output nothing else to the file. When done, reply with the number of rows written and the three most common values in setting_category.
