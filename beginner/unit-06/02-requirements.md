# Requirements

[Back to Unit 6 lessons](../unit-06.md) · [Detailed notes for this unit](../../paper-2/06-software-engineering.md)

*Writing down what the user needs: functional, non-functional, use cases, data-flow diagrams, SRS*

**In this lesson:** the basics; Functional and non-functional, with an example; Collecting requirements; Writing a use case; Analysis models; The SRS document and its review; Ethnography; Jackson's three kinds of statements; good SRS words; The five checks on requirements.

**Exam weight:** 14 questions in 9 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## Functional and non-functional, with an example

For an online exam system:

| Functional | Non-functional |
|---|---|
| A student can start a test | 10,000 students at the same time |
| Answers are saved | Saved within 1 second |
| The result is shown | Only the student can see it |

**Domain requirements** come from the field itself, such as "marks must follow university rules".

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q21.

## Collecting requirements

| Method | Good for |
|---|---|
| Interview | Details from one person |
| Questionnaire | Many people |
| Observation | What people really do, not what they say |
| Brainstorming | New ideas |
| JAD / FAST meeting | Users and developers agree together |
| Prototype | Unclear needs |

**Quality function deployment (QFD)** sorts needs into **normal** (asked for), **expected** (so obvious that nobody says it) and **exciting** (a pleasant surprise).

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q29; [June 2025](../../previous-papers/sessions/june-2025.md) Q66.

## Writing a use case

**Use case:** Withdraw cash. **Actor:** Customer. **Before:** the card is valid.

1. The customer enters the PIN.
2. The system checks it.
3. The customer enters an amount.
4. The system checks the balance and gives the cash.

**Other paths:** 2a. Wrong PIN: ask again, three times at most. 4a. Too little money: show a message.

**«include»** means always used (check PIN). **«extend»** means used sometimes (print a receipt).

## Analysis models

- **Scenario-based:** use cases, activity diagrams.
- **Class-based:** classes, **CRC cards** (class, responsibility, collaborator). Quick trick: nouns become classes, verbs become methods.
- **Flow-oriented:** data-flow diagrams.
- **Behavioural:** state and sequence diagrams.

**DFD rules:** data cannot go straight from one store to another, or from an outsider to a store; a process must lie between. When a circle is opened at the next level, its inputs and outputs must stay the same (**balancing**).

```mermaid
flowchart LR
  S[Student] -->|application| P((Admission system)) -->|admission letter| S
  P -->|fee details| A[Accounts office]
```

## The SRS document and its review

Usual parts (IEEE 830 style): introduction, overall description, specific requirements (functional, performance, interfaces, limits), appendix.

**Review questions:** Is anything missing? Can it be read in two ways? Do two needs clash? Can it be tested? Where did it come from?

A **traceability matrix** links each need to its design, code and test, so nothing is forgotten.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q52; [December 2024](../../previous-papers/sessions/december-2024.md) Q48; [June 2026](../../previous-papers/sessions/june-2026.md) Q101.

## Ethnography

In **ethnography** an analyst joins the workplace and watches people for some time. It shows what they **really** do, including habits nobody mentions. It is weak for finding completely new features. The **SRS** then records both functional and non-functional needs.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q37; [June 2026](../../previous-papers/sessions/june-2026.md) Q101.

## Jackson's three kinds of statements; good SRS words

Michael Jackson says a description of needs contains **designations** (what our words point to in the real world), **definitions** (new words made from them) and **refutable assertions** (claims that could turn out false).

| SRS quality | Meaning |
|---|---|
| Correct | Says what the customer really needs |
| Unambiguous | Only one meaning |
| Consistent | No two parts disagree |
| Verifiable | Can be checked at a sensible cost |
| Traceable | Each need has a source and a number |

**Traceability tables:** features, source, dependency, subsystem, interface.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q52; [November 2021](../../previous-papers/sessions/november-2021.md) Q14; [September 2022](../../previous-papers/sessions/september-2022.md) Q26, Q94; [December 2024](../../previous-papers/sessions/december-2024.md) Q6, Q57.

## The five checks on requirements

| Check | Question |
|---|---|
| **Validity** | Is this what the users really need? |
| **Consistency** | Do any two requirements disagree? |
| **Completeness** | Is every wanted function and limit there? |
| **Realism** | Can we build it with our money, time and tools? |
| **Verifiability** | Can we test it later? |

**Ways to check:** reviews by a mixed team, a prototype, and writing test cases early.

**Integrated product team (IPT):** people from all sides (users, designers, testers, maintainers) work as one team. In a software IPT they collect the needs, specify the software and plan the work together.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q88; [June 2023](../../previous-papers/sessions/june-2023.md) Q1.

---

[Previous: Software process models](../unit-06/01-software-process-models.md) · [Next: Software design](../unit-06/03-software-design.md)
