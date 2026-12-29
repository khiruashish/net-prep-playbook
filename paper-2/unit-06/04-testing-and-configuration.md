# Testing and configuration management

[Back to Unit 6](../06-software-engineering.md)

**Syllabus covered:** verification and validation; error, fault, bug and failure; unit and integration testing; white-box and black-box testing; basis path; control structure; test cases; alpha and beta; regression, performance and stress testing; change and version control; reuse; re-engineering; reverse engineering.

## First words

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

## Levels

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

## Black-box testing

You see only the specification.

**Equivalence classes.** Split inputs into groups that should act alike, and test one from each. For "age 18 to 60": below 18, 18 to 60, above 60. So **3** classes: one valid, two invalid.

**Boundary values.** Faults like the edges: test 17, **18**, 19, 59, **60**, 61. For n variables, with one at a time at its limits: 4n + 1 tests; robust testing 6n + 1; worst case 5ⁿ.

**Others:** cause-effect graph and decision table (combinations), state transition, pairwise, error guessing.

## White-box testing

You see the code.

| Coverage | Every … is run |
|---|---|
| Statement | statement |
| Branch (decision) | result of each decision, true and false |
| Condition | true and false of each simple condition |
| Path | path; usually impossible with loops |

Path ⊃ branch ⊃ statement. **100% statement coverage can miss a bug:** in `if (x > 0) y = 1; use(y);` the test x = 5 covers all statements but never the false branch.

### Basis path testing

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

## Maintenance

| Type | Reason | Share |
|---|---|---|
| Corrective | A fault | About a fifth |
| Adaptive | New environment or law | About a quarter |
| **Perfective** | New wishes, better speed | The largest, about half |
| Preventive | Easier future changes | Small |

## Configuration management

**Start here.** "It worked yesterday. What changed, who changed it, and why?" Configuration management can answer.

- **Configuration item:** anything under control: code, documents, tests, data.
- **Baseline:** an agreed version; it changes only by a formal procedure.

**Five tasks:** identification, version control, change control, configuration audit, status reporting.

```mermaid
flowchart LR
  R[Change request] --> E[Study effect and cost] --> C{Change control board}
  C -->|No| N[Inform the user]
  C -->|Yes| O[Check out] --> M[Change and test] --> I[Check in] --> B[New baseline]
```

**Version** = a changed copy in time. **Variant** = for another platform at the same time. **Release** = given to customers. *Access control* decides who may change; *synchronisation control* prevents overwriting. **Git** is distributed; Subversion is centralised.

## Reuse and re-engineering

| Term | Direction |
|---|---|
| Forward engineering | Design → code |
| **Reverse engineering** | Code → design, to understand |
| Restructuring | Better code at the same level |
| **Re-engineering** | Reverse + restructure + forward |

Steps of re-engineering: inventory analysis, document restructuring, reverse engineering, code restructuring, data restructuring, forward engineering.

**Reuse** saves time and brings tested parts, but the part must be found, understood and trusted. Levels: code, design (patterns), architecture (product lines), whole products (COTS).

**Lehman's laws:** a used program must keep changing, and its complexity grows unless work is done to reduce it.

## Check yourself

1. A flow graph has 11 edges and 9 nodes. Find the cyclomatic complexity.
2. Boundary value analysis of 3 variables, one at a time. How many tests are needed?
3. Which false module is needed in bottom-up integration?
4. The tax law changes, and the program is changed too. Which maintenance is it?

<details>
<summary>Show answers</summary>

1. **4**.
2. **13**. 4 × 3 + 1.
3. A **driver**.
4. **Adaptive**.

</details>
