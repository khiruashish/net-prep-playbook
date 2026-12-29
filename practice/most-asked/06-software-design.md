# Practice: Software design

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-06/03-software-design.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Best cohesion.* Which kind of cohesion is the best?

- (A) Temporal
- (B) Logical
- (C) Functional
- (D) Coincidental

<details><summary>Show answer</summary>

**(C)** Functional

All parts of the module work together on exactly one task.

</details>

**Q2.** *Worst coupling.* Module A changes a variable **inside** module B directly. Which coupling is this?

- (A) Stamp
- (B) Common
- (C) Control
- (D) Content

<details><summary>Show answer</summary>

**(D)** Content

Content coupling is the strongest and the worst.

</details>

**Q3.** *Cohesion.* Order these from weakest to strongest.

- **A.** Temporal
- **B.** Communicational
- **C.** Coincidental
- **D.** Functional

Options:

- (A) C, A, B, D
- (B) D, C, B, A
- (C) C, A, D, B
- (D) B, A, D, C

<details><summary>Show answer</summary>

**(A)** C, A, B, D

The full order is coincidental, logical, temporal, procedural, communicational, sequential, functional.

</details>

**Q4.** *Coupling.* Match each kind with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | Data | **I** | A whole student record is passed, but only the name is used |
| **B** | Stamp | **II** | Two modules use the same global variable |
| **C** | Control | **III** | print(flag) does different jobs for different flags |
| **D** | Common | **IV** | area(length, width) gets two numbers |

Options:

- (A) A-IV, B-I, C-II, D-III
- (B) A-IV, B-I, C-III, D-II
- (C) A-IV, B-II, C-I, D-III
- (D) A-III, B-I, C-IV, D-II

<details><summary>Show answer</summary>

**(B)** A-IV, B-I, C-III, D-II

Pass only the data that is needed: that is data coupling.

</details>

**Q5.** *UML.* Match each diagram with its question.

| | List I | | List II |
|---|---|---|---|
| **A** | Class | **I** | How does one object change over time? |
| **B** | Sequence | **II** | Who uses the system for what? |
| **C** | State | **III** | Which classes exist, and how are they linked? |
| **D** | Use case | **IV** | Which messages are sent, in which order? |

Options:

- (A) A-III, B-IV, C-I, D-II
- (B) A-II, B-III, C-I, D-IV
- (C) A-III, B-II, C-IV, D-I
- (D) A-I, B-III, C-IV, D-II

<details><summary>Show answer</summary>

**(A)** A-III, B-IV, C-I, D-II

Class diagrams are static. The others show behaviour.

</details>

**Q6.** *Design patterns.* Match each pattern with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Singleton | **I** | Make two unlike interfaces fit |
| **B** | Observer | **II** | Tell all listeners about a change |
| **C** | Factory | **III** | Create objects without naming the exact class |
| **D** | Adapter | **IV** | Only one object of the class |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-IV, B-III, C-II, D-I
- (C) A-IV, B-II, C-III, D-I
- (D) A-I, B-II, C-III, D-IV

<details><summary>Show answer</summary>

**(C)** A-IV, B-II, C-III, D-I

Singleton and Factory create objects. Adapter is structural. Observer is about behaviour.

</details>

**Q7.** *Good design.* Which are signs of a good design?

- **A.** High cohesion
- **B.** High coupling
- **C.** Information hiding
- **D.** Clear interfaces

Options:

- (A) A and D only
- (B) A, C and D only
- (C) A, B and C only
- (D) C and D only

<details><summary>Show answer</summary>

**(B)** A, C and D only

Aim for high cohesion and **low** coupling.

</details>

**Q8.** *MVC.* Read the assertion and the reason, then choose.

- **Assertion A:** In MVC the look of a page can be changed without touching the business rules.
- **Reason R:** The controller receives the actions of the user.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The reason for A is that the view and the model are separate parts.

</details>

---

[Next set: Counting and induction](01-counting-and-induction.md)
