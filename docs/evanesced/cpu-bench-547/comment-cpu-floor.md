Follow-up to my CPU benchmark above: a **rough estimate**, mostly pure math and extrapolation, of which hardware stays inside the limits at `728fa07`. Based on the measures taken on my own PC (5800X3D, 32 GB DDR4-2133, CPU only, Windows 10); everything else is scaled from it with public PassMark scores and memory bandwidth, so please don't read it as test results. The objective is to give a rough framework from which the timings can be somewhat inferred.

**26B-A4B (shipped model)**

- The limit that bites is the 180 s prompt-silence watchdog. Progress is reported once per 2,048-token batch, so a CPU needs at least ~11.4 tok/s of prompt reading.
- The turn budget (≥ ~1,760 s for a 7,300-token prompt) is not the problem: anything that passes the watchdog also passes it.
- Estimated floor: about a 4-core/8-thread AVX2 CPU with PassMark ~6,000, with 32 GB dual-channel RAM.

| Estimate | Examples | Prompt reading, tok/s |
|---|---|---|
| Should pass | Ryzen 5 3500U, i5-1135G7, i5-8500 and newer desktops | 13 and up |
| Borderline | i5-8250U, i5-6500, i5-4460, N100, i3-10110U, Ryzen 3 3200U | ~7–19 |
| Likely cut off | i5-7200U, i7-3770 (no AVX2) | ~6–11 |

A working answer on borderline hardware would be stopped as "stalled", most likely on the first batch after loading, on a throttled laptop, or when RAM is tight. If that matters, a longer `LASTBOOK_AI_PROMPT_STALL_S` default or progress reported more often than every 2,048 tokens would both give slow CPUs room.

**E2B / E4B** (not shipped by this PR; measured on the same PC with a test-only patch)

| | E2B | E4B | 26B-A4B |
|---|---|---|---|
| Measured reading, tok/s (4 / 8 threads) | ~112 / ~146–166 | ~61 / ~84–89 | ~37 / ~45–53 |
| Measured writing, tok/s | ~18 | ~9 | ~7.5 |
| Estimated PassMark floor | ~1,100–1,900 | ~2,000–3,600 | ~3,500–6,000 |
| RAM | 8 GB | 12–16 GB | 32 GB in practice |

**How rough this is:** the two ways of scaling reading speed differ by ~1.8×; PassMark is not llama.cpp; the 4-thread reference score is my own assumption; laptop throttling, single-channel RAM and Linux were not measured. A real run on any 4-core laptop would be worth far more than this table.

Sources: [PassMark CPU list](https://www.cpubenchmark.net/cpu_list.php) and per-CPU pages (read 2026-11-30), [DDR4 bandwidth](https://en.wikipedia.org/wiki/DDR4_SDRAM). One outside check: a [second-hand report](https://terminalbytes.com/run-gemma-4-mini-pc-without-gpu/) of ~7 tok/s writing for the 26B on an i5-8500, against 6.6–9.4 estimated.

<details>
<summary>Full estimate: limits in the code, method, per-CPU tables, uncertainties (ESTIMATE, not measurements)</summary>

Only one PC was measured. Every row below is scaled from it with public scores. Treat the ranges as roughly ±30% or worse, laptops more so. Made 2026-11-30.

### Conclusion (ESTIMATE)

- The binding limit is the **180 s prompt-silence watchdog**: a 2,048-token batch must finish in 180 s, so prompt reading must be **≥ 11.4 tok/s**.
- Estimated floor: **a 4-core/8-thread AVX2 CPU of about PassMark 6,000 (i5-8250U / Ryzen 5 3500U class), 32 GB dual-channel**. At or above ~6,000 it should pass; ~3,500–6,000 is a coin toss (older 4-core desktops, N100, 2-core laptops); below ~3,500 or without AVX2 expect cut-offs.
- Throttled thin laptops right at the floor can fall under it.
- The turn budget (≥ ~1,760 s for a 7,300-token prompt) is not what fails: whatever passes the watchdog passes it.
- Memory comes first: in practice a **32 GB** machine.

### Limits in the code (`728fa07`)

| Limit | Value | Env var | Where |
|---|---|---|---|
| Prompt silence | `min(PROMPT_STALL 180, FIRST_WAIT 600)` s, reset when `n_processed` rises | `LASTBOOK_AI_PROMPT_STALL_S`, `LASTBOOK_AI_FIRST_WAIT_S` | `llm_local.py` 52, 56, 580, 632-638 |
| Progress report | once per `n_batch` = 2048 tokens | — | `packaging/llm/lastbook_llm.cpp` 215-231, 451 |
| Token stall | `min(60, 300)` s between tokens | `LASTBOOK_AI_TOKEN_STALL_S`, `LASTBOOK_AI_NEXT_WAIT_S` | `llm_local.py` 53, 58, 581 |
| Turn budget | 300 s from model ready, plus `size_of(segments)/5` s per round; `size_of = chars/3.2 + 8 × segments` | `LASTBOOK_AI_CHAT_S` | `assistant.py` 695, 968-976; `llm_local.py` 57, 870-876 |
| Round budget | `300 + size_of/5` s, capped by the turn budget | `LASTBOOK_AI_ROUND_S` | `llm_local.py` 557-558 |
| Threads | `max(4, min(16, logical // 2))` | `LASTBOOK_TEST_THREADS` (test only) | `llm_local.py` 288-289 |
| Memory check | refuses if `needs` > total RAM; `needs` = 20.87 GB on the test PC (includes 2.5 GiB reserve) | — | `llm_local.py` 37, 693-720 |

### Anchor (measured)

Ryzen 7 5800X3D, 32 GB DDR4-2133 dual channel, Windows 10, CPU only, AVX2: reading ~37 tok/s on 4 threads, ~45–53 on 8; writing ~7.5 tok/s on both. Raw data: [`results-2026-11-29-26b.md`](https://github.com/STAirye/lastbook/blob/babdac5556b20bb94d470ef3a7c15df756c44806/tools/bench_cpu/results-2026-11-29-26b.md).

### Method

- **Reading (compute-bound):** scaled by PassMark CPU Mark. Low end = 53 × score / 28,291 (the whole 5800X3D). High end = 37 × score / 11,000, where 11,000 is an **assumed** score for the 5800X3D limited to 4 threads (no public figure). High end capped at 95 tok/s and at 1.8 × the low end's scale.
- **Writing (bandwidth-bound):** 7.5 × (peak bandwidth / 34.1 GB/s), reduced for CPUs under PassMark 9,000; low end = 0.7 × that.
- AVX-only CPUs: both halved (a **guess**).
- No AVX-512 bonus is added beyond what PassMark shows. Zen/Zen+ (3200U, 3500U) execute AVX2 at half width; no extra penalty applied, so they may be optimistic.
- Time = 7,300 / reading + 350 / writing. Model load is not included.
- One outside check: a community report of ~7 tok/s writing for this model on an i5-8500 with DDR4 (source 4), against 6.6–9.4 estimated.

### Table (ESTIMATE)

"Fits" means a 32 GB configuration is possible. RAM type and speed are typical assumed configurations, not part of any score.

| CPU | cores/threads | ISA | RAM, peak GB/s | PassMark | read tok/s | write tok/s | s for 7,300 + 350 | 180 s watchdog | turn budget | fits (32 GB) |
|---|---|---|---|---|---|---|---|---|---|---|
| i7-3770 (2012 desktop) | 4/8 | AVX only | DDR3-1600 x2, 25.6 | 6,411 | 6-11 | 2.0-2.8 | 802-1394 | NO | yes | 32 max |
| i5-4460 (2014 desktop) | 4/4 | AVX2 | DDR3-1600 x2, 25.6 | 4,929 | 9-17 | 2.2-3.1 | 554-953 | marginal | yes | 32 max |
| i5-6500 | 4/4 | AVX2 | DDR4-2133 x2, 34.1 | 5,597 | 10-19 | 3.3-4.7 | 463-803 | marginal | yes | yes with 32 |
| i5-7200U laptop | 2/4 | AVX2 | DDR4-2133 x2, 34.1 | 3,372 | 6-11 | 2.0-2.8 | 768-1334 | NO | yes | if upgradable |
| Ryzen 3 3200U laptop | 2/4 | AVX2 (half-rate) | DDR4-2400 x2, 38.4 | 3,697 | 7-12 | 2.4-3.5 | 688-1198 | marginal | yes | rarely >16 |
| i3-10110U laptop | 2/4 | AVX2 | DDR4-2666 x2, 42.7 | 3,803 | 7-13 | 2.8-4.0 | 659-1151 | marginal | yes | if upgradable |
| Intel N100 mini PC | 4/4 | AVX2 | DDR4-3200 x1, 25.6 | 5,305 | 10-18 | 2.3-3.3 | 515-885 | marginal | yes | 32 unofficial |
| i5-8250U laptop | 4/8 | AVX2 | DDR4-2400 x2, 38.4 | 5,780 | 11-19 | 3.8-5.4 | 440-766 | marginal | yes | if upgradable |
| Ryzen 5 3500U laptop | 4/8 | AVX2 (half-rate) | DDR4-2400 x2, 38.4 | 6,752 | 13-23 | 4.4-6.3 | 377-656 | yes | yes | if upgradable |
| i5-1035G1 laptop | 4/8 | AVX2 (AVX-512 in silicon) | DDR4-3200 x2, 51.2 | 7,099 | 13-24 | 6.2-8.9 | 345-605 | yes | yes | if upgradable |
| i5-1135G7 laptop | 4/8 | AVX-512 | DDR4-3200 x2, 51.2 | 9,276 | 17-31 | 7.9-11.3 | 265-464 | yes | yes | often soldered 8-16 |
| i5-8500 | 6/6 | AVX2 | DDR4-2666 x2, 42.7 | 9,499 | 18-32 | 6.6-9.4 | 266-463 | yes | yes | yes with 32 |
| i5-10400 | 6/12 | AVX2 | DDR4-2666 x2, 42.7 | 11,952 | 22-40 | 6.6-9.4 | 219-379 | yes | yes | yes with 32 |
| Ryzen 5 5500U laptop | 6/12 | AVX2 | DDR4-3200 x2, 51.2 | 12,557 | 24-42 | 7.9-11.3 | 204-355 | yes | yes | if upgradable |
| Ryzen 5 3600 | 6/12 | AVX2 | DDR4-3200 x2, 51.2 | 17,643 | 33-59 | 7.9-11.3 | 154-265 | yes | yes | yes with 32 |
| i5-12400 | 6/12 | AVX2 | DDR4-3200 x2, 51.2 | 18,837 | 35-63 | 7.9-11.3 | 146-251 | yes | yes | yes with 32 |
| Ryzen 5 5600 | 6/12 | AVX2 | DDR4-3200 x2, 51.2 | 21,488 | 40-72 | 7.9-11.3 | 132-226 | yes | yes | yes with 32 |
| Ryzen 5 7600 | 6/12 | AVX-512 | DDR5-5200 x2, 83.2 | 26,961 | 51-91 | 12.8-18.3 | 100-172 | yes | yes | yes with 32 |
| Ryzen 7 7800X3D | 8/16 | AVX-512 | DDR5-5200 x2, 83.2 | 34,280 | 64-95 | 12.8-18.3 | 96-141 | yes | yes | yes with 32 |
| Ryzen 7 9700X | 8/16 | AVX-512 | DDR5-5600 x2, 89.6 | 36,908 | 69-95 | 13.8-19.7 | 95-131 | yes | yes | yes with 32 |
| i5-13600K | 14/20 | AVX2 | DDR5-5600 x2, 89.6 | 37,426 | 70-95 | 13.8-19.7 | 95-129 | yes | yes | yes with 32 |

#### Apple Silicon (not CPU-only, not comparable)

The macOS build uses Metal, so the table above does not apply. No measurement of this model on a base chip was found.

| Chip | Bandwidth | Fits | Note |
|---|---|---|---|
| M1 base (PassMark 14,119) | 68 GB/s | No: max 16 GB | — |
| M2 base (PassMark 15,641) | 100 GB/s | Only the 24 GB option, tight | Metal 7B Q4_0: ~146–180 tok/s reading, ~22 writing (source 3; different, smaller model). Would likely pass both limits if it loads. |

#### Memory

- 16 GB: refused by the memory check.
- 24 GB: passes the check (needs ~20.9 GB), but the measured runner peaked at 23.6–24.3 GB, so expect paging. Paging can stall a batch past 180 s on any CPU.
- 32 GB: works; free memory on the test PC fell as low as 0.4 GB in one run.

### E2B and E4B — ESTIMATE, same method

These are **not** the model #547 ships; they ran with the test-only patch in `tools/bench_cpu` (unchecked model). Anchors measured on the same PC (`tools/bench_cpu/results-2026-11-29.md`, run at `ec68630`, same limit code), cold 7,295-token read:

| Model (Q4_K_M) | read 4 thr | read 8 thr | write | `needs` (memory check) | measured runner peak |
|---|---|---|---|---|---|
| E2B | ~112 | ~146–166 | ~17–18 | 6.5 GB | 2.8 GB |
| E4B | ~61 | ~84–89 | ~9 | 8.6 GB | 5.4 GB |

Formulas as above with these anchors (high-end caps scaled in proportion). Every row passes the turn budget.

- **E2B:** watchdog floor at PassMark ~1,100–1,900. Every CPU in the table passes. **8 GB RAM** is enough for the memory check.
- **E4B:** floor at PassMark ~2,000–3,600. Every CPU in the table passes except the i7-3770 (AVX only) and i5-7200U, which are marginal. An 8 GB machine is likely refused (needs 8.57 GB), so **12–16 GB**.
- No CPU below PassMark 3,372 was tabulated, so the floor itself is extrapolated, further than for the 26B.

| CPU | E2B read | E2B write | E2B s | E2B watchdog | E4B read | E4B write | E4B s | E4B watchdog |
|---|---|---|---|---|---|---|---|---|
| i7-3770 (2012 desktop) | 19-33 | 4.7-6.7 | 276-462 | yes | 10-18 | 2.4-3.4 | 512-869 | marginal |
| i5-4460 (2014 desktop) | 29-50 | 5.2-7.4 | 193-320 | yes | 16-27 | 2.6-3.8 | 360-603 | yes |
| i5-6500 | 33-57 | 7.8-11.2 | 159-267 | yes | 18-31 | 4.0-5.7 | 296-502 | yes |
| i5-7200U laptop | 20-34 | 4.7-6.7 | 265-443 | yes | 11-19 | 2.4-3.4 | 492-833 | marginal |
| Ryzen 3 3200U laptop | 22-38 | 5.8-8.3 | 236-397 | yes | 12-21 | 3.0-4.3 | 438-745 | yes |
| i3-10110U laptop | 22-39 | 6.7-9.5 | 225-380 | yes | 12-21 | 3.4-4.9 | 418-713 | yes |
| Intel N100 mini PC | 31-54 | 5.6-8.0 | 179-297 | yes | 17-29 | 2.8-4.1 | 334-560 | yes |
| i5-8250U laptop | 34-59 | 9.1-13.0 | 151-254 | yes | 18-32 | 4.7-6.7 | 280-477 | yes |
| Ryzen 5 3500U laptop | 40-69 | 10.6-15.2 | 129-217 | yes | 21-37 | 5.4-7.8 | 240-408 | yes |
| i5-1035G1 laptop | 42-72 | 14.9-21.3 | 117-199 | yes | 22-39 | 7.6-10.9 | 218-373 | yes |
| i5-1135G7 laptop | 54-94 | 18.9-27.0 | 90-153 | yes | 29-51 | 9.7-13.8 | 167-286 | yes |
| i5-8500 | 56-97 | 15.8-22.5 | 91-153 | yes | 30-53 | 8.1-11.5 | 169-288 | yes |
| i5-10400 | 70-122 | 15.8-22.5 | 76-126 | yes | 38-66 | 8.1-11.5 | 141-238 | yes |
| Ryzen 5 5500U laptop | 74-128 | 18.9-27.0 | 70-118 | yes | 40-70 | 9.7-13.8 | 130-221 | yes |
| Ryzen 5 3600 | 104-180 | 18.9-27.0 | 54-89 | yes | 56-98 | 9.7-13.8 | 100-168 | yes |
| i5-12400 | 111-192 | 18.9-27.0 | 51-85 | yes | 59-104 | 9.7-13.8 | 95-159 | yes |
| Ryzen 5 5600 | 126-219 | 18.9-27.0 | 46-76 | yes | 68-119 | 9.7-13.8 | 87-144 | yes |
| Ryzen 5 7600 | 158-275 | 30.7-43.9 | 35-58 | yes | 85-150 | 15.7-22.4 | 64-108 | yes |
| Ryzen 7 7800X3D | 201-298 | 30.7-43.9 | 33-48 | yes | 108-160 | 15.7-22.4 | 61-90 | yes |
| Ryzen 7 9700X | 217-298 | 33.1-47.3 | 32-44 | yes | 116-160 | 16.9-24.2 | 60-84 | yes |
| i5-13600K | 220-298 | 33.1-47.3 | 32-44 | yes | 118-160 | 16.9-24.2 | 60-83 | yes |

### Biggest uncertainties

1. **PassMark is a proxy.** It is not llama.cpp, and the two reading calibrations differ by ~1.8×. No CPU-only reading-speed figure for this model was found on any other machine.
2. **Laptop throttling:** a read takes minutes; PassMark's short test overstates sustained speed.
3. **Single-channel RAM** (common with one stick, always on N100): halves writing speed and probably slows reading too. Mixed 8+32 sticks are only partly dual channel.
4. **No AVX2** (pre-2013 Intel, many Pentium/Celeron before 2020): the build ships CPU variants so it should run, but speed is a guess.
5. **First batch after loading** also pulls the mapped weights off disk; slow disks or tight RAM make it the most likely batch to trip the watchdog.
6. **Windows vs Linux:** only Windows was measured. Background load (antivirus, browser) matters at the margin.
7. **Thread choice:** the app uses half the logical CPUs, but at least 4; hybrid Intel chips may do worse than their score.
8. Cached prompt prefixes shorten later reads; the estimate is for a cold 7,300-token read.

### Sources

1. PassMark CPU Mark, read 2026-11-30: Intel from https://www.cpubenchmark.net/cpu_list.php ; i5-8250U/1135G7/5500U also https://www.cpubenchmark.net/compare/3830vs3042vs4141/ ; AMD and Apple from `https://www.cpubenchmark.net/cpu.php?cpu=<name>`, e.g. https://www.cpubenchmark.net/cpu.php?cpu=AMD+Ryzen+7+5800X3D
2. Per-module bandwidth: https://en.wikipedia.org/wiki/DDR4_SDRAM (dual channel = 2×). DDR5, DDR3 and LPDDR figures are arithmetic (transfer rate × 8 bytes × 2), not quoted.
3. Apple Silicon llama.cpp results: https://github.com/ggml-org/llama.cpp/discussions/4167
4. Community CPU-only report (second hand, KoboldCpp): https://terminalbytes.com/run-gemma-4-mini-pc-without-gpu/
5. CPU MoE writing speeds, context only: https://github.com/ggml-org/llama.cpp/issues/19480

Core/thread counts, ISA support and maximum-RAM notes are from general knowledge, not checked against vendor pages.

</details>
