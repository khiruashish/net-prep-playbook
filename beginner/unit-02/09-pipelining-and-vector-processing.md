# Pipelining and vector processing

[Back to Unit 2 lessons](../unit-02.md) · [Detailed notes for this unit](../../paper-2/02-computer-system-architecture.md)

*Starting the next instruction before the last ends, like a factory line; hazards and array processors*

**In this lesson:** the basics; Parallel processing and Flynn's classes; The instruction pipeline picture; Arithmetic pipeline; Speed-up, efficiency and throughput; Hazards and stalls, worked; Vector and array processors; Reservation table and collisions; Pipelined multiplication: carry-save adders; Latency, delay and throughput; A pipeline for multiplication; Vector lanes, worked.

**Exam weight:** 13 questions in 9 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

**Pipelining** starts the next instruction before the last one ends. Think of laundry: while the first load dries, the second one washes.

With k stages and n instructions, time = (k + n − 1) clock ticks. Without a pipeline it is n × k ticks.

**Worked example.** 5 stages, 100 instructions: 5 + 100 − 1 = 104 ticks instead of 500. Speed-up = 500 / 104 ≈ 4.8. The best possible is 5, the number of stages.

**Hazards** are things that make the pipeline wait:

- **Structural:** two instructions need the same hardware at once.
- **Data:** one needs a result that is not ready. Fixes: **forwarding**, or a pause called a **stall**.
- **Control:** a jump changes which instruction comes next. Fixes: **branch prediction**, delayed branch.

Data hazards have three names: **RAW** (read after write, a true dependency), **WAR** and **WAW**.

**Flynn's classification** counts instruction and data streams: **SISD** (ordinary single processor), **SIMD** (one order, many data items), **MISD** (rare), **MIMD** (many processors).

**Vector processing** applies one operation to a whole list of numbers at once. **Array processors** use many calculating units together, which is SIMD.

**Exam tip.** The clock tick must fit the slowest stage plus the latch delay. Stages of 10, 12 and 8 ns with a 1 ns latch need a 13 ns tick.

**Quick check.** 4 stages and 10 instructions: how many ticks?

<details>
<summary>Show the answer</summary>

4 + 10 − 1 = 13.

</details>

## Parallel processing and Flynn's classes

**Parallel processing** does several things at once.

| Class | Orders | Data | Example |
|---|---|---|---|
| SISD | One | One | Old single-core PC |
| SIMD | One | Many | Graphics card, array processor |
| MISD | Many | One | Very rare |
| MIMD | Many | Many | Multicore, clusters |

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q75.

## The instruction pipeline picture

Four stages: fetch (F), decode (D), execute (E), write (W).

| Instruction | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| I1 | F | D | E | W | | |
| I2 | | F | D | E | W | |
| I3 | | | F | D | E | W |

Three instructions finish in 4 + 3 − 1 = 6 ticks, not 12.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q37.

## Arithmetic pipeline

Long calculations can be split too. Floating-point addition has four stages: compare exponents, line up the fractions, add, normalise. While one pair is being added, the next pair is being lined up.

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q90.

## Speed-up, efficiency and throughput

- **Speed-up** = time without pipeline ÷ time with it
- **Efficiency** = speed-up ÷ number of stages
- **Throughput** = instructions finished per second

**Worked example.** Stages of 60, 50, 90 and 80 ns with a 10 ns latch. Tick = 90 + 10 = 100 ns. Without a pipeline: 280 ns each. For very many instructions the speed-up is 280/100 = **2.8**, not 4, because the stages are unequal.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q9; [November 2020](../../previous-papers/sessions/november-2020.md) Q7, Q43; [September 2022](../../previous-papers/sessions/september-2022.md) Q50; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q8.

## Hazards and stalls, worked

```text
I1: ADD R1, R2, R3    (writes R1)
I2: SUB R4, R1, R5    (needs R1)
```

I2 wants R1 before I1 has written it: a **RAW** hazard. **Forwarding** sends the result straight from the ALU to the next instruction. A load followed at once by its use still needs one stall in the usual 5-stage pipeline.

**Worked example.** 20% of instructions are branches and each costs 2 extra ticks. Average ticks per instruction = 1 + 0.2 × 2 = **1.4**. A 5-stage pipeline then gives a speed-up of about 5/1.4 = 3.57.

**Branch handling:** stall, predict not taken, predict from history, **delayed branch** (do a useful instruction in the gap), **branch target buffer** (remember where the last jump went).

## Vector and array processors

Weather, pictures and AI work on long lists of numbers. A **vector instruction** says "add these two lists" once, instead of fetching ADD a thousand times.

- **Memory interleaving** puts neighbouring numbers in different memory modules, so several can be read together.
- **Array processor (SIMD):** many processing elements obey one control unit. An **attached array processor** is a helper joined to an ordinary computer.

## Reservation table and collisions

A **reservation table** shows which stage is busy at which time. Rows are stages, columns are times.

| Stage | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| S1 | X | | | | X |
| S2 | | X | | X | |
| S3 | | | X | | |

**Forbidden latency:** a gap between two X marks in one row. S1: 5 − 1 = 4. S2: 4 − 2 = 2. If a new job starts after 2 or 4 ticks, two jobs want the same stage.

**Collision vector** C₄C₃C₂C₁ (1 = forbidden): **1010**. **Allowed** gaps: 1, 3, and 5 or more.

**Linear** pipelines use each stage once. **Non-linear** ones reuse stages, so they need this table. The **minimum average latency (MAL)** is the best steady gap; it is at least the largest number of X marks in one row (here 2).

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q24.

## Pipelined multiplication: carry-save adders

To multiply, make partial products and add them. An ordinary adder waits for carries. A **carry-save adder (CSA)** adds three numbers and gives two: a sum row and a carry row, with no waiting. A tree of CSAs reduces many rows to two (**Wallace tree**). Only the last step uses a normal **carry-propagate adder**.

**Worked example.** Add 5, 3 and 6 with a CSA. 101, 011, 110: sum bits (XOR) 000, carry bits (majority) 111 shifted left = 1110 = 14. 0 + 14 = **14**.

**Worked example.** 8 partial products: each level turns 3 rows into 2: 8 → 6 → 4 → 3 → 2: four levels.

**Asked in:** December 2024 Q18 (from an unofficial copy).

## Latency, delay and throughput

- **Latency:** time to finish one task.
- **Throughput:** tasks finished in a given time.
- **Delay:** waiting before the next activity starts.

A pipeline raises **throughput**. It does **not** make a single instruction quicker; the latch time even makes each one a little slower.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q135; [June 2026](../../previous-papers/sessions/june-2026.md) Q70.

## A pipeline for multiplication

A **carry-save adder (CSA)** turns three numbers into two without waiting for carries. A **carry-propagate adder (CPA)** makes the final sum.

**8-bit multiply, stage by stage:** make 8 partial products → CSAs bring 8 numbers to 4 → CSAs bring 4 to 2 → a CPA adds the last two.

A **reservation table** shows which stage is busy in which step. It matters most when data goes back to an earlier stage (non-linear pipeline).

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q9, Q24.

## Vector lanes, worked

A vector processor with several **lanes** works on several items at the same time, one in each lane.

**Worked example.** 512 items, 8 lanes, and each round takes 4 cycles. 512/8 = 64 rounds, so 64 × 4 = **256 cycles**.

Twice as many lanes halve the number of rounds. If the number of items does not divide evenly, round **up**: the last round is only partly filled.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q88.

---

[Previous: Central processing unit](../unit-02/08-central-processing-unit.md) · [Next: Input-output organization](../unit-02/10-input-output-organization.md)
