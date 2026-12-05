# #547 on CPU only: what the overnight run found (2026-11-29)

Setup: qbattersby's branch `ec68630` (= #547's chat code), his runner built from that source with the pinned llama.cpp b12032,
`ggml-vulkan.dll` removed so llama.cpp places everything in computer memory. Ryzen 7 5800X3D, 32 GB RAM, PC otherwise idle.
"8 cores" = all cores, 8 threads (the app's own default). "4 cores" = affinity to 4 cores (8 logical CPUs), 4 threads.
E2B/E4B loaded through a TEST ONLY patch (no SHA check, prompt opened without the empty thought channel, as their template
does). Full table: SUMMARY.md. Pass 1 (memory floor 1.5 GB, flawed Stop question) is in results-pass1/.

## Times (seconds; "first" = first question of a run, includes loading the model)

| model | cores | short, first | short, model loaded | long | long, limits lifted | reading the 7,295-token prompt |
| --- | --- | --- | --- | --- | --- | --- |
| E2B | 8 | 77 | 64 | 69 | 78 (first) | 44–50 |
| E2B | 4 | 86 | 85 | 78 | 84 (first) | 65 |
| E4B | 8 | 144 | 119 | 131 | 139 (first) | 82–87 |
| E4B | 4 | 160 | 153 | 147 | 173 (first) | 117–119 |
| 26B A4B | 8 | killed* | 205 | killed* | 254 (first) | 163 |
| 26B A4B | 4 | **278** | 251 | killed* | 264 (first) | 210–219 |

\* killed by the benchmark's own memory guard (free memory under 0.3 GB), not by #547. All five 26B failures match a guard kill.

## What it means for the comment

1. **300 s limit.** E2B and E4B never came near it on this CPU: slowest 173 s. 26B on 4 cores finished a first short question
   at 278 s, 22 s under the limit. Reading the prompt is most of it: 26B reads about 33–45 tokens/s here. This is a fast
   desktop CPU: a computer about 8% slower than these 4 cores would put that question over 300 s.
2. **Stop.** His runner acknowledges Stop during prompt reading in 0.01–0.12 s, every model, every cap, and the runner is kept
   (no reload). The 3 s grace is not a problem with his runner. Drop that point.
3. **Memory.** 26B on CPU holds about 24 GB. With 32 GB and an otherwise empty PC, free memory hit the 0.3 GB floor in most
   26B turns. Not #547's issue, but relevant to #9/#93 and to the fit check.
4. **Not timing:** E2B gave `invalid_citations` on the long question (3 of 4 runs). E4B never did.

Not tested: a slower CPU, 26B without the memory guard (it would page to disk).
