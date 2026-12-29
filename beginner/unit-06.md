# Unit 6 from zero: Software Engineering

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/06-software-engineering.md)

## Software process models

*The steps of building software: waterfall, prototype, spiral, evolutionary, agile, web engineering*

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

## Requirements

*Writing down what the user needs: functional, non-functional, use cases, data-flow diagrams, SRS*

A **requirement** is something the software must do or be. Mistakes here are the costliest, because everything else is built on them.

- **Functional:** what it does. "The user can book a ticket."
- **Non-functional:** how well it does it. "A page opens in 2 seconds." This covers speed, safety and ease of use.

**Steps:** **elicitation** (collect, by interviews and watching), **analysis** (find conflicts and gaps), **specification** (write the SRS), **validation** (check with the user) and **management** (handle changes).

The **SRS** (software requirements specification) is the agreed document. A good one is correct, complete, clear (only one meaning), consistent, testable and traceable.

**Tools for drawing needs:**

- **Use case diagram:** who (actor) does what. A stick figure "Customer" linked to "Withdraw cash".
- **Data-flow diagram (DFD):** how data moves. Circle = process, arrow = data, open box = store, rectangle = outsider. **Level 0** (context diagram) shows the whole system as one circle.
- **Data dictionary:** the meaning of every data item.
- **State diagram:** how something changes, such as an order from "placed" to "delivered".

**Worked example.** "The system should be fast" cannot be tested. Rewrite: "Search results appear within 2 seconds for 95% of searches." Now it can.

**Exam tip.** A DFD shows the flow of data. It does not show order, loops or decisions; a flowchart does.

**Quick check.** "Passwords must be stored encrypted." Functional or non-functional?

<details>
<summary>Show the answer</summary>

Usually non-functional (security).

</details>

## Software design

*Planning before coding: architecture, coupling, cohesion, object-oriented design, interface design*

**Design** turns "what" into "how", as an architect's plan does before building.

- **Architectural design:** the main parts and how they connect. Styles: **layered**, **client-server**, **pipe and filter** (each part passes its output on), **repository** (shared data), **MVC** (model = data, view = screen, controller = handles input).
- **Data design, interface design, component design** fill in the details.

**Good modules** have **high cohesion** and **low coupling**.

**Cohesion** is how well things inside a module belong together. From best to worst: **functional, sequential, communicational, procedural, temporal, logical, coincidental**.

**Coupling** is how much modules depend on each other. From best to worst: **data, stamp, control, external, common, content**.

**Worked example.** A kitchen drawer with only spoons has high cohesion. A drawer with spoons, medicine and keys has coincidental cohesion. If changing one module forces you to change five others, the coupling is high.

**Function-oriented design** breaks work into functions using DFDs and structure charts. **Object-oriented design** uses objects and **UML** diagrams (class, sequence, activity, state).

**Fan-out:** how many modules this one calls. **Fan-in:** how many call this one. High fan-in shows good reuse.

**User interface rules (Theo Mandel):** put the user in control, reduce what they must remember, keep the interface consistent.

**Exam tip.** Memory line: "high cohesion, low coupling". Content coupling is the worst: one module changes the inside of another.

**Quick check.** Two modules share a global variable. What coupling is this?

<details>
<summary>Show the answer</summary>

Common coupling.

</details>

## Software quality

*Is it good? McCall’s factors, ISO 9126, reviews, CMM levels, reliability*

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

## Estimation and scheduling

*How big, how long, how much: LOC, function points, COCOMO, risk, project timeline*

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

## Testing

*Finding mistakes: unit, integration, system, acceptance, black box, white box, path testing*

**Testing** runs the software to find mistakes. It can show that bugs are present but never prove that there are none.

**Verification:** are we building the product right? **Validation:** are we building the right product?

**Levels:**

- **Unit:** one small part. **Integration:** parts together. **System:** the whole thing. **Acceptance:** the user agrees.
- **Alpha** testing is at the maker's place; **beta** is with real users outside.
- **Regression:** test again after a change, to be sure old features still work.

**Integration ways:** **top-down** needs **stubs** (pretend lower modules). **Bottom-up** needs **drivers** (pretend callers).

**Black box** looks only at inputs and outputs. **Equivalence partitioning** tests one value from each group. **Boundary value analysis** tests the edges, where mistakes hide.

**Worked example.** Age allowed is 18 to 60. Groups: below 18, 18–60, above 60. Boundary tests: 17, 18, 19, 59, 60, 61.

**White box** looks inside the code. **Statement coverage** runs every line, **branch coverage** every decision both ways, **path coverage** every path.

**Cyclomatic complexity** counts independent paths: V(G) = E − N + 2, or decisions + 1.

**Worked example.** Code with one if and one while has 2 decisions, so V(G) = 3. You need at least 3 basic path tests.

**Debugging** finds and fixes the cause: brute force, backtracking, cause elimination.

**System tests:** recovery, security, stress (beyond limits), performance.

**Exam tip.** 100% branch coverage always gives 100% statement coverage, but not the reverse.

**Quick check.** Testing 17, 18 and 19 for the rule "at least 18" is which technique?

<details>
<summary>Show the answer</summary>

Boundary value analysis.

</details>

## Configuration management

*Tracking every change: versions, change control, audits, maintenance*

Software changes all the time. **Software configuration management (SCM)** keeps the changes under control, so that nobody loses work and any old version can be brought back.

- **Configuration item:** anything we track: code, documents, tests.
- **Baseline:** an approved version. After that, changes need permission.
- **Version control:** stores every version. **Git** is the common tool. A **branch** is a separate line of work, and **merge** joins it back.
- **Change control:** request → study the effect → a **change control board (CCB)** decides → make the change → check → release.
- **Audit:** checks that the approved change was really made. **Status report:** what happened, who did it, when.

**Check-out** takes a copy to work on. **Check-in** puts it back. Locking or merging stops two people overwriting each other.

**Maintenance** is work after delivery, and often costs more than building:

- **Corrective:** fix bugs.
- **Adaptive:** fit a new system or law.
- **Perfective:** add or improve features. Usually the largest share.
- **Preventive:** tidy up to avoid future trouble.

**Re-engineering** rebuilds old software. **Reverse engineering** recovers the design from the code. **Refactoring** improves the inside without changing what it does.

**Worked example.** Tax rules change, so the billing program is updated. That is adaptive maintenance. Fixing a wrong total is corrective.

**Exam tip.** A **version** differs in function; a **release** is a version given to customers.

**Quick check.** Moving an app from Windows 10 to Windows 11 is which maintenance?

<details>
<summary>Show the answer</summary>

Adaptive.

</details>

[Previous unit](unit-05.md) · [Next unit](unit-07.md)
