| commit | model | cores | limits | turn | total s | ended | prompt tokens | read question s | wrote s | tokens out | Stop to end s | runner kept | runner peak GB | min free GB | commit peak % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 728fa07fa5 | 26B-A4B | 8 (8 thr) | default | short (includes model load) | 282.7 | done | 7299 | 225 | 48 | 342 |  | — | 24.24 | 0.38 | 46.0 |
| 728fa07fa5 | 26B-A4B | 8 (8 thr) | default | long | 186.2 | done | 4717 | 82 | 102 | 806 |  | yes | 23.61 | 1.47 | 43.6 |
| 728fa07fa5 | 26B-A4B | 8 (8 thr) | default | stop 5 s into reading the question | 6.2 | stopped | 5552 | 5 | 0 |  | 0.05 | yes | 23.61 | 1.72 | 42.0 |
| 728fa07fa5 | 26B-A4B | 8 (8 thr) | default | next question after the stop | 200.9 | done | 7299 | 160 | 41 | 307 |  | yes | 23.61 | 1.7 | 42.1 |
| 728fa07fa5 | 26B-A4B | 8 (8 thr) | open | long, no limits (includes model load) | 230.7 | done | 4717 | 103 | 119 | 937 |  | — | 24.2 | 2.7 | 41.7 |
| 728fa07fa5 | 26B-A4B | 8 (8 thr) | open | follow-up, no limits | 163.5 | done | 7455 | 147 | 16 | 120 |  | yes | 24.32 | 2.59 | 41.7 |
| 728fa07fa5 | 26B-A4B | 4 (4 thr) | default | short (includes model load) | 250.2 | done | 7299 | 197 | 45 | 344 |  | — | 24.25 | 2.67 | 41.8 |
| 728fa07fa5 | 26B-A4B | 4 (4 thr) | default | long | 199.7 | done | 4717 | 101 | 98 | 782 |  | yes | 24.32 | 2.39 | 41.7 |
| 728fa07fa5 | 26B-A4B | 4 (4 thr) | default | stop 5 s into reading the question | 5.6 | stopped | 5552 | 5 | 0 |  | 0.05 | yes | 24.32 | 2.47 | 41.6 |
| 728fa07fa5 | 26B-A4B | 4 (4 thr) | default | next question after the stop | 237.6 | done | 7299 | 198 | 40 | 301 |  | yes | 24.32 | 2.46 | 41.6 |
| 728fa07fa5 | 26B-A4B | 4 (4 thr) | open | long, no limits (includes model load) | 246.3 | done | 4717 | 124 | 115 | 915 |  | — | 24.2 | 2.62 | 41.5 |
| 728fa07fa5 | 26B-A4B | 4 (4 thr) | open | follow-up, no limits | 192.9 | done | 7455 | 178 | 15 | 111 |  | yes | 24.33 | 2.5 | 41.5 |
| 81f5e43685 | 26B-A4B | 8 (8 thr) | default | short (includes model load) | 188.5 | done | 6130 | 139 | 42 | 325 |  | — | 24.23 | 2.58 | 41.6 |
| 81f5e43685 | 26B-A4B | 8 (8 thr) | default | long | 237.4 | done | 5283 | 105 | 132 | 1026 |  | yes | 24.31 | 2.49 | 41.6 |
| 81f5e43685 | 26B-A4B | 8 (8 thr) | default | stop 5 s into reading the question | 5.7 | stopped | 4631 | 0 | 0 |  | 0.04 | yes | 24.31 | 2.48 | 41.6 |
| 81f5e43685 | 26B-A4B | 8 (8 thr) | default | next question after the stop | 176.2 | done | 6130 | 138 | 37 | 289 |  | yes | 24.32 | 2.47 | 41.6 |
| 81f5e43685 | 26B-A4B | 8 (8 thr) | open | long, no limits (includes model load) | 247.1 | done | 5283 | 116 | 123 | 960 |  | — | 24.23 | 2.6 | 41.5 |
| 81f5e43685 | 26B-A4B | 8 (8 thr) | open | follow-up, no limits | 143.3 | done | 6207 | 124 | 18 | 143 |  | yes | 24.32 | 2.47 | 41.6 |
| 81f5e43685 | 26B-A4B | 4 (4 thr) | default | short (includes model load) | 205.9 | done | 6130 | 163 | 35 | 274 |  | — | 24.23 | 2.58 | 41.6 |
| 81f5e43685 | 26B-A4B | 4 (4 thr) | default | long | 247.1 | done | 5283 | 124 | 123 | 969 |  | yes | 24.31 | 2.5 | 41.6 |
| 81f5e43685 | 26B-A4B | 4 (4 thr) | default | stop 5 s into reading the question | 5.8 | stopped | 4631 | 0 | 0 |  | 0.04 | yes | 24.31 | 2.49 | 41.6 |
| 81f5e43685 | 26B-A4B | 4 (4 thr) | default | next question after the stop | 202.9 | done | 6130 | 162 | 40 | 315 |  | yes | 24.31 | 2.49 | 41.6 |
| 81f5e43685 | 26B-A4B | 4 (4 thr) | open | long, no limits (includes model load) | 281.8 | done | 5283 | 144 | 130 | 1027 |  | — | 24.23 | 2.55 | 42.1 |
| 81f5e43685 | 26B-A4B | 4 (4 thr) | open | follow-up, no limits | 166.9 | done | 6209 | 150 | 17 | 131 |  | yes | 24.32 | 2.46 | 41.6 |
