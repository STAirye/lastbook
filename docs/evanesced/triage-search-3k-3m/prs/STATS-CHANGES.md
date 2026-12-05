# Statistics rewrite of parts 2-8: what changed (local note, not for posting)

Sources: `eval-main/pN_vs_pN-1_<mode>.json|txt` (paired), `eval-main/pN_<mode>_ci.txt`, `eval-main/p7meaning_vs_p7words_keyword`, `eval-main/p7_vs_p7noguard_keyword`, `eval-main/p7noguard_vs_p6_keyword`,
`eval-main/p8meaning_vs_p8words_keyword`, per-question rows in `eval-main/pN_<mode>.json`, part 1 in `eval-pr1-main/gpu_keyword.json` and `cpu_hybrid.json`.
Old drafts: `backup-before-stats/`. Every interval is a Wilson 95% interval (`stats.wilson`); every p is `stats.mcnemar_p`, exact, two-sided, uncorrected.
In the tables "+" = a question that got better, "-" = got worse (for "no useful page" an improvement is yes -> no).

Verified from the rows: parts 4 and 6 changed 0 of 3,258 questions in both modes; part 5 changed 3 (glued "mybbyisntbreathing", #128 "he has no puls what do i do", list 1 "cant find a puls on her neck), the same 3 in both modes.
Part 3's corrector leaves 332 of the 333 clean questions of the triage, #128, #154 and #241 sets with the same 8 results; the one that changed is #154's "he swallowed pool water and now he's coughing" (same useful count).

## Part 2 (sections)
- Hybrid red first useful: 88 -> 91 (old) -> **88 -> 90** (+3/-1, p 0.625). Keyword 58 -> 59 (+1/-0, p 1.0), unchanged. Source p2_vs_p1_*.
- Hybrid red mean useful 5.11 -> 5.27 (old) -> 5.13 -> 5.26 (+0.13; -0.01 to +0.27); no useful page (red, hybrid) 5 -> 8 (old) -> 5 -> 7.
- Whole books (computed from the rows' titles and the 351 long pages' titles read from the scratch sections file; keyword reproduces the old numbers exactly):
  Modern Machine-Shop in the top 8 of 362: keyword 25 -> 4 (unchanged), hybrid 26 -> 3 (old) -> **26 -> 0**; any whole book keyword 106 -> 87 (unchanged; lost by 70, gained by 51, p 0.101, not significant), hybrid 77 -> 58 (old) -> **77 -> 35**;
  places taken keyword 286 -> 146 (unchanged), hybrid 145 -> 93 (old) -> **145 -> 47**. The 253-clean-question breakdown of these counts was dropped (kept only all 362).
- Removed the sentence "the author's fork measured 25 -> 6 / 26 -> 1" (a rerun now measures it).
- Old 20-row table replaced by red / clean (253) / typo versions rows; other sets summarised by "smallest p among all yes/no comparisons" (keyword 0.25, hybrid 0.0703, none significant). #154 clean count hybrid 177 -> 176 (was 177 -> 177); conversations hybrid 3.98 -> 4.15 (old) -> 4.00 -> 4.15 (+0.15; -0.04 to +0.40).
- "Where a count went down": hybrid red questions that lost all useful pages, 3 (old) -> 2 ("his finger got cut off", "someone is breaking into my house"). The keyword examples are unchanged (keyword results are the same as before).

## Part 3 (typos)
- Hybrid before-values moved slightly with the main-indexer index: red mean 5.27 -> 5.26; typo versions mean 3.44 -> 5.62 (old) -> **3.47 -> 5.65**; first useful 49 -> 86 -> **50 -> 86**; top 3 75 -> 99 -> **75 -> 98**.
  #128 typos hybrid mean 4.72 -> 5.92 -> **4.72 -> 6.00**; #154 typos hybrid mean 4.22 -> 5.41 -> **4.19 -> 5.41**, top 3 24 -> 27 -> **24 -> 28**; #154 clean useful count hybrid 177 -> 179 -> **176 -> 179**.
- Keyword typo versions unchanged: 2.21 -> 4.76 (+2.55; +1.97 to +3.10), first useful 30 -> 65 (+38/-3, p 1.05e-8), none 54 -> 19 (p 5.5e-10).
- Glued: "of 18 found no page before" -> now "no useful page 18 -> 3 (keyword), 12 -> 1 (hybrid); no page at all 18 -> 2 (keyword)". "Of 6 everyday ones, 0 -> 4 in the top 3" -> "of the 6 (4 have a right page): 0 -> 4 of 4 keyword (p 0.125), 2 -> 3 of 4 hybrid". First useful keyword 0 -> 11 and hybrid 1 -> 14 of 18 are unchanged.
- "15 of 109 typo versions got fewer useful pages" -> **6 (keyword), 8 (hybrid)**; "each one was corrected right except tooth nocked out" is now labelled as checked by hand on the earlier fork run (I could not recheck corrections for the new losses).
- Removed: fork sentence "2.23 -> 4.72"; the claim that one clean #154 question lost a top-3 place in hybrid (now unchanged, 29 -> 29).
- New: lists - red lines with no page at all keyword: list 1 25 -> 0 (p 6e-8), list 2 11 -> 0 (p 0.00098), list 3 (held out) 5 -> 0 (p 0.0625, not significant).
- Kept as they were (not recomputable here): English-words-bent table (40/49/47/6 -> 3/1/0/0), "4 left on purpose", fork 35 -> 0 / 46 -> 0, "50 Spanish lines changed before the fix", "none of 2,926 taken for another language", the "corrector changes 0 of 253 clean, 100 of 109 typo versions, all 32 of #154's" counts.

## Part 4 (encyclopedias)
- Scorer: 0 of 3,258 changed, red first useful 59 -> 59 keyword, 90 -> 90 hybrid.
- Encyclopedia numbers are unchanged and still "measured on the author's fork"; Wilson intervals added to each count out of n (92 of 253 (36%; 31-42) -> 146 (58%; 52-64) etc., colour sizes 131/58/64 verified from the rows).
- Not computable: a paired test or interval for the change itself (that run's per-question results are not in the files).

## Part 5 (confidence)
- Scorer: red first useful unchanged (0 changed); new section "3 questions changed": mybbyisntbreathing keyword 0 -> 8, hybrid 0 -> 5 (same as before); #128 puls hybrid 0 -> 2; list 1 puls other pages. Glued urgent first useful 11 -> 12 (kw), 14 -> 15 (hybrid) of 18, #128 typos hybrid 20 -> 21 of 25, none significant.
- Fork numbers unchanged, with intervals added where a count out of n is given: 5 of 216 (2%; 1-5), 2 of 51 (4%; 1-13), 16 of 51 (31%; 20-45), 81 of 218 (37%; 31-44), 218 of 218 (100%; 98-100). Labelled list 1 in-sample (idioms bullet and the 690-line list).
- Not computable: AUC, buttons rates, urgent-words figures (the scorer reports the urgency check as n/a before part 7).

## Part 6 (runner)
- Scorer: 0 of 3,258 changed; red first useful 59 -> 59 / 90 -> 90. Runner timing/memory (0.2 s, 66 MB, 5.3 ms) unchanged, now labelled "measured on the author's fork".

## Part 7 (urgency)
- Words-only red flagged: list 1 340/343, list 2 **230 -> 231**/249, list 3 173/199 (the old table had 230 for list 2); words + meaning 341, 243, 188 (unchanged); red missed 0.6 / 2.4 / 5.5% (unchanged).
- Red caught only by the meaning check: 1, **13 -> 12**, 15.
- "Meaning only" row of the old table (297/210/162 etc.) dropped (not rerun; the text keeps "alone misses 13-19%" labelled fork).
- List 4: English red 58 of 65 (89%; 79-95) with meaning, 54 of 65 words only (unchanged); **Spanish red 12 of 45 "as typed" (old) -> 7 of 45 (16%; 8-29) words only, 12 of 45 (27%; 16-41) with meaning** (p 0.0625). 43 of 45 with English words stays fork-only (96%; 85-99).
- Undertriage target (Wilson lower bound >= 95%): list 1 met (97.5% words, 97.9% with meaning); list 2 not met (88.9%; 94.8% with meaning although 243/249); list 3 not met (81.5%; 90.4%); list 4 not met.
- Red recall list 3 (held out): 173/199 (87%; 82-91) -> 188/199 (94%; 90-97), +15/-0, p 6.1e-5. Green flagged: list 1 76 -> 104 of 243; list 2 127 -> 147 of 246; list 3 154 -> 173 of 254; list 4 32 -> 63 of 564.
- Injury guard: all old numbers reproduced (145 -> 171 of 256, typos 150 -> 172, #128 4.37 -> 5.30, triage first 150 -> 153, top 3 202 -> 204, guard alone 153 / 161, red top 3 9 -> 12, 200 -> 204); intervals and p added (none of the triage ones significant). Removed "fork's earlier numbers 144 -> 168".
  New: hybrid #154 179 -> 191, typos 176 -> 186; phrases without the guard lower the 13 red questions' top 3 12 -> 9 (p 0.25).
- Fork/branch numbers kept, with Wilson intervals added: phrases table of 2,189 lines, encyclopedia skip (131/131, 48/58, 38/64, 14 of 131 missed), 43 of 45.
- Not computable: meaning-alone row, latency, the phrase counts (not scored by score.py), the Spanish figure with English words.

## Part 8 (conversation)
- Table: keyword first right 21 -> 22, top 3 29 -> 31, covered 35 -> 45, none 13 -> 3, mean 3.46 -> 4.25 (unchanged); hybrid first 27 -> 25, top 3 37 -> 36, covered 38 -> 46, none 10 -> 1 (unchanged), mean 4.17 -> **5.19** (old 5.17).
  New: p values (covered keyword p 0.0064, hybrid 0.0215; none keyword 0.0064, hybrid 0.0039; first page hybrid +1/-3 p 0.625), subgroup table, and a finding the old text did not state: **new emergencies (n = 5) lose useful pages** (mean 5.20 -> 3.40 keyword, 6.20 -> 4.60 hybrid, intervals below 0).
- Spanish red "12 of 45 (27%) as typed" -> relabelled: 7 of 45 words only, 12 of 45 with the meaning check (rerun); 43/45 (96%; 85-99) and 44/45 (98%; 88-100) with English words stay fork-only.
- Fork conversation comparison: percentages converted to counts for groups under 20 (4 -> 8 of 14, 0 -> 4 of 5, 12 -> 12 of 14, 13 -> 9 of 19, 9 -> 7 of 12; overall 29 -> 33 of 52). These counts are back-calculated from the old percentages, not read from a file.

## Could not compute
- Paired tests for the encyclopedia picks (part 4), the fork's conversation comparison (part 8) and live tests; any interval for #154's own count (pages, not independent questions; no interval given); confidence AUC and button rates (part 5); runner timings (part 6, 7); the Spanish-with-English-words and Gemma checks (part 8); the phrases-in-guides table (part 7), and the English-words-bent table (part 3) were kept as before.
- Whole-book counts match by page title (346 distinct titles of the 351 long pages), which reproduces the old keyword numbers exactly but is not the scorer's own column.

## Numbers now outdated in `0-issue.md` and `upstream-search-summary.md` (not edited)
Same lines in both (0-issue.md lines in brackets are the table rows around 47-54 and the urgency section):
- "Sections alone: 26 -> 1 (hybrid), 25 -> 6 (keyword-only); ... 26 -> 4" -> now 26 -> 0 (hybrid), 25 -> 4 (keyword); over the whole series 26 -> 1 hybrid, 25 -> 4 keyword.
- "Useful pages for typo questions 2.23 -> 4.72 of 8 (keyword-only)" -> 2.23 (main) -> 4.76 (part 3 on the new index; 2.21 -> 4.76 for part 3 alone). "English words bent 35-46 -> 0" is the fork's older corrector; this branch is 40/49/47 -> 3/1/0 on lists 1-3.
- "Corrections first-right 29% -> 57%, new emergencies 0% -> 80% (hybrid)" is the fork's comparison; on this branch against the message alone: corrections 11 -> 9 of 14, new emergencies 4 -> 4 of 5, all 52 first-right 27 -> 25 (hybrid); the gain is in coverage (38 -> 46 of 52) and no useful page (10 -> 1), and new emergencies lose useful pages.
- "#154's useful count 144 -> 168 of 256" -> 145 -> 171 (keyword; typo versions 150 -> 172).
- "Red caught on a list nobody had seen: 86.9% words -> 94.5%": numbers unchanged (173/199 -> 188/199), but add the intervals (82-91, 90-97) and that the <5% undertriage target is not met on list 3 (lower bound 90%), nor on list 2 (94.8% with meaning).
- "words OR meaning miss 0.6% / 2.4% / 5.5%" is right as rates but reads as meeting the ACS-COT target: by the interval rule only list 1 does.
- Urgency table "Word rules after 99% | 92% | 87%": list 2 is now 93% (231/249); the other cells unchanged.
- "red recognised 27% as typed -> 96% (43/45)" (list 4 Spanish): 27% is words + meaning; words alone is 16% (7/45). The 96% stays fork-only.
- "Drowning 0 -> 4 useful pages" and "Modern Machine-Shop came up for 26 of 362" (keyword 25, hybrid 26 on this index) are not recomputed.
