# Quality, risk, estimation and scheduling

[Back to Unit 6](../06-software-engineering.md)

**Syllabus covered:** McCall and ISO 9126 factors; quality control and assurance; risk management and RMMM; reliability; software sizing; LOC and FP estimation; estimation models; COCOMO; scheduling and staffing; timeline charts.

## Quality

**Start here.** Quality has two sides: the product *follows its specification*, and the *user is satisfied*.

| | Quality control | Quality assurance |
|---|---|---|
| About | The **product** | The **process** |
| Work | Test, inspect | Standards, audits, training |
| Aim | Find defects | Prevent defects |

**McCall's 11 factors**

| Product operation | Product revision | Product transition |
|---|---|---|
| Correctness, reliability, efficiency, integrity, usability | Maintainability, flexibility, testability | Portability, reusability, interoperability |

**ISO 9126: six factors:** functionality, reliability, usability, efficiency, maintainability, portability. (Its successor ISO 25010 of 2011 has eight, with security and compatibility added.)

**Cost of quality:** prevention, appraisal, internal failure (found before delivery), external failure (found by the customer; the dearest).

**Defect removal efficiency** = E/(E + D), where E is found before delivery and D after. 90 and 10 give **0.9**.

**Formal technical review:** 3 to 5 people, prepared, under 2 hours, a small part of the product. *Review the product, not the producer.* Find problems; do not solve them there.

## Reliability

- **MTBF = MTTF + MTTR** (time to failure + time to repair).
- **Availability** = MTTF/(MTTF + MTTR). With 98 hours and 2 hours: **98%**.
- Constant failure rate λ: R(t) = e^(−λt).
- **Series:** reliabilities multiply. 0.9 × 0.9 = 0.81. **Parallel:** 1 − 0.1 × 0.1 = 0.99.

Hardware failures follow a *bathtub* curve. Software has no wear-out phase, but changes make it jump up.

## Risk

**Start here.** A risk is something that *may* happen and would hurt. *Reactive* teams fight fires. *Proactive* teams plan first.

| Kind | Threatens |
|---|---|
| Project | Schedule, budget, staff |
| Technical | Quality, feasibility |
| Business | The need for the product |

```mermaid
flowchart LR
  I[Identify] --> P[Estimate chance and loss] --> R[Rank] --> M["RMMM: mitigate, monitor, manage"]
```

> Risk exposure = probability × cost

*Example.* A 60% chance to lose 10 ready components, which cost ₹50,000 each to build: 0.6 × 5,00,000 = **₹3,00,000**.

**RMMM for "a key person may leave":** *mitigate* (share knowledge, good conditions), *monitor* (watch morale), *manage* (the backup person takes over).

**Risk leverage** = (exposure before − exposure after) ÷ cost of the action.

## Size

| | LOC | Function points |
|---|---|---|
| Counts | Lines | What the user gets |
| Language | Depends on it | **Independent** |
| Known | After coding | From requirements |

### Function points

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

## Effort and cost

**Three-point estimate:** (optimistic + 4 × likely + pessimistic)/6. For 4,600, 6,900 and 8,600 lines: 6,800.

**Methods:** expert judgement, *Delphi* (experts answer alone, in rounds), analogy, decomposition, formulas.

### COCOMO (Boehm, 1981)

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

## Scheduling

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

- A **timeline (Gantt) chart** shows time and overlap well, dependencies poorly. PERT and CPM show dependencies: see [Optimization](../unit-01/07-optimization.md).
- **40-20-40 rule:** about 40% analysis and design, 20% code, 40% testing.
- **Staffing** follows the Rayleigh curve: few people at first, most in the middle, few at the end.

### Earned value

| | Meaning | Example |
|---|---|---|
| PV (BCWS) | Planned value by today | 100 |
| EV (BCWP) | Value of the work done | 80 |
| AC (ACWP) | Money spent | 90 |

SPI = EV/PV = **0.8**: behind schedule. CPI = EV/AC = **0.89**: over budget. Below 1 is bad for both.

## Check yourself

1. Which are the three product revision factors of McCall?
2. A system fails once in 200 hours on average and needs 5 hours to repair (MTTF 200). Find the availability.
3. Unadjusted count 300, ΣF = 35. Find FP.
4. SPI = 1.1 and CPI = 0.9. What is the state of the project?

<details>
<summary>Show answers</summary>

1. **Maintainability, flexibility, testability**.
2. **97.6%**. 200/205.
3. **300**. The factor is 1.00.
4. **Ahead of schedule, over budget**.

</details>
