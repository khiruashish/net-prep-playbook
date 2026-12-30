# Estimation and scheduling

[Unit 6: Software Engineering](../06-software-engineering.md)

*How big, how long, how much: LOC, function points, COCOMO, risk, project timeline*

**Exam weight:** 19 questions in 11 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

Before starting we must guess **size, effort, time and cost**.

- **LOC:** lines of code. Easy to count, but depends on the language and is known only later.
- **Function points (FP):** count what the user gets: inputs, outputs, inquiries, internal files and external interfaces. Does not depend on the language. FP = UFP × (0.65 + 0.01 × ΣFi), where UFP is the weighted count and ΣFi adds 14 scores from 0 to 5.

**Worked example.** UFP = 200, ΣFi = 35: FP = 200 × (0.65 + 0.35) = 200.

**COCOMO (Boehm)** finds effort from size in thousands of lines (KLOC): **Effort = a × (KLOC)^b** person-months, **Time = 2.5 × (Effort)^c** months.

- **Organic** (small, familiar team): a = 2.4, b = 1.05, c = 0.38
- **Semi-detached** (medium): a = 3.0, b = 1.12, c = 0.35
- **Embedded** (tight limits): a = 3.6, b = 1.20, c = 0.32

**Worked example.** Organic, 10 KLOC: 2.4 × 10^1.05 = 2.4 × 11.22 ≈ 26.9 person-months. Time = 2.5 × 26.9^0.38 ≈ 8.7 months. Average team ≈ 3 people.

**Scheduling:** a **Gantt chart** shows tasks as bars on a calendar. **PERT/CPM** shows which tasks depend on others, and the critical path.

**Risk:** something that may go wrong. Steps: identify, estimate, plan, watch. **Risk exposure = probability × loss.** The plan is called **RMMM**: mitigation, monitoring, management.

**Worked example.** A 30% chance of losing ₹2,00,000: exposure = ₹60,000.

**Brooks's law:** adding people to a late project makes it later.

**Exam tip.** Basic COCOMO uses only size. Intermediate adds 15 cost drivers. Detailed applies them to each phase.

**Quick check.** Which size measure does not depend on the programming language?

<details>
<summary>Show the answer</summary>

Function points.

</details>

**Asked in:** [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q22.

### Size-oriented metrics

Divide a measure by the size of the software (in KLOC), so that projects can be compared.

**Worked example.** Project A: 20 KLOC, 40 errors, 10 person-months, ₹8 lakh.

- Errors per KLOC: 40/20 = **2**
- KLOC per person-month: 20/10 = **2**
- Cost per KLOC: 8/20 = **₹0.4 lakh**

**Weak point:** they depend on the programming language, because one line of Python may do the work of five lines of C. **Function-oriented metrics** divide by function points instead, which do not depend on the language.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q41.

### Function points, worked

| Item | Count | Average weight | Total |
|---|---|---|---|
| External inputs | 10 | 4 | 40 |
| External outputs | 5 | 5 | 25 |
| Inquiries | 4 | 4 | 16 |
| Internal files | 3 | 10 | 30 |
| External interfaces | 2 | 7 | 14 |

UFP = 125. If the 14 scores add up to 40: FP = 125 × (0.65 + 0.40) = **131.25**.

If one person finishes 10 FP a month, the effort is about 13 person-months.

### LOC-based estimation, worked

Guess three sizes for each part: optimistic a, likely m, pessimistic b. **Expected = (a + 4m + b)/6.**

**Worked example.** a = 4600, m = 6900, b = 8600: (4600 + 27,600 + 8600)/6 = **6800 lines**.

With 620 lines per person-month it needs about 11 person-months. At ₹80,000 a month, that is about ₹8.8 lakh.

### COCOMO in detail

**Three modes:** organic (2 to 50 KLOC, small and familiar), semi-detached (50 to 300, mixed), embedded (tight hardware and rules).

```mermaid
flowchart LR
  R["COCOMO modes"] --> N0["Organic: small, known work"]
  R --> N1["Semi-detached: mixed"]
  R --> N2["Embedded: tight limits"]
```

**Worked example.** Semi-detached, 100 KLOC: effort = 3.0 × 100^1.12 = 3.0 × 173.8 ≈ 521 person-months. Time = 2.5 × 521^0.35 ≈ 22.3 months. Team ≈ 23 people.

**Intermediate:** multiply by the **effort adjustment factor (EAF)** from 15 cost drivers, such as reliability needed and staff skill. **COCOMO II** is the newer version, with application composition, early design and post-architecture stages.

**Asked in:** [June 2025](../../previous-papers/2025.md?id=june-2025) Q32.

### COCOMO with a schedule limit, worked

**Worked example.** Size 40 KLOC. Simplified numbers: effort = 3 × KLOC, time = 2.5 × √effort.

1. Effort = 120 person-months.
2. With 10% spare: 132.
3. Time from 120: 2.5 × 10.95 ≈ **27.4 months**.
4. Average team = 120/27.4 ≈ 4.4 people.
5. If only 3 people may work: 132/3 = **44 months**.
6. Cost at ₹80,000 a person-month: 132 × 80,000 = ₹1.056 crore.

**Hours:** = 1200 person-hours with 5 people at 8 hours a day: 1200/40 = 30 days.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q66; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q141, Q142, Q143, Q144, Q145.

### Other estimation models

**Putnam (software equation)** links size, effort and time. Shortening the time raises the effort very steeply. **Halstead** counts operators and operands: with n₁, n₂ different ones and N₁, N₂ in total, **length** N = N₁ + N₂, **vocabulary** n = n₁ + n₂, **volume** V = N log₂ n.

**Worked example.** N = 50, n = 16: V = 50 × 4 = 200.

**Expert judgement (Delphi):** experts guess alone, compare and guess again. **Decomposition:** split and add up.

**Asked in:** [December 2024](../../previous-papers/2024.md?id=december-2024) Q13.

### Cost and team-size questions, worked

**Worked example.** 24,000 LOC at 600 LOC per person-month = 40 person-months. With 5 developers: 8 months. At ₹60,000 each per month: 40 × 60,000 = **₹24 lakh**.

**Worked example.** 240 FP at 6 FP per person-month = 40 person-months. A team of 4 needs **10 months**.

**Worked example.** FP to LOC: 200 FP × 50 LOC per FP = 10,000 LOC = 10 KLOC. Put 10 in COCOMO.

**Always:** effort = size ÷ productivity; time = effort ÷ people; cost = effort × monthly rate.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q46, Q48; [July 2018](../../previous-papers/july-2018-paper-2.md) Q11; [November 2020](../../previous-papers/2020.md?id=november-2020) Q21, Q22; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q25, Q89.

### Scheduling, staffing and timeline charts

| Task | W1 | W2 | W3 | W4 | W5 |
|---|---|---|---|---|---|
| Needs | ■ | ■ | | | |
| Design | | ■ | ■ | | |
| Code | | | ■ | ■ | |
| Test | | | | ■ | ■ |

This is a **timeline (Gantt) chart**: easy to read, but it does not clearly show which task waits for which. **PERT** shows that.

**40-20-40 rule:** about 40% of the effort for analysis and design, 20% for code and 40% for testing. Staff numbers rise, peak near delivery and fall (**Rayleigh curve**).

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q34.

### Earned value

- **PV** planned value: work that should be done by now.
- **EV** earned value: work actually done.
- **AC** actual cost.

**SPI = EV/PV** and **CPI = EV/AC**. Below 1 is bad.

**Worked example.** PV ₹100, EV ₹80, AC ₹90 (thousands): SPI = 0.8 (late), CPI = 0.89 (over the budget).

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q6.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Size

| | LOC | Function points |
|---|---|---|
| Counts | Lines | What the user gets |
| Language | Depends on it | **Independent** |
| Known | After coding | From requirements |

#### Function points

| | Simple | Average | Complex |
|---|---|---|---|
| External inputs | 3 | 4 | 6 |
| External outputs | 4 | 5 | 7 |
| Enquiries | 3 | 4 | 6 |
| Internal files | 7 | 10 | 15 |
| Interfaces | 5 | 7 | 10 |

> FP = total count × (0.65 + 0.01 × ΣFᵢ), with 14 factors of 0 to 5

The adjustment runs from 0.65 to 1.35.

**Worked example.** All average: 20 inputs, 10 outputs, 5 enquiries, 4 files, 2 interfaces; ΣF = 42. Count = 80 + 50 + 20 + 40 + 14 = 204. FP = 204 × 1.07 = **218.28**.

### Effort and cost

**Three-point estimate:** (optimistic + 4 × likely + pessimistic)/6. For 4,600, 6,900 and 8,600 lines: 6,800.

**Methods:** expert judgement, *Delphi* (experts answer alone, in rounds), analogy, decomposition, formulas.

#### COCOMO (Boehm, 1981)

> Effort E = a × KLOC^b person-months. Time D = 2.5 × E^d months. People = E/D.

| Mode | a | b | d | Project |
|---|---|---|---|---|
| Organic | 2.4 | 1.05 | 0.38 | Small team, familiar work |
| Semi-detached | 3.0 | 1.12 | 0.35 | Mixed |
| Embedded | 3.6 | 1.20 | 0.32 | Tight limits, hardware |

**Worked example.** Organic, 32 KLOC: E = 2.4 × 32^1.05 = **91** person-months; D = 2.5 × 91^0.38 = **14** months; people ≈ **6.5**.

| Form | Uses |
|---|---|
| Basic | Size only |
| Intermediate | Size and **15 cost drivers** |
| Detailed | Drivers for each phase and module |

**COCOMO II** (2000) fits modern work: application composition, early design, post-architecture stages; object points, FP or LOC.

**Putnam's model:** effort falls steeply if more time is allowed, as 1/t⁴. **Halstead:** with n₁, n₂ distinct and N₁, N₂ total operators and operands: vocabulary n = n₁ + n₂, length N = N₁ + N₂, **volume V = N log₂ n**.

### Scheduling

**Start here.** Split the work into tasks, find which must wait, give each a person and a date.

```mermaid
gantt
  dateFormat YYYY-MM-DD
  axisFormat %d %b
  section Plan
  Requirements :a, 2026-01-05, 10d
  section Build
  Design       :b, after a, 8d
  Code         :c, after b, 15d
  section Check
  Write tests  :d, after a, 12d
  Run tests    :e, after c, 7d
```

- A **timeline (Gantt) chart** shows time and overlap well, dependencies poorly. PERT and CPM show dependencies: see [Optimization](../unit-01/08-optimization.md).
- **40-20-40 rule:** about 40% analysis and design, 20% code, 40% testing.
- **Staffing** follows the Rayleigh curve: few people at first, most in the middle, few at the end.

#### Earned value

| | Meaning | Example |
|---|---|---|
| PV (BCWS) | Planned value by today | 100 |
| EV (BCWP) | Value of the work done | 80 |
| AC (ACWP) | Money spent | 90 |

SPI = EV/PV = **0.8**: behind schedule. CPI = EV/AC = **0.89**: over budget. Below 1 is bad for both.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. Unadjusted count 300, ΣF = 35. Find FP.
2. SPI = 1.1 and CPI = 0.9. What is the state of the project?

<details>
<summary>Show answers</summary>

1. **300**. The factor is 1.00.
2. **Ahead of schedule, over budget**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Function points.* A project has 80 function points and the team makes 5 a week. How long does it take?

- (A) 13 weeks
- (B) 20 weeks
- (C) 16 weeks
- (D) 400 weeks

<details><summary>Show answer</summary>

**(C)** 16 weeks

80/5 = 16.

</details>

**Q2.** *COCOMO modes.* Match each mode with its project.

| | List I | | List II |
|---|---|---|---|
| **A** | Organic | **I** | Small team, familiar problem |
| **B** | Semi-detached | **II** | Used in intermediate COCOMO |
| **C** | Embedded | **III** | Mixed team, medium size |
| **D** | Cost drivers | **IV** | Tight limits of hardware and rules |

Options:

- (A) A-I, B-II, C-IV, D-III
- (B) A-I, B-III, C-IV, D-II
- (C) A-II, B-III, C-I, D-IV
- (D) A-IV, B-III, C-II, D-I

<details><summary>Show answer</summary>

**(B)** A-I, B-III, C-IV, D-II

The last line belongs to a stage of the model, not to a mode.

</details>

**Q3.** *Earned value.* BCWP is ₹90,000 and ACWP is ₹1,00,000. What is the cost performance index?

- (A) 1.90
- (B) 1.11
- (C) 0.10
- (D) 0.90

<details><summary>Show answer</summary>

**(D)** 0.90

90/100 = 0.9: below 1, so the project is too dear.

</details>

**Q4.** *Brooks's law.* Adding people to a late project makes it later, because

- **A.** new people must be trained
- **B.** more people need more talking to each other
- **C.** new people always work more slowly for ever
- **D.** work cannot always be split

Options:

- (A) B, C and D only
- (B) A, B and D only
- (C) A and B only
- (D) A only

<details><summary>Show answer</summary>

**(B)** A, B and D only

With n people there are n(n − 1)/2 possible links.

</details>

**Q5.** *LOC estimation.* The optimistic, most likely and pessimistic sizes of a module are 3000, 5000 and 13,000 LOC. The expected size is

- (A) 5000 LOC
- (B) 6000 LOC
- (C) 8000 LOC
- (D) 7000 LOC

<details><summary>Show answer</summary>

**(B)** (3000 + 4 × 5000 + 13,000)/6 = 36,000/6 = 6000.

</details>

**Q6.** *Timeline chart.* On a timeline (Gantt) chart, a diamond usually marks

- (A) A decision
- (B) A risk
- (C) A milestone
- (D) A task on the critical path

<details><summary>Show answer</summary>

**(C)** Bars show tasks over the calendar. In a flowchart, a diamond is a decision.

</details>

## Past papers

16 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 141, 142, 143, 144, 145 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 32 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 13 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 25, 66, 89 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 6 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 22 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 41 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 21, 22 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 34 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q46: 352 FP, 8 FP per person-month, four-person team.
- Q48: Basic COCOMO: 1000 FP, 50 LOC per FP, given constants.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q11: 33,480 LOC, 620 LOC per person-month, 6 developers, ₹50,000 a month.
