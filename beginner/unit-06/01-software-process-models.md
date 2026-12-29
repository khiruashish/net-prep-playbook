# Software process models

[Back to Unit 6 lessons](../unit-06.md) · [Detailed notes for this unit](../../paper-2/06-software-engineering.md)

*The steps of building software: waterfall, prototype, spiral, evolutionary, agile, web engineering*

**In this lesson:** the basics; The generic process and umbrella activities; Prescriptive models compared; Component-based, aspect-oriented and formal methods; Agile values and principles; Agile methods compared; Project management: the four Ps; Web engineering; Cleanroom, spiral anchor points and why software declines; ERP and e-commerce models; Test-driven development, CI and FDD steps; More process models by key phrase.

**Exam weight:** 35 questions in 16 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

**Software engineering** is building software in a planned way, as an engineer builds a bridge. A **process model** is the order of the steps: understand, design, code, test, deliver, maintain.

- **Waterfall:** one step after another, no going back. Good when the needs are clear and fixed.
- **V-model:** waterfall with a matching test for every stage.
- **Prototype:** make a quick sample, show it, improve it. Good when the user is unsure.
- **Incremental:** deliver in useful pieces.
- **Spiral (Boehm):** repeat loops of plan, study the risks, build, review. Good for large, risky projects.
- **RAD:** very fast building using ready parts.

**Agile** works in short rounds, welcomes change and talks to the user often. The Agile Manifesto values people, working software, customer cooperation and responding to change.

- **Scrum:** a **sprint** of 1 to 4 weeks. Roles: **product owner** (what to build), **scrum master** (removes obstacles), **developers**. The **product backlog** is the to-do list. A **daily scrum** is a 15-minute talk.
- **Extreme programming (XP):** pair programming, tests first, small releases.

**Web engineering** applies the same care to websites, which change often and serve many kinds of users.

**Worked example.** A hospital wants new software but cannot explain what it needs. Choose prototyping: show screens early and let them react.

**Exam tip.** Spiral = risk. Waterfall = fixed needs. Prototype = unclear needs. Match the keyword in the question.

**Quick check.** Which model puts risk analysis in every loop?

<details>
<summary>Show the answer</summary>

Spiral.

</details>

## The generic process and umbrella activities

Every model uses the same five **framework activities**: **communication** (talk to the customer), **planning**, **modelling** (analysis and design), **construction** (code and test), **deployment** (deliver and get feedback). They differ only in the order and repetition.

**Umbrella activities** run all the time: tracking, risk, quality, reviews, measurement, configuration management.

A **task set** is the real list of small jobs for one project. A **process pattern** is a proven solution to a common process problem.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q43.

## Prescriptive models compared

| Model | Choose when | Weak point |
|---|---|---|
| Waterfall | Needs are clear and fixed | Late surprises |
| V-model | Testing is critical | Not flexible |
| Incremental | Core parts are needed early | Needs a good overall plan |
| RAD | 60 to 90 days, enough people, clear modules | Not for high technical risk |
| Prototype | Needs are unclear | User may think the sample is final |
| Spiral | Large and risky | Needs risk experts |
| Concurrent | Many parts progress at once | Hard to track |

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q57; [November 2021](../../previous-papers/sessions/november-2021.md) Q17; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q81; [December 2023](../../previous-papers/sessions/december-2023.md) Q60.

## Component-based, aspect-oriented and formal methods

**Component-based development:** build by joining ready parts, as with LEGO. Steps: find the parts, check them, adapt them, join, test.

**Aspect-oriented development:** some needs, such as logging and security, are spread through all modules. They are called **crosscutting concerns**. An **aspect** writes them once and joins them in at chosen places.

**Formal methods:** describe the software with mathematics (Z notation, VDM) and prove it right. Costly; used where lives depend on it. **Cleanroom** engineering aims to prevent faults by proof and statistical testing.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q13.

## Agile values and principles

The manifesto prefers individuals and interactions over processes and tools; working software over heavy documents; customer cooperation over contract bargaining; and responding to change over following a plan. The things on the right still have value, but less.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q59; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q53.

## Agile methods compared

| Method | Special idea |
|---|---|
| XP | Pair programming, test first, refactoring, user stories |
| Scrum | Sprints, backlog, daily meeting |
| ASD (adaptive) | Speculate, collaborate, learn |
| DSDM | Time is fixed; features may be dropped. The 80–20 idea |
| FDD | Plan and build by small features, two weeks or less |
| Crystal | A family; choose by team size and danger |
| Kanban | A board with limits on work in progress |

**Scrum flow:**

```mermaid
flowchart LR
  P[Product backlog] --> S[Sprint planning] --> B[Sprint backlog] --> W[Sprint, daily scrum] --> I[Working increment] --> R[Review and retrospective] --> P
```

**Worked example.** A team finishes 30, 34 and 32 story points in three sprints. Its **velocity** is 32. A backlog of 160 points needs about 5 sprints.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q84; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q15, Q22.

## Project management: the four Ps

**People** (the most important), **product** (what to build), **process** (how), **project** (the work itself). Team styles: **democratic** (equal, good for hard new problems), **chief programmer** (one leader, good for clear, quick work), and mixed.

**Worked example.** Paths of communication in a team of n: n(n − 1)/2. For 5 people 10; for 10 people 45. This is why large teams slow down.

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q54; [June 2026](../../previous-papers/sessions/june-2026.md) Q102.

## Web engineering

Web apps are **network-intensive**, serve unknown users, change all the time and must be safe and quick. Steps: formulate the goal, plan, analyse (content, interaction, function, configuration), design (interface, look, content, navigation, architecture), build, test. Test on many browsers, screens and load levels.

## Cleanroom, spiral anchor points and why software declines

**Cleanroom:** formal specification, incremental work, **static** checking by proof, and statistical testing. There is no unit testing by the author.

**Spiral, anchor point milestones** (Boehm's WINWIN version): **LCO** life-cycle objectives, **LCA** life-cycle architecture, **IOC** initial operational capability.

**Software does not wear out; it deteriorates** because of repeated changes, each of which may add faults.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q41, Q44; [November 2017](../../previous-papers/november-2017-paper-2.md) Q41, Q43; [July 2018](../../previous-papers/july-2018-paper-2.md) Q19; [December 2018](../../previous-papers/sessions/december-2018.md) Q55; [November 2021](../../previous-papers/sessions/november-2021.md) Q19; [December 2024](../../previous-papers/sessions/december-2024.md) Q39; [June 2025](../../previous-papers/sessions/june-2025.md) Q20.

## ERP and e-commerce models

Older papers have a few questions on business systems.

**ERP** (enterprise resource planning) joins finance, stock, staff, buying and sales in one system with shared data. It works across departments in real time but costs much to introduce.

| Model | Between | Example |
|---|---|---|
| B2C | Business and customer | Online shop |
| B2B | Businesses | Wholesale portal |
| C2C | Customers | Second-hand site |
| C2B | Customer offers, business buys | Freelancer sites |
| G2C | Government and citizen | Tax portal |

**Affiliate:** partners earn for links. **Viral:** people tell people. **Group purchase:** join to get a discount. **Barter:** exchange goods. **EDI:** standard electronic business documents. **SCM:** supply chain management. **CRM:** customer relationship management.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q46, Q50; [November 2017](../../previous-papers/november-2017-paper-2.md) Q47.

## Test-driven development, CI and FDD steps

- **Test-driven development (TDD):** write a failing test → write code to pass it → clean up. Repeat.
- **Continuous integration (CI):** everyone joins their work to the main branch often, and tests run by themselves.
- **DevOps:** development and operation work as one, with automatic delivery.

**FDD, five steps in order:** overall model → feature list → plan by feature → design by feature → build by feature.

| Model | Key phrase |
|---|---|
| Waterfall | Clear, fixed needs |
| Prototype | Needs not well understood |
| Evolutionary | Large problem, delivered in growing versions |
| Spiral | Risk analysis |

**Software product line:** a family of related products built from shared parts, such as phone models with one common base.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q10; [June 2026](../../previous-papers/sessions/june-2026.md) Q100, Q103.

## More process models by key phrase

| Model | Key phrase |
|---|---|
| RAD | Very short cycle, built from parts, several teams at once |
| Incremental | First delivery is the **core product** |
| V-model | Each design step has a matching test |
| Concurrent | Activities change **state** when events trigger them |
| Reuse-oriented | Find parts → change the needs → design with reuse → join |
| Fourth generation (4GT) | Describe **what** you want; a tool makes the code |
| Cleanroom | Prove it correct, test with statistics |

**Prototype, in order:** quick talk about needs → quick design → build → customer tries it → improve.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q17; [September 2022](../../previous-papers/sessions/september-2022.md) Q25, Q42, Q68; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q81; [December 2023](../../previous-papers/sessions/december-2023.md) Q82, Q89; [December 2024](../../previous-papers/sessions/december-2024.md) Q1; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q140.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q41: What does software engineering cover?
- Q44: When is prototyping useful?
- Q46: Match e-commerce models.
- Q50: Statements on ERP.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q41: Why does software deteriorate?
- Q43: Which is *not* an agile idea?
- Q47: Which statement on ERP is true?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q19: Which is not a cleanroom strategy?

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/06-software-process-models.md), in the style of the exam.

---

[Previous: Distributed systems](../unit-05/11-distributed-systems.md) · [Next: Requirements](../unit-06/02-requirements.md)
