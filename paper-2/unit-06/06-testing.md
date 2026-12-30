# Testing

[Unit 6: Software Engineering](../06-software-engineering.md)

*Finding mistakes: unit, integration, system, acceptance, black box, white box, path testing*

**Exam weight:** 32 questions in 16 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

You check a new bridge with light cars, then lorries, then more lorries than allowed. Testing tries to find faults before users do.

### Words you need first

| Word | Meaning |
|---|---|
| **Error** | a human mistake |
| **Fault or bug** | the wrong place in the code |
| **Failure** | wrong behaviour seen by the user |
| **Test case** | input with expected output |
| **Coverage** | how much was tested |

### The whole picture

```mermaid
flowchart LR
N0["Unit"]
N1["Integration"]
N2["Validation"]
N3["System"]
N4["Acceptance"]
N0 --> N1
N1 --> N2
N2 --> N3
N3 --> N4
```

### Verification and validation

Verification: are we building it right? Validation: are we building the right thing?

**Picture it:** The shirt has the measured size (verification). The customer likes it (validation).

**Where it is used**

- **Verification:** reviews, inspections
- **Validation:** tests with users

### Error, fault, bug and failure: the basics

A person makes an error, it leaves a fault in the code, and the fault may cause a failure.

**Where it is used**

- Exact words in test reports

> **Common mistake:** A fault can sleep for years if nobody uses that part.

### Unit testing

Each small part alone, usually by its programmer.

**Advantages**

- Faults are easy to find

**Disadvantages and limits**

- Needs drivers and stubs

### Integration testing

Parts together: top-down (with stubs), bottom-up (with drivers), sandwich, or all at once.

```mermaid
flowchart TD
M[Main module] --> A[Module A]
M --> B[Module B]
A --> S1[Stub]
B --> S2[Stub]
```

**Disadvantages and limits**

- **All at once:** hard to find the guilty part

### White-box testing: the basics

You see the code and test its paths.

**Advantages**

- Finds hidden faults

**Disadvantages and limits**

- Cannot find missing functions

### Black-box testing: the basics

You see only inputs and outputs.

**Main points**

- **Equivalence classes:** one test for a group
- **Boundary values:** test the edges

**Example:** Allowed age 18 to 60: test 17, 18, 60, 61.

**Advantages**

- No code knowledge needed

**Disadvantages and limits**

- Some paths are never tried

### Basis path testing: the basics

Cyclomatic complexity V(G) = E − N + 2 tells how many independent paths to test.

**Example:** One if in a program: V(G) = 2.

**Advantages**

- Every statement runs at least once

**Disadvantages and limits**

- Does not try all combinations

### Control structure testing: the basics

Test conditions, data use and loops (0, 1, many passes).

**Where it is used**

- Programs with many conditions and loops

### Alpha and beta testing

Alpha: users test at the developer's place. Beta: users test at home, before the release.

**Advantages**

- Real users find surprising faults

**Disadvantages and limits**

- **Beta:** reports may be unclear, and conditions are not under control

### Regression testing

Repeat old tests after a change.

**Advantages**

- Shows whether the change broke something

**Disadvantages and limits**

- Large sets take long, so they are automated

### Performance and stress testing

Performance: is it quick under normal load? Stress: what happens beyond the limit?

**Where it is used**

- Examination portals, ticket sites

### Deriving test cases

Steps for basis paths: draw the flow graph, calculate V(G), list the independent paths, choose an input for each. Write each case with number, input, steps and expected result.

**Example:** "Is the number even?" has V(G) = 2, so two cases: 4 → yes, 7 → no.

**Advantages**

- Planned tests can be repeated

**Disadvantages and limits**

- The expected result must be known before the test

## Learn

### The basics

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

**Asked in:** [November 2021](../../previous-papers/2021.md?id=november-2021) Q20; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q54, Q71; [December 2023](../../previous-papers/2023.md?id=december-2023) Q32.

### Error, fault, bug and failure

```mermaid
flowchart TD
  N0["Error: a person's mistake"] --> N1
  N1["Fault or bug: wrong code"] --> N2
  N2["Failure: wrong result seen by the user"]
```

A tired programmer types &lt; instead of &lt;= (**error**, a human mistake). The code now holds a wrong line (**fault**, also called **bug** or **defect**). A user aged exactly 60 is refused (**failure**, seen from outside). A fault may stay hidden for years until the right input arrives.

### Levels of testing

```mermaid
flowchart LR
  U[Unit: one function] --> I[Integration: parts together] --> S[System: everything] --> A[Acceptance: the customer]
```

**Integration:**

- **Big bang:** join all at once. Hard to find the fault.
- **Top-down:** main module first, **stubs** below.
- **Bottom-up:** low modules first, **drivers** above.
- **Sandwich:** both.

**Smoke testing:** a quick daily check that the main functions work.

**Asked in:** [November 2021](../../previous-papers/2021.md?id=november-2021) Q11; [September 2022](../../previous-papers/2022.md?id=september-2022) Q28; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q55; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q81; [June 2025](../../previous-papers/2025.md?id=june-2025) Q85; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q138.

### Basis path testing, worked

```text
1  read n
2  while n > 0
3     if n is even
4        print "even"
5     else print "odd"
6     n = n - 1
7  print "done"
```

Decisions: while and if = 2. V(G) = 2 + 1 = **3**. Three independent paths: the loop is skipped; the loop with even; the loop with odd.

**Three ways to get V(G):** E − N + 2; decisions + 1; number of regions of the flow graph. Up to 10 is usually called acceptable.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q91, Q92, Q93, Q94, Q95; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q24.

### Control structure testing

- **Condition testing:** every simple condition both true and false.
- **Data flow testing:** follow a variable from where it is set (**def**) to where it is used (**use**).
- **Loop testing:** 0 times, once, twice, a typical number, n − 1, n, n + 1.

**Strength:** path coverage includes branch coverage, which includes statement coverage.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q56; [June 2019](../../previous-papers/2019.md?id=june-2019) Q53.

### Black-box methods, worked

A form accepts marks from 0 to 100.

| Method | Test values |
|---|---|
| Equivalence classes | −5 (wrong), 50 (right), 120 (wrong) |
| Boundary values | −1, 0, 1, 99, 100, 101 |
| Decision table | Marks and attendance: each mix of yes and no |
| Cause-effect graph | Links between inputs and outputs |
| State transition | ATM: card in → PIN → menu |

**Worked example.** Boundary value analysis for n inputs gives 4n + 1 tests. For 2 inputs: 9. **Robust** testing also goes just outside: 6n + 1 = 13.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q51; [June 2025](../../previous-papers/2025.md?id=june-2025) Q43.

### System tests and after a change

| Test | Question |
|---|---|
| Performance | Is it quick enough? |
| Load | Does it handle the expected crowd? |
| Stress | What happens beyond the limit? |
| Security | Can it be broken into? |
| Recovery | Does it come back after a crash? |
| Usability | Can people use it? |
| Regression | Did my change break old things? |

**Alpha:** users test at the developer's place. **Beta:** users test in their own place.

**Mutation testing:** put small faults in on purpose. If the tests do not notice, the tests are weak.

### Volume test and testability

| Test | Asks |
|---|---|
| Volume | Can it hold very much data? |
| Stress | What happens above its limits? |
| Performance | Is it quick enough? |
| Recovery | Does it come back after a crash? |
| Mutation | Do my tests notice small planted mistakes? |

**Easy to test means:** operable, observable, controllable, simple, stable, understandable. "Repairable" is not on this list.

**Boundary value cases for n inputs:** 4n + 1. Example: 3 inputs: 13. Robust testing: 6n + 1 = 19.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q27; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q71; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q24; [December 2024](../../previous-papers/2024.md?id=december-2024) Q28.

### More words about tests

- **Component test:** one part through its interface. **Scenario test:** a realistic story from start to end.
- **Release test:** a separate team tests the version meant for customers.
- **Coverage, weakest to strongest:** statement, branch, condition, path.
- **Validation:** the right product (ask the user). **Verification:** built right (check against the design).

**Order:** unit → integration → system → acceptance. A higher **cyclomatic complexity** means more independent paths, so more tests.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q60; [June 2023](../../previous-papers/2023.md?id=june-2023) Q7, Q15; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q137.

### Debugging

```mermaid
flowchart TD
  N0["See the symptom"] --> N1
  N1["Find the cause"] --> N2
  N2["Fix it"] --> N3
  N3["Test again"] --> N4
  N4["Look for the same mistake elsewhere"]
```

Testing shows that something is wrong. Debugging finds why. **Brute force:** print everything. **Backtracking:** go backwards from the failure. **Cause elimination:** guess causes and rule them out one by one; **binary search** through versions finds the change that broke it.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Cyclomatic complexity and test values

V(G) = E − N + 2 = decisions + 1.

**1.** A flow graph has 8 edges and 6 nodes. Find its cyclomatic complexity.

<details><summary>Show the working</summary>

- V(G) = E − N + 2 = 8 − 6 + 2
- **4**, so at most 4 independent paths must be tested

</details>

**2.** A field accepts whole numbers from 5 to 25. Give the equivalence classes and one test for each.

<details><summary>Show the working</summary>

- Below 5 (not valid): 0
- 5 to 25 (valid): 15
- Above 25 (not valid): 35
- **3 classes, 3 tests**

</details>

**3.** A flow graph has 11 edges and 5 nodes. Find its cyclomatic complexity.

<details><summary>Show the working</summary>

- V(G) = E − N + 2 = 11 − 5 + 2
- **8**, so at most 8 independent paths must be tested

</details>

**4.** A function has 5 if statements and 1 while loop, and 1 of the conditions joins two tests with &&. Find its cyclomatic complexity.

<details><summary>Show the working</summary>

- Decisions = 5 + 1 + 1 extra for && = 7
- V(G) = decisions + 1 = **8**

</details>

**5.** A flow graph has 7 edges and 5 nodes. Find its cyclomatic complexity.

<details><summary>Show the working</summary>

- V(G) = E − N + 2 = 7 − 5 + 2
- **4**, so at most 4 independent paths must be tested

</details>

**6.** A flow graph has 11 edges and 8 nodes. Find its cyclomatic complexity.

<details><summary>Show the working</summary>

- V(G) = E − N + 2 = 11 − 8 + 2
- **5**, so at most 5 independent paths must be tested

</details>

**7.** A function has 1 if statement and 4 while loops. Find its cyclomatic complexity.

<details><summary>Show the working</summary>

- Decisions = 1 + 4 = 5
- V(G) = decisions + 1 = **6**

</details>

**8.** A function has 1 if statement and 4 while loops, and 1 of the conditions joins two tests with &&. Find its cyclomatic complexity.

<details><summary>Show the working</summary>

- Decisions = 1 + 4 + 1 extra for && = 6
- V(G) = decisions + 1 = **7**

</details>

**9.** A field accepts whole numbers from 18 to 58. Give the equivalence classes and one test for each.

<details><summary>Show the working</summary>

- Below 18 (not valid): 13
- 18 to 58 (valid): 38
- Above 58 (not valid): 68
- **3 classes, 3 tests**

</details>

**10.** A field accepts whole numbers from 10 to 60. Give the equivalence classes and one test for each.

<details><summary>Show the working</summary>

- Below 10 (not valid): 5
- 10 to 60 (valid): 35
- Above 60 (not valid): 70
- **3 classes, 3 tests**

</details>

**11.** A function has 5 if statements and 3 while loops. Find its cyclomatic complexity.

<details><summary>Show the working</summary>

- Decisions = 5 + 3 = 8
- V(G) = decisions + 1 = **9**

</details>

**12.** A field accepts whole numbers from 100 to 150. Give the boundary value tests.

<details><summary>Show the working</summary>

- Test each edge and the values just beside it.
- **99, 100, 101, 149, 150, 151**
- 99 and 151 must be refused.

</details>

**13.** A function has 3 if statements and 2 while loops. Find its cyclomatic complexity.

<details><summary>Show the working</summary>

- Decisions = 3 + 2 = 5
- V(G) = decisions + 1 = **6**

</details>

**14.** A field accepts whole numbers from 100 to 190. Give the boundary value tests.

<details><summary>Show the working</summary>

- Test each edge and the values just beside it.
- **99, 100, 101, 189, 190, 191**
- 99 and 191 must be refused.

</details>

**15.** A field accepts whole numbers from 20 to 29. Give the boundary value tests.

<details><summary>Show the working</summary>

- Test each edge and the values just beside it.
- **19, 20, 21, 28, 29, 30**
- 19 and 30 must be refused.

</details>

**16.** A function has 2 if statements and 3 while loops. Find its cyclomatic complexity.

<details><summary>Show the working</summary>

- Decisions = 2 + 3 = 5
- V(G) = decisions + 1 = **6**

</details>

**17.** A field accepts whole numbers from 10 to 30. Give the equivalence classes and one test for each.

<details><summary>Show the working</summary>

- Below 10 (not valid): 5
- 10 to 30 (valid): 20
- Above 30 (not valid): 40
- **3 classes, 3 tests**

</details>

**18.** A function has 2 if statements and 1 while loop. Find its cyclomatic complexity.

<details><summary>Show the working</summary>

- Decisions = 2 + 1 = 3
- V(G) = decisions + 1 = **4**

</details>

**19.** A function has 5 if statements and 1 while loop. Find its cyclomatic complexity.

<details><summary>Show the working</summary>

- Decisions = 5 + 1 = 6
- V(G) = decisions + 1 = **7**

</details>

**20.** A field accepts whole numbers from 1 to 51. Give the equivalence classes and one test for each.

<details><summary>Show the working</summary>

- Below 1 (not valid): −4
- 1 to 51 (valid): 26
- Above 51 (not valid): 61
- **3 classes, 3 tests**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### First words

**Start here.** Testing can show that bugs are present, never that they are absent (Dijkstra).

```mermaid
flowchart LR
  E["Error: a person's mistake"] --> F["Fault (bug, defect): wrong code"] --> X["Failure: wrong behaviour seen"]
```

A fault may sit for years without a failure, if that line never runs with the bad input.

| Verification | Validation |
|---|---|
| Are we building the product **right**? | Are we building the **right** product? |
| Against the specification | Against the user's need |
| Reviews, inspections, static checks | Running it, acceptance tests |

### Levels

| Level | Tests | By |
|---|---|---|
| Unit | One module | Developer |
| Integration | Modules together | Developers, testers |
| System | The whole | Testers |
| Acceptance | The need | Users |

**Integration ways**

| | Starts at | Needs |
|---|---|---|
| Top-down | Main module | **Stubs** (false lower modules) |
| Bottom-up | Lowest modules | **Drivers** (false callers) |
| Sandwich | Both ends | Both |
| Big bang | All at once | Nothing, but faults are hard to find |

In JUnit, the test class is the driver and a mock is a stub. **Smoke test:** a quick daily check of the build. **Sanity test:** a quick check of one change.

| | Alpha | Beta |
|---|---|---|
| Where | Developer's site | User's own site |
| Who | Users, with developers watching | Many real users, alone |

**Regression:** run old tests again after a change. **Performance:** speed under normal load. **Load:** expected peak. **Stress:** *beyond* the limit, to see how it breaks. **Volume:** much data. **Recovery:** after a crash.

### Black-box testing

You see only the specification.

**Equivalence classes.** Split inputs into groups that should act alike, and test one from each. For "age 18 to 60": below 18, 18 to 60, above 60. So **3** classes: one valid, two invalid.

**Boundary values.** Faults like the edges: test 17, **18**, 19, 59, **60**, 61. For n variables, with one at a time at its limits: 4n + 1 tests; robust testing 6n + 1; worst case 5ⁿ.

**Others:** cause-effect graph and decision table (combinations), state transition, pairwise, error guessing.

### White-box testing

You see the code.

| Coverage | Every … is run |
|---|---|
| Statement | statement |
| Branch (decision) | result of each decision, true and false |
| Condition | true and false of each simple condition |
| Path | path; usually impossible with loops |

Path ⊃ branch ⊃ statement. **100% statement coverage can miss a bug:** in `if (x > 0) y = 1; use(y);` the test x = 5 covers all statements but never the false branch.

#### Basis path testing

```mermaid
flowchart TD
  A[1 read] --> B{2 n > 0?}
  B -->|Yes| C{3 even?}
  C -->|Yes| D[4 add]
  C -->|No| E[5 skip]
  D --> F[6 next]
  E --> F
  F --> B
  B -->|No| G[7 print]
```

**Cyclomatic complexity** (McCabe), three ways to the same number:

1. E − N + 2 = 8 − 7 + 2 = **3**.
2. Decisions + 1 = 2 + 1 = **3**.
3. Regions of the drawing = **3**.

It is the number of independent paths, and the number of tests that is enough for branch coverage. More than 10 suggests that the module should be split. `a && b` counts as **two** decisions.

**Control structure tests:** condition testing, *data flow* testing (from where a variable is set to where it is used), *loop* testing (0, 1, 2, m, n − 1, n, n + 1 rounds).

**Mutation testing:** put small faults in on purpose. Good tests must "kill" these mutants. **Fault seeding:** 20 faults planted, 16 found along with 40 real ones. The estimate of real faults is 40 × 20/16 = **50**.

**Debugging** starts after a test fails: brute force, backtracking, cause elimination.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. A flow graph has 11 edges and 9 nodes. Find the cyclomatic complexity.
2. Boundary value analysis of 3 variables, one at a time. How many tests are needed?
3. Which false module is needed in bottom-up integration?

<details>
<summary>Show answers</summary>

1. **4**.
2. **13**. 4 × 3 + 1.
3. A **driver**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Cyclomatic complexity.* A flow graph has 11 edges and 8 nodes, in one piece. What is its cyclomatic complexity?

- (A) 19
- (B) 4
- (C) 3
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

E − N + 2 = 11 − 8 + 2 = 5.

</details>

**Q2.** *Boundary values.* A field accepts whole numbers from 18 to 60. Which set tests just inside, on and just outside the limits?

- (A) 17, 18, 19, 59, 60, 61
- (B) 18, 19, 59, 60
- (C) 17, 61
- (D) 18, 39, 60

<details><summary>Show answer</summary>

**(A)** 17, 18, 19, 59, 60, 61

Mistakes often sit at the edges, so test on both sides of each edge.

</details>

**Q3.** *Tests for coverage.* How many tests are needed at least for 100% **branch** coverage of: if (a > 0) x = 1; if (b > 0) y = 1; ?

- (A) 4
- (B) 3
- (C) 2
- (D) 1

<details><summary>Show answer</summary>

**(C)** 2

One test with both conditions true and one with both false covers all four branches. Path coverage needs 4.

</details>

**Q4.** *Levels.* Match each test with its aim.

| | List I | | List II |
|---|---|---|---|
| **A** | Unit | **I** | The whole product against its needs |
| **B** | Integration | **II** | The customer decides |
| **C** | System | **III** | The links between modules |
| **D** | Acceptance | **IV** | One module alone |

Options:

- (A) A-IV, B-II, C-III, D-I
- (B) A-IV, B-III, C-II, D-I
- (C) A-IV, B-I, C-III, D-II
- (D) A-IV, B-III, C-I, D-II

<details><summary>Show answer</summary>

**(D)** A-IV, B-III, C-I, D-II

This is also the usual order of testing.

</details>

**Q5.** *Which box?.* Match each method with its kind.

| | List I | | List II |
|---|---|---|---|
| **A** | Equivalence partitioning | **I** | Plants small mistakes to check the tests |
| **B** | Boundary value analysis | **II** | Black box, groups of similar inputs |
| **C** | Basis path testing | **III** | White box, independent paths |
| **D** | Mutation testing | **IV** | Black box, edges of the groups |

Options:

- (A) A-II, B-IV, C-III, D-I
- (B) A-IV, B-I, C-III, D-II
- (C) A-I, B-IV, C-III, D-II
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(A)** A-II, B-IV, C-III, D-I

White box needs the code. Black box needs only the description.

</details>

**Q6.** *Regression and others.* Which statements are true?

- **A.** Regression testing repeats old tests after a change
- **B.** Beta testing is done at the developer's place
- **C.** A stub stands in for a module that is called
- **D.** A driver calls the module under test

Options:

- (A) C and D only
- (B) A, C and D only
- (C) A, B and D only
- (D) A, B and C only

<details><summary>Show answer</summary>

**(B)** A, C and D only

Alpha testing is at the developer's place; beta testing is at the user's place.

</details>

**Q7.** *Testing order.* Put these in the usual order.

- **A.** Acceptance testing
- **B.** System testing
- **C.** Integration testing
- **D.** Unit testing

Options:

- (A) D, A, C, B
- (B) A, C, B, D
- (C) D, C, B, A
- (D) D, A, B, C

<details><summary>Show answer</summary>

**(C)** D, C, B, A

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

**Q9.** *Loop testing.* A simple loop allows at most 20 passes. Which set best follows the usual simple-loop tests?

- (A) 1 and 20 passes
- (B) 0, 1, 2, 10, 19, 20 and 21 passes
- (C) 5, 10 and 15 passes
- (D) Only 10 passes

<details><summary>Show answer</summary>

**(B)** The tests are 0, 1, 2, a typical value, n − 1, n and n + 1.

</details>

## Past papers

27 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 137, 138 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 43, 85 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 28 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 81 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 32 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 7, 15 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 24 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 24, 54, 55, 71 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 27, 28 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 11, 20 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 51 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 91, 92, 93, 94, 95 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 53, 60 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 56 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q43: Regression testing and equivalence partitioning.
- Q44: Top-down testing.
- Q47: Validation, verification, testing, debugging.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q44: Normal order of testing.
- Q45: Which testing follows a maintenance change?
