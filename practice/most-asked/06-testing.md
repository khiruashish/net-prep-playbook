# Practice: Testing

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-06/06-testing.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Cyclomatic complexity.* A flow graph has 11 edges and 8 nodes, in one piece. What is its cyclomatic complexity?

- (A) 3
- (B) 19
- (C) 4
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

E − N + 2 = 11 − 8 + 2 = 5.

</details>

**Q2.** *Boundary values.* A field accepts whole numbers from 18 to 60. Which set tests just inside, on and just outside the limits?

- (A) 18, 19, 59, 60
- (B) 17, 18, 19, 59, 60, 61
- (C) 17, 61
- (D) 18, 39, 60

<details><summary>Show answer</summary>

**(B)** 17, 18, 19, 59, 60, 61

Mistakes often sit at the edges, so test on both sides of each edge.

</details>

**Q3.** *Tests for coverage.* How many tests are needed at least for 100% **branch** coverage of: if (a > 0) x = 1; if (b > 0) y = 1; ?

- (A) 1
- (B) 3
- (C) 4
- (D) 2

<details><summary>Show answer</summary>

**(D)** 2

One test with both conditions true and one with both false covers all four branches. Path coverage needs 4.

</details>

**Q4.** *Levels.* Match each test with its aim.

| | List I | | List II |
|---|---|---|---|
| **A** | Unit | **I** | The links between modules |
| **B** | Integration | **II** | The whole product against its needs |
| **C** | System | **III** | The customer decides |
| **D** | Acceptance | **IV** | One module alone |

Options:

- (A) A-IV, B-I, C-II, D-III
- (B) A-II, B-I, C-IV, D-III
- (C) A-I, B-IV, C-II, D-III
- (D) A-III, B-IV, C-II, D-I

<details><summary>Show answer</summary>

**(A)** A-IV, B-I, C-II, D-III

This is also the usual order of testing.

</details>

**Q5.** *Which box?.* Match each method with its kind.

| | List I | | List II |
|---|---|---|---|
| **A** | Equivalence partitioning | **I** | White box, independent paths |
| **B** | Boundary value analysis | **II** | Black box, groups of similar inputs |
| **C** | Basis path testing | **III** | Plants small mistakes to check the tests |
| **D** | Mutation testing | **IV** | Black box, edges of the groups |

Options:

- (A) A-III, B-IV, C-I, D-II
- (B) A-I, B-II, C-IV, D-III
- (C) A-II, B-IV, C-I, D-III
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(C)** A-II, B-IV, C-I, D-III

White box needs the code. Black box needs only the description.

</details>

**Q6.** *Regression and others.* Which statements are true?

- **A.** Regression testing repeats old tests after a change
- **B.** Beta testing is done at the developer's place
- **C.** A stub stands in for a module that is called
- **D.** A driver calls the module under test

Options:

- (A) C only
- (B) A only
- (C) B, C and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(D)** A, C and D only

Alpha testing is at the developer's place; beta testing is at the user's place.

</details>

**Q7.** *Testing order.* Put these in the usual order.

- **A.** Integration testing
- **B.** Unit testing
- **C.** System testing
- **D.** Acceptance testing

Options:

- (A) B, C, A, D
- (B) B, A, C, D
- (C) B, A, D, C
- (D) D, A, C, B

<details><summary>Show answer</summary>

**(B)** B, A, C, D

Small parts first, the customer last.

</details>

**Q8.** *Exhaustive testing.* Read the assertion and the reason, then choose.

- **Assertion A:** Enough testing proves that a normal program has no mistakes.
- **Reason R:** Trying every possible input would take far too long.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

Testing can show that mistakes exist, not that there are none.

</details>

---

[Next set: Counting and induction](01-counting-and-induction.md)
