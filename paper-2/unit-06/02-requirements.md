# Requirements

[Unit 6: Software Engineering](../06-software-engineering.md)

*Writing down what the user needs: functional, non-functional, use cases, data-flow diagrams, SRS*

**Exam weight:** 14 questions in 9 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

You tell a tailor, "Make me something nice." The result will disappoint you. "Blue cotton shirt, size 40, by Friday" works. Requirements are the clear order given to software makers.

### Words you need first

| Word | Meaning |
|---|---|
| **Requirement** | what the software must do or be |
| **Elicitation** | drawing out wishes |
| **Actor** | someone who uses the system |
| **Use case** | one goal of an actor |
| **SRS** | the document with all requirements |

### The whole picture

```mermaid
flowchart TD
N0["Elicit"]
N1["Analyse"]
N2["Specify"]
N3["Review"]
N4["Manage changes"]
N0 --> N1
N1 --> N2
N2 --> N3
N3 --> N4
N4 --> N0
```

### Functional requirements

What the system does.

**Example:** "The student can download the hall ticket."

**Where it is used**

- The basis for use cases and black-box tests

### Non-functional requirements

How well it does it: speed, safety, ease, availability.

**Example:** "The page opens within 2 seconds for 1,000 users."

**Disadvantages and limits**

- Often forgotten, and costly to add later

**Where it is used**

- The basis for performance and security tests

> **Common mistake:** Write numbers. "Fast" cannot be tested.

### Eliciting requirements

Interview, questionnaire, watching people at work, workshop, prototype.

**Disadvantages and limits**

- People do not always know what they want
- Different people want different things

### Developing use cases

Tell a story: who, what goal, normal steps, what can go wrong.

```mermaid
flowchart LR
S((Student)) --> A([Apply for exam])
S --> B([Download hall ticket])
O((Officer)) --> C([Check application])
```

**Advantages**

- Easy for customers to check

**Disadvantages and limits**

- Does not show non-functional needs well

### Requirement analysis and modelling

Turn words into pictures: data flow diagram, ER diagram, class, state and activity diagrams.

**Main points**

- **DFD:** how data moves
- **State diagram:** how one object changes

**Advantages**

- Finds gaps early

### Requirements review

Several people read the document to find unclear, missing or conflicting points.

**Advantages**

- The cheapest time to correct a mistake

### SRS document

The agreement between customer and developer: what is to be built, and not how.

**Main points**

- Correct
- Complete
- Clear
- Consistent
- Testable
- Traceable

**Where it is used**

- Basis for design, testing, cost and contract

## Learn

### The basics

A **requirement** is something the software must do or be. Mistakes here are the costliest, because everything else is built on them.

```mermaid
flowchart TD
  N0["Elicit: ask"] --> N1
  N1["Analyse: sort and settle conflicts"] --> N2
  N2["Specify: write the SRS"] --> N3
  N3["Validate: check with the user"] --> N4
  N4["Manage: control changes"]
```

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

### Functional and non-functional, with an example

```mermaid
flowchart LR
  R["Requirements"] --> N0["Functional: what it does"]
  R --> N1["Non-functional: how well it does it"]
  R --> N2["Domain: rules of the field"]
```

For an online exam system:

| Functional | Non-functional |
|---|---|
| A student can start a test | 10,000 students at the same time |
| Answers are saved | Saved within 1 second |
| The result is shown | Only the student can see it |

**Domain requirements** come from the field itself, such as "marks must follow university rules".

**Asked in:** [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q21.

### Collecting requirements

| Method | Good for |
|---|---|
| Interview | Details from one person |
| Questionnaire | Many people |
| Observation | What people really do, not what they say |
| Brainstorming | New ideas |
| JAD / FAST meeting | Users and developers agree together |
| Prototype | Unclear needs |

**Quality function deployment (QFD)** sorts needs into **normal** (asked for), **expected** (so obvious that nobody says it) and **exciting** (a pleasant surprise).

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q29; [June 2025](../../previous-papers/2025.md?id=june-2025) Q66.

### Ethnography

In **ethnography** an analyst joins the workplace and watches people for some time. It shows what they **really** do, including habits nobody mentions. It is weak for finding completely new features. The **SRS** then records both functional and non-functional needs.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q37; [June 2026](../../previous-papers/2026.md?id=june-2026) Q101.

### Writing a use case

**Use case:** Withdraw cash. **Actor:** Customer. **Before:** the card is valid.

1. The customer enters the PIN.
2. The system checks it.
3. The customer enters an amount.
4. The system checks the balance and gives the cash.

**Other paths:** 2a. Wrong PIN: ask again, three times at most. 4a. Too little money: show a message.

**«include»** means always used (check PIN). **«extend»** means used sometimes (print a receipt).

### Analysis models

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

### The SRS document and its review

Usual parts (IEEE 830 style): introduction, overall description, specific requirements (functional, performance, interfaces, limits), appendix.

**Review questions:** Is anything missing? Can it be read in two ways? Do two needs clash? Can it be tested? Where did it come from?

A **traceability matrix** links each need to its design, code and test, so nothing is forgotten.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q52; [December 2024](../../previous-papers/2024.md?id=december-2024) Q48; [June 2026](../../previous-papers/2026.md?id=june-2026) Q101.

### The five checks on requirements

| Check | Question |
|---|---|
| **Validity** | Is this what the users really need? |
| **Consistency** | Do any two requirements disagree? |
| **Completeness** | Is every wanted function and limit there? |
| **Realism** | Can we build it with our money, time and tools? |
| **Verifiability** | Can we test it later? |

**Ways to check:** reviews by a mixed team, a prototype, and writing test cases early.

**Integrated product team (IPT):** people from all sides (users, designers, testers, maintainers) work as one team. In a software IPT they collect the needs, specify the software and plan the work together.

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q88; [June 2023](../../previous-papers/2023.md?id=june-2023) Q1.

### Jackson's three kinds of statements; good SRS words

Michael Jackson says a description of needs contains **designations** (what our words point to in the real world), **definitions** (new words made from them) and **refutable assertions** (claims that could turn out false).

| SRS quality | Meaning |
|---|---|
| Correct | Says what the customer really needs |
| Unambiguous | Only one meaning |
| Consistent | No two parts disagree |
| Verifiable | Can be checked at a sensible cost |
| Traceable | Each need has a source and a number |

**Traceability tables:** features, source, dependency, subsystem, interface.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q52; [November 2021](../../previous-papers/2021.md?id=november-2021) Q14; [September 2022](../../previous-papers/2022.md?id=september-2022) Q26, Q94; [December 2024](../../previous-papers/2024.md?id=december-2024) Q6, Q57.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Requirements

**Start here.** If the map is wrong, driving faster does not help. A mistake in requirements costs little to correct on paper and very much after delivery.

| Functional | Non-functional |
|---|---|
| **What** it does | **How well** |
| "Transfer money between accounts" | "Answer within 2 seconds for 1,000 users" |

Non-functional kinds: *product* (speed, security), *organisational* (standards), *external* (law). They must be **measurable**: not "fast" but "2 seconds".

**Steps:** inception → elicitation → elaboration → negotiation → specification → validation → management.

**Elicitation:** interviews, questionnaires, observation, workshops (JAD), prototypes, brainstorming. **Quality function deployment** sorts needs into *normal*, *expected* (not said, but missed) and *exciting*.

#### Use cases

A use case tells how an *actor* reaches a goal.

```mermaid
flowchart LR
  C((Customer)) --> W([Withdraw cash])
  C --> B([Check balance])
  W -.->|include| A([Check PIN])
  B -.->|include| A
  R([Print receipt]) -.->|extend| W
```

- **Include:** always happens. The arrow points *to* the shared case.
- **Extend:** sometimes happens. The arrow points *to the base* case.

An actor is a *role* and may be another system.

#### Analysis models

| View | Diagrams |
|---|---|
| Scenario | Use case, activity |
| Class | Class, CRC cards |
| Behaviour | State, sequence |
| Flow | Data flow diagram |

**Data flow diagram:** process (circle), flow (arrow), store (two lines), outside entity (box). Level 0, the *context diagram*, shows the whole system as **one** process. **Balancing:** inputs and outputs must match between levels. It shows no order of time, no loops and no decisions.

**Other tools:** decision table (n yes/no conditions give 2ⁿ rules), decision tree, data dictionary.

#### SRS

The Software Requirements Specification is the agreement between client and developer (IEEE 830; now ISO/IEC/IEEE 29148). It should be *correct, unambiguous, complete, consistent, ranked, verifiable, modifiable, traceable*. It says **what**, not **how**.

**Review:** clients and developers look for gaps, conflicts and vague words such as "user-friendly".

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. "The system must be available 99.9% of the time." Functional or not?
2. A decision table has 4 yes/no conditions. How many rules cover all cases?

<details>
<summary>Show answers</summary>

1. **Non-functional**.
2. **16**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Functional?.* Which is a **functional** requirement?

- (A) The code follows a house style
- (B) The page opens within 2 seconds
- (C) The system is available 99.9% of the time
- (D) The user can cancel an order

<details><summary>Show answer</summary>

**(D)** The user can cancel an order

It says what the system does. The others say how well.

</details>

**Q2.** *Finding needs.* Match each technique with its strength.

| | List I | | List II |
|---|---|---|---|
| **A** | Interview | **I** | Deep answers from a few people |
| **B** | Questionnaire | **II** | Shows what people really do |
| **C** | Observation | **III** | Users see and try an early version |
| **D** | Prototype | **IV** | Answers from very many people |

Options:

- (A) A-I, B-IV, C-II, D-III
- (B) A-I, B-IV, C-III, D-II
- (C) A-III, B-IV, C-I, D-II
- (D) A-III, B-IV, C-II, D-I

<details><summary>Show answer</summary>

**(A)** A-I, B-IV, C-II, D-III

Good projects mix several techniques.

</details>

**Q3.** *Use cases.* Which are true?

- **A.** An actor can be another system
- **B.** «include» means a part that is always done
- **C.** «extend» means a part that is always done
- **D.** A use case describes a goal of the user

Options:

- (A) A, B and C only
- (B) D only
- (C) A, B and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

«extend» is an extra that happens only sometimes.

</details>

**Q4.** *SRS.* "The system shall be fast." What is wrong with this requirement?

- (A) It is functional
- (B) It cannot be tested
- (C) It is too long
- (D) It names a user

<details><summary>Show answer</summary>

**(B)** It cannot be tested

"95% of answers within one second" could be tested.

</details>

**Q5.** *Use cases.* The use case "Apply coupon" is used only sometimes during "Pay bill". The relation is

- (A) Pay bill includes Apply coupon
- (B) Apply coupon generalises Pay bill
- (C) Apply coupon extends Pay bill
- (D) Pay bill extends Apply coupon

<details><summary>Show answer</summary>

**(C)** `extend` is for optional behaviour, and the arrow goes from the optional case to the base case. `include` is for a part that is always used.

</details>

## Past papers

14 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 101 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 66 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 6, 48, 57 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 1, 37 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 21 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 88 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 26, 29, 94 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 14 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 52 |
