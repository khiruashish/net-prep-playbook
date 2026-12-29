# Software quality

[Back to Unit 6 lessons](../unit-06.md) · [Detailed notes for this unit](../../paper-2/06-software-engineering.md)

*Is it good? McCall’s factors, ISO 9126, reviews, CMM levels, reliability*

**In this lesson:** the basics; McCall and ISO 9126 side by side; Quality control, assurance and cost of quality; Reviews and defect removal; Risk management; RMMM with an example; Software reliability; CMM levels and availability, worked; Static and dynamic metrics; reliability from failures; Naming risks; when must it be repaired?.

**Exam weight:** 21 questions in 11 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

**Quality** means the software does what is needed, reliably, and is pleasant to use and change.

**McCall's factors** come in three groups:

- **Using it (operation):** correctness, reliability, efficiency, integrity, usability.
- **Changing it (revision):** maintainability, flexibility, testability.
- **Moving it (transition):** portability, reusability, interoperability.

**ISO 9126** has six: functionality, reliability, usability, efficiency, maintainability, portability. **ISO 25010** is its newer replacement.

**Quality assurance (QA)** improves the process, to prevent faults. **Quality control (QC)** checks the product, to find faults.

**Reviews:** a **walkthrough** is informal, led by the author. An **inspection** is formal, with trained roles and a checklist. Reviews find faults early, when they are cheap.

**CMM levels:** 1 **Initial** (chaotic), 2 **Repeatable**, 3 **Defined** (written standard process), 4 **Managed** (measured), 5 **Optimizing** (always improving).

**Reliability:** **MTTF** = average time until it fails. **MTTR** = average time to repair. **MTBF** = MTTF + MTTR. **Availability** = MTTF / (MTTF + MTTR).

**Worked example.** MTTF 98 hours, MTTR 2 hours: availability = 98 / 100 = 98%.

**Six Sigma** aims at no more than 3.4 defects per million chances, using **DMAIC**: define, measure, analyse, improve, control.

**Exam tip.** Error (a person's mistake) → fault or bug (in the code) → failure (seen by the user).

**Quick check.** At which CMM level is the process first standardised for the whole organisation?

<details>
<summary>Show the answer</summary>

Level 3, Defined.

</details>

## McCall and ISO 9126 side by side

| McCall group | Factors | Question |
|---|---|---|
| Operation | Correctness, reliability, efficiency, integrity, usability | Does it work well now? |
| Revision | Maintainability, flexibility, testability | Can I fix and change it? |
| Transition | Portability, reusability, interoperability | Can I use it elsewhere? |

**ISO 9126 (six):** functionality, reliability, usability, efficiency, maintainability, portability.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q83; [June 2025](../../previous-papers/sessions/june-2025.md) Q10, Q25.

## Quality control, assurance and cost of quality

| | Assurance (QA) | Control (QC) |
|---|---|---|
| Looks at | The process | The product |
| Aim | Prevent faults | Find faults |
| Example | Coding standards, training | Testing, inspection |

**Cost of quality:** **prevention** (training), **appraisal** (testing), **internal failure** (fixing before delivery), **external failure** (complaints, lost trust). A fault found after delivery costs many times more than one found in the needs stage.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q51.

## Reviews and defect removal

**DRE (defect removal efficiency)** = E ÷ (E + D), where E = faults found before delivery and D = after.

**Worked example.** 90 found before and 10 after: DRE = 90%.

A **formal technical review** has 3 to 5 people, lasts under 2 hours, needs preparation, and judges the product, not the person.

## Risk management

| Kind | Example |
|---|---|
| Project | Two people leave |
| Technical | A new tool does not work |
| Business | Nobody wants the product |
| Known / predictable / unpredictable | Late plan / staff turnover / flood |

**Risk table:** list each risk with its probability and impact, sort, and manage those above a cut-off line.

**Worked example.** 60 parts are to be reused, but 30% will have to be built new: 18 parts × 100 lines × ₹1,000 per line = ₹18,00,000. If the chance is 80%, exposure = **₹14,40,000**.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q56; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q22.

## RMMM with an example

Risk: key staff may leave (70%).

- **Mitigation** (before): find out why people leave, share knowledge, write documents.
- **Monitoring** (during): watch morale, pay and other offers.
- **Management** (if it happens): a trained backup takes over.

**Reactive** strategy waits for trouble. **Proactive** strategy plans for it.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q59.

## Software reliability

Hardware wears out, giving a **bathtub curve**: many early failures, few in the middle, many at the end. Software does not wear out, but each change can add new faults.

**Worked example.** Failure rate λ = 0.01 per hour. MTTF = 1/λ = 100 hours. The chance of running 10 hours without failure is e^(−0.1) ≈ **0.905**.

**Reliability** is no failure for a time. **Availability** is being up when needed. **Safety** is that a failure harms nobody.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q49.

## CMM levels and availability, worked

| Level | Key word | Typical practice |
|---|---|---|
| 1 Initial | Chaos | Success depends on heroes |
| 2 Repeatable | Project management | Plans, tracking, configuration management |
| 3 Defined | Standard process | Training, peer reviews |
| 4 Managed | Numbers | Quality measured |
| 5 Optimising | Improvement | Preventing faults |

**Worked example.** 10 crashes a year with 3 minutes each: 30 minutes down out of 525,600. Availability = 1 − 30/525,600 = **99.994%**.

**Risks by kind:** business risks include building something nobody wants (market), something that does not fit the plan (**strategic**), losing support (management) or money (budget). Lack of people is a **staffing** (project) risk.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q42; [July 2018](../../previous-papers/july-2018-paper-2.md) Q14, Q15; [November 2020](../../previous-papers/sessions/november-2020.md) Q68; [November 2021](../../previous-papers/sessions/november-2021.md) Q18; [December 2024](../../previous-papers/sessions/december-2024.md) Q87.

## Static and dynamic metrics; reliability from failures

**Static metrics** are measured without running: length, complexity, depth of inheritance. **Dynamic metrics** are measured while running: time taken, number of failures.

**Worked example.** Times between failures: 4, 6, 5, 5 hours. MTBF = 5 hours, λ = 0.2. The chance of one hour without failure = e^(−0.2) ≈ **0.82**.

**Security risk = chance × loss.** Common web risks: injection, broken login, wrong settings, scripts put in by others (XSS).

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q30, Q43; [June 2023](../../previous-papers/sessions/june-2023.md) Q71, Q72.

## Naming risks; when must it be repaired?

| Risk | Example |
|---|---|
| Project | Staff leave, money runs out |
| Technical | The design cannot be built |
| Business | Nobody wants the product |
| Known / predictable | Seen in past projects |
| Unpredictable | Comes as a surprise |

**Availability** = MTBF/(MTBF + MTTR). Example: Failure every 1000 minutes, wanted 99.9%: MTTR ≈ 1000 × 0.001/0.999 ≈ **1 minute**.

**Quality control:** checks the **product** (reviews, tests). **Quality assurance:** checks and reports on the **process**.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q85; [November 2021](../../previous-papers/sessions/november-2021.md) Q15; [December 2024](../../previous-papers/sessions/december-2024.md) Q8.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q42: Which is not in McCall's model?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q14: 20 crashes in a year, 2 minutes each. Availability?
- Q15: Match the five CMM levels with their descriptions.

---

[Previous: Software design](../unit-06/03-software-design.md) · [Next: Estimation and scheduling](../unit-06/05-estimation-and-scheduling.md)
