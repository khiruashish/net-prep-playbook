# Pipelining and vector processing

[Unit 2: Computer System Architecture](../02-computer-system-architecture.md)

*Starting the next instruction before the last ends, like a factory line; hazards and array processors*

**Exam weight:** 13 questions in 9 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

**Pipelining** starts the next instruction before the last one ends. Think of laundry: while the first load dries, the second one washes.

```mermaid
flowchart LR
  R["Hazards"] --> N0["Structural: two need the same part"]
  R --> N1["Data: result not ready yet"]
  R --> N2["Control: a jump changes the path"]
```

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

### Parallel processing and Flynn's classes

**Parallel processing** does several things at once.

```mermaid
flowchart LR
  R["Flynn's classes"] --> N0["SISD: one instruction, one data"]
  R --> N1["SIMD: one instruction, many data"]
  R --> N2["MISD: rare"]
  R --> N3["MIMD: multiprocessors"]
```

| Class | Orders | Data | Example |
|---|---|---|---|
| SISD | One | One | Old single-core PC |
| SIMD | One | Many | Graphics card, array processor |
| MISD | Many | One | Very rare |
| MIMD | Many | Many | Multicore, clusters |

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q75.

### The instruction pipeline picture

Four stages: fetch (F), decode (D), execute (E), write (W).

![Four-stage pipeline: three instructions overlap and finish in 6 clock ticks](../../assets/diagrams/pipeline-timing.svg)

| Instruction | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| I1 | F | D | E | W | | |
| I2 | | F | D | E | W | |
| I3 | | | F | D | E | W |

Three instructions finish in 4 + 3 − 1 = 6 ticks, not 12.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q37.

### Arithmetic pipeline

Long calculations can be split too. Floating-point addition has four stages: compare exponents, line up the fractions, add, normalise. While one pair is being added, the next pair is being lined up.

**Asked in:** [June 2025](../../previous-papers/2025.md?id=june-2025) Q90.

### Speed-up, efficiency and throughput

- **Speed-up** = time without pipeline ÷ time with it
- **Efficiency** = speed-up ÷ number of stages
- **Throughput** = instructions finished per second

**Worked example.** Stages of 60, 50, 90 and 80 ns with a 10 ns latch. Tick = 90 + 10 = 100 ns. Without a pipeline: 280 ns each. For very many instructions the speed-up is 280/100 = **2.8**, not 4, because the stages are unequal.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q9; [November 2020](../../previous-papers/2020.md?id=november-2020) Q7, Q43; [September 2022](../../previous-papers/2022.md?id=september-2022) Q50; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q8.

### Hazards and stalls, worked

```text
I1: ADD R1, R2, R3    (writes R1)
I2: SUB R4, R1, R5    (needs R1)
```

I2 wants R1 before I1 has written it: a **RAW** hazard. **Forwarding** sends the result straight from the ALU to the next instruction. A load followed at once by its use still needs one stall in the usual 5-stage pipeline.

**Worked example.** 20% of instructions are branches and each costs 2 extra ticks. Average ticks per instruction = 1 + 0.2 × 2 = **1.4**. A 5-stage pipeline then gives a speed-up of about 5/1.4 = 3.57.

**Branch handling:** stall, predict not taken, predict from history, **delayed branch** (do a useful instruction in the gap), **branch target buffer** (remember where the last jump went).

### Vector and array processors

Weather, pictures and AI work on long lists of numbers. A **vector instruction** says "add these two lists" once, instead of fetching ADD a thousand times.

- **Memory interleaving** puts neighbouring numbers in different memory modules, so several can be read together.
- **Array processor (SIMD):** many processing elements obey one control unit. An **attached array processor** is a helper joined to an ordinary computer.

### Reservation table and collisions

A **reservation table** shows which stage is busy at which time. Rows are stages, columns are times.

| Stage | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| S1 | X | | | | X |
| S2 | | X | | X | |
| S3 | | | X | | |

**Forbidden latency:** a gap between two X marks in one row. S1: 5 − 1 = 4. S2: 4 − 2 = 2. If a new job starts after 2 or 4 ticks, two jobs want the same stage.

**Collision vector** C₄C₃C₂C₁ (1 = forbidden): **1010**. **Allowed** gaps: 1, 3, and 5 or more.

**Linear** pipelines use each stage once. **Non-linear** ones reuse stages, so they need this table. The **minimum average latency (MAL)** is the best steady gap; it is at least the largest number of X marks in one row (here 2).

**Asked in:** [December 2024](../../previous-papers/2024.md?id=december-2024) Q24.

### Pipelined multiplication: carry-save adders

To multiply, make partial products and add them. An ordinary adder waits for carries. A **carry-save adder (CSA)** adds three numbers and gives two: a sum row and a carry row, with no waiting. A tree of CSAs reduces many rows to two (**Wallace tree**). Only the last step uses a normal **carry-propagate adder**.

**Worked example.** Add 5, 3 and 6 with a CSA. 101, 011, 110: sum bits (XOR) 000, carry bits (majority) 111 shifted left = 1110 = 14. 0 + 14 = **14**.

**Worked example.** 8 partial products: each level turns 3 rows into 2: 8 → 6 → 4 → 3 → 2: four levels.

**Asked in:** December 2024 Q18 (from an unofficial copy).

### Latency, delay and throughput

- **Latency:** time to finish one task.
- **Throughput:** tasks finished in a given time.
- **Delay:** waiting before the next activity starts.

A pipeline raises **throughput**. It does **not** make a single instruction quicker; the latch time even makes each one a little slower.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q135; [June 2026](../../previous-papers/2026.md?id=june-2026) Q70.

### A pipeline for multiplication

A **carry-save adder (CSA)** turns three numbers into two without waiting for carries. A **carry-propagate adder (CPA)** makes the final sum.

**8-bit multiply, stage by stage:** make 8 partial products → CSAs bring 8 numbers to 4 → CSAs bring 4 to 2 → a CPA adds the last two.

A **reservation table** shows which stage is busy in which step. It matters most when data goes back to an earlier stage (non-linear pipeline).

**Asked in:** [December 2024](../../previous-papers/2024.md?id=december-2024) Q9, Q24.

### Vector lanes, worked

A vector processor with several **lanes** works on several items at the same time, one in each lane.

**Worked example.** 512 items, 8 lanes, and each round takes 4 cycles. 512/8 = 64 rounds, so 64 × 4 = **256 cycles**.

Twice as many lanes halve the number of rounds. If the number of items does not divide evenly, round **up**: the last round is only partly filled.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q88.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Parallel processing

**Flynn's classes**

| | One data stream | Many data streams |
|---|---|---|
| **One instruction stream** | SISD: classic computer | SIMD: vector and array processors, GPU style |
| **Many instruction streams** | MISD: rare | MIMD: multicore, clusters |

**Amdahl's law:** speedup = 1/((1 − f) + f/s). If 80% of the work is made 4 times faster: 1/(0.2 + 0.2) = **2.5**.

### Pipelining

**Start here.** In a laundry, start the second wash while the first load dries. Each load takes the same time, but loads *finish* more often. Pipelining raises throughput, not the speed of one instruction.

| Clock | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| I1 | IF | ID | EX | MEM | WB | | |
| I2 | | IF | ID | EX | MEM | WB | |
| I3 | | | IF | ID | EX | MEM | WB |

> Time for n tasks in k stages = (k + n − 1) × t, where t = slowest stage + latch delay

The speedup nears **k** for large n if the stages are equal.

**Worked example.** Stages of 60, 50, 90 and 80 ns, latch 10 ns, 1,000 tasks. The clock is 100 ns. Pipelined: 1003 × 100 = 100,300 ns. Not pipelined: 1000 × 280 = 280,000 ns. Speedup = **2.79**.

**Arithmetic pipeline** for floating-point addition: compare exponents → align → add → normalise.

#### Hazards

| Hazard | Example | Cure |
|---|---|---|
| Structural | Two stages need memory at once | Separate instruction and data caches |
| Data, RAW | ADD R1…; then SUB uses R1 | Forwarding, stall |
| Data, WAR and WAW | Only when order can change | Register renaming |
| Control | A branch | Prediction, delayed branch |

**Load-use trap.** Even with forwarding, an instruction that uses a value loaded just before it must wait **one** cycle in the 5-stage pipeline.

**CPI with stalls** = 1 + stalls per instruction. With 20% branches, 30% of them wrongly predicted and a penalty of 3: 1 + 0.2 × 0.3 × 3 = **1.18**.

**Expert note.** *Superscalar* issues several instructions in one clock, chosen by hardware. *VLIW* leaves the choice to the compiler. *Superpipelining* uses more and shorter stages.

### Vector and array processors

**Start here.** To add two lists of 100 numbers, a normal CPU fetches and decodes the loop 100 times. A **vector** instruction says it once: C(1:100) = A(1:100) + B(1:100).

- The vector operands stream through a pipeline. **Memory interleaving** supplies one word per clock.
- **Attached array processor:** a helper unit for a host computer.
- **SIMD array processor:** many processing elements do the same step on different data under one control unit. *Masking* switches some of them off.

| | Vector processor | SIMD array |
|---|---|---|
| Parallel in | Time (pipeline) | Space (many units) |

**Speed units:** MIPS (million instructions per second), FLOPS (floating-point operations per second).

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. A 5-stage pipeline runs 100 instructions with no stalls. How many clocks are needed?
2. 60% of a program is made 3 times faster. Find the speedup.
3. Which hazard does register renaming **not** remove?

<details>
<summary>Show answers</summary>

1. **104**.
2. **1.67**. 1/(0.4 + 0.2).
3. **RAW**, the true dependency.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Pipeline time.* A pipeline has 6 stages of 5 ns each. How long do 95 instructions take without stalls?

- (A) 500 ns
- (B) 505 ns
- (C) 475 ns
- (D) 2850 ns

<details><summary>Show answer</summary>

**(A)** 500 ns

(6 + 95 − 1) × 5 = 500.

</details>

**Q2.** *Hazards.* Match each hazard with its cause.

| | List I | | List II |
|---|---|---|---|
| **A** | Structural | **I** | A result is needed before it is ready |
| **B** | Data | **II** | The target of a jump is not known yet |
| **C** | Control | **III** | Two instructions need the same unit |
| **D** | Forwarding | **IV** | Passes a result on early: a cure |

Options:

- (A) A-IV, B-III, C-II, D-I
- (B) A-III, B-II, C-IV, D-I
- (C) A-III, B-I, C-IV, D-II
- (D) A-III, B-I, C-II, D-IV

<details><summary>Show answer</summary>

**(D)** A-III, B-I, C-II, D-IV

Branch prediction helps against control hazards.

</details>

**Q3.** *Stalls.* The ideal CPI is 1. 25% of the instructions are loads, and 40% of the loads cause 1 stall. What is the real CPI?

- (A) 1.65
- (B) 1.10
- (C) 1.40
- (D) 1.25

<details><summary>Show answer</summary>

**(B)** 1.10

0.25 × 0.4 × 1 = 0.1 extra.

</details>

**Q4.** *Flynn's classes.* Match each class with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | SISD | **I** | Vector or array processor |
| **B** | SIMD | **II** | Classic one-processor computer |
| **C** | MISD | **III** | Multicore computer |
| **D** | MIMD | **IV** | Hardly ever built |

Options:

- (A) A-II, B-I, C-IV, D-III
- (B) A-III, B-I, C-IV, D-II
- (C) A-I, B-IV, C-II, D-III
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-IV, D-III

S is single and M is multiple; I is instruction and D is data.

</details>

**Q5.** *Array processor.* An SIMD array processor has

- (A) Many control units and one processing element
- (B) One control unit and many processing elements
- (C) One control unit and one processing element with a pipeline only
- (D) Many independent processors that run different programs

<details><summary>Show answer</summary>

**(B)** A single instruction is broadcast to all processing elements, and each works on its own data.

</details>

**Q6.** *Arithmetic pipeline.* What is the correct order of stages in a floating-point addition pipeline?

- (A) Normalise, add mantissas, align mantissas, compare exponents
- (B) Add mantissas, compare exponents, align mantissas, normalise
- (C) Align mantissas, normalise, compare exponents, add mantissas
- (D) Compare exponents, align mantissas, add mantissas, normalise

<details><summary>Show answer</summary>

**(D)** Mantissas can be added only after the exponents are made equal. The result may then need normalising.

</details>

## Past papers

13 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 70 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 135 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 90 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 9, 24 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 37, 88 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 8 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 50 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 7, 43, 75 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 9 |
