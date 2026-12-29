# Estimation and scheduling

[Back to Unit 6 lessons](../unit-06.md) · [Detailed notes for this unit](../../paper-2/06-software-engineering.md)

*How big, how long, how much: LOC, function points, COCOMO, risk, project timeline*

**In this lesson:** the basics; Function points, worked; LOC-based estimation, worked; COCOMO in detail; Other estimation models; Scheduling, staffing and timeline charts; Earned value; Cost and team-size questions, worked; COCOMO with a schedule limit, worked; Size-oriented metrics.

**Exam weight:** 19 questions in 11 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q22.

## Function points, worked

| Item | Count | Average weight | Total |
|---|---|---|---|
| External inputs | 10 | 4 | 40 |
| External outputs | 5 | 5 | 25 |
| Inquiries | 4 | 4 | 16 |
| Internal files | 3 | 10 | 30 |
| External interfaces | 2 | 7 | 14 |

UFP = 125. If the 14 scores add up to 40: FP = 125 × (0.65 + 0.40) = **131.25**.

If one person finishes 10 FP a month, the effort is about 13 person-months.

## LOC-based estimation, worked

Guess three sizes for each part: optimistic a, likely m, pessimistic b. **Expected = (a + 4m + b)/6.**

**Worked example.** a = 4600, m = 6900, b = 8600: (4600 + 27,600 + 8600)/6 = **6800 lines**.

With 620 lines per person-month it needs about 11 person-months. At ₹80,000 a month, that is about ₹8.8 lakh.

## COCOMO in detail

**Three modes:** organic (2 to 50 KLOC, small and familiar), semi-detached (50 to 300, mixed), embedded (tight hardware and rules).

**Worked example.** Semi-detached, 100 KLOC: effort = 3.0 × 100^1.12 = 3.0 × 173.8 ≈ 521 person-months. Time = 2.5 × 521^0.35 ≈ 22.3 months. Team ≈ 23 people.

**Intermediate:** multiply by the **effort adjustment factor (EAF)** from 15 cost drivers, such as reliability needed and staff skill. **COCOMO II** is the newer version, with application composition, early design and post-architecture stages.

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q32.

## Other estimation models

**Putnam (software equation)** links size, effort and time. Shortening the time raises the effort very steeply. **Halstead** counts operators and operands: with n₁, n₂ different ones and N₁, N₂ in total, **length** N = N₁ + N₂, **vocabulary** n = n₁ + n₂, **volume** V = N log₂ n.

**Worked example.** N = 50, n = 16: V = 50 × 4 = 200.

**Expert judgement (Delphi):** experts guess alone, compare and guess again. **Decomposition:** split and add up.

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q13.

## Scheduling, staffing and timeline charts

| Task | W1 | W2 | W3 | W4 | W5 |
|---|---|---|---|---|---|
| Needs | ■ | ■ | | | |
| Design | | ■ | ■ | | |
| Code | | | ■ | ■ | |
| Test | | | | ■ | ■ |

This is a **timeline (Gantt) chart**: easy to read, but it does not clearly show which task waits for which. **PERT** shows that.

**40-20-40 rule:** about 40% of the effort for analysis and design, 20% for code and 40% for testing. Staff numbers rise, peak near delivery and fall (**Rayleigh curve**).

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q34.

## Earned value

- **PV** planned value: work that should be done by now.
- **EV** earned value: work actually done.
- **AC** actual cost.

**SPI = EV/PV** and **CPI = EV/AC**. Below 1 is bad.

**Worked example.** PV ₹100, EV ₹80, AC ₹90 (thousands): SPI = 0.8 (late), CPI = 0.89 (over the budget).

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q6.

## Cost and team-size questions, worked

**Worked example.** 24,000 LOC at 600 LOC per person-month = 40 person-months. With 5 developers: 8 months. At ₹60,000 each per month: 40 × 60,000 = **₹24 lakh**.

**Worked example.** 240 FP at 6 FP per person-month = 40 person-months. A team of 4 needs **10 months**.

**Worked example.** FP to LOC: 200 FP × 50 LOC per FP = 10,000 LOC = 10 KLOC. Put 10 in COCOMO.

**Always:** effort = size ÷ productivity; time = effort ÷ people; cost = effort × monthly rate.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q46, Q48; [July 2018](../../previous-papers/july-2018-paper-2.md) Q11; [November 2020](../../previous-papers/sessions/november-2020.md) Q21, Q22; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q25, Q89.

## COCOMO with a schedule limit, worked

**Worked example.** Size 40 KLOC. Simplified numbers: effort = 3 × KLOC, time = 2.5 × √effort.

1. Effort = 120 person-months.
2. With 10% spare: 132.
3. Time from 120: 2.5 × 10.95 ≈ **27.4 months**.
4. Average team = 120/27.4 ≈ 4.4 people.
5. If only 3 people may work: 132/3 = **44 months**.
6. Cost at ₹80,000 a person-month: 132 × 80,000 = ₹1.056 crore.

**Hours:** = 1200 person-hours with 5 people at 8 hours a day: 1200/40 = 30 days.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q66; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q141, Q142, Q143, Q144, Q145.

## Size-oriented metrics

Divide a measure by the size of the software (in KLOC), so that projects can be compared.

**Worked example.** Project A: 20 KLOC, 40 errors, 10 person-months, ₹8 lakh.

- Errors per KLOC: 40/20 = **2**
- KLOC per person-month: 20/10 = **2**
- Cost per KLOC: 8/20 = **₹0.4 lakh**

**Weak point:** they depend on the programming language, because one line of Python may do the work of five lines of C. **Function-oriented metrics** divide by function points instead, which do not depend on the language.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q41.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q46: 352 FP, 8 FP per person-month, four-person team.
- Q48: Basic COCOMO: 1000 FP, 50 LOC per FP, given constants.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q11: 33,480 LOC, 620 LOC per person-month, 6 developers, ₹50,000 a month.

---

[Previous: Software quality](../unit-06/04-software-quality.md) · [Next: Testing](../unit-06/06-testing.md)
