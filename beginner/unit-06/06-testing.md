# Testing

[Back to Unit 6 lessons](../unit-06.md) · [Detailed notes for this unit](../../paper-2/06-software-engineering.md)

*Finding mistakes: unit, integration, system, acceptance, black box, white box, path testing*

**In this lesson:** the basics; Error, fault, bug and failure; Levels of testing; Basis path testing, worked; Control structure testing; Black-box methods, worked; System tests and after a change; Debugging; More words about tests; Volume test and testability.

**Exam weight:** 32 questions in 16 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q20; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q54, Q71; [December 2023](../../previous-papers/sessions/december-2023.md) Q32.

## Error, fault, bug and failure

A tired programmer types &lt; instead of &lt;= (**error**, a human mistake). The code now holds a wrong line (**fault**, also called **bug** or **defect**). A user aged exactly 60 is refused (**failure**, seen from outside). A fault may stay hidden for years until the right input arrives.

## Levels of testing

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

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q11; [September 2022](../../previous-papers/sessions/september-2022.md) Q28; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q55; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q81; [June 2025](../../previous-papers/sessions/june-2025.md) Q85; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q138.

## Basis path testing, worked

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

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q91, Q92, Q93, Q94, Q95; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q24.

## Control structure testing

- **Condition testing:** every simple condition both true and false.
- **Data flow testing:** follow a variable from where it is set (**def**) to where it is used (**use**).
- **Loop testing:** 0 times, once, twice, a typical number, n − 1, n, n + 1.

**Strength:** path coverage includes branch coverage, which includes statement coverage.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q56; [June 2019](../../previous-papers/sessions/june-2019.md) Q53.

## Black-box methods, worked

A form accepts marks from 0 to 100.

| Method | Test values |
|---|---|
| Equivalence classes | −5 (wrong), 50 (right), 120 (wrong) |
| Boundary values | −1, 0, 1, 99, 100, 101 |
| Decision table | Marks and attendance: each mix of yes and no |
| Cause-effect graph | Links between inputs and outputs |
| State transition | ATM: card in → PIN → menu |

**Worked example.** Boundary value analysis for n inputs gives 4n + 1 tests. For 2 inputs: 9. **Robust** testing also goes just outside: 6n + 1 = 13.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q51; [June 2025](../../previous-papers/sessions/june-2025.md) Q43.

## System tests and after a change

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

## Debugging

Testing shows that something is wrong. Debugging finds why. **Brute force:** print everything. **Backtracking:** go backwards from the failure. **Cause elimination:** guess causes and rule them out one by one; **binary search** through versions finds the change that broke it.

## More words about tests

- **Component test:** one part through its interface. **Scenario test:** a realistic story from start to end.
- **Release test:** a separate team tests the version meant for customers.
- **Coverage, weakest to strongest:** statement, branch, condition, path.
- **Validation:** the right product (ask the user). **Verification:** built right (check against the design).

**Order:** unit → integration → system → acceptance. A higher **cyclomatic complexity** means more independent paths, so more tests.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q60; [June 2023](../../previous-papers/sessions/june-2023.md) Q7, Q15; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q137.

## Volume test and testability

| Test | Asks |
|---|---|
| Volume | Can it hold very much data? |
| Stress | What happens above its limits? |
| Performance | Is it quick enough? |
| Recovery | Does it come back after a crash? |
| Mutation | Do my tests notice small planted mistakes? |

**Easy to test means:** operable, observable, controllable, simple, stable, understandable. "Repairable" is not on this list.

**Boundary value cases for n inputs:** 4n + 1. Example: 3 inputs: 13. Robust testing: 6n + 1 = 19.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q27; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q71; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q24; [December 2024](../../previous-papers/sessions/december-2024.md) Q28.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q43: Regression testing and equivalence partitioning.
- Q44: Top-down testing.
- Q47: Validation, verification, testing, debugging.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q44: Normal order of testing.
- Q45: Which testing follows a maintenance change?

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/06-testing.md), in the style of the exam.

---

[Previous: Estimation and scheduling](../unit-06/05-estimation-and-scheduling.md) · [Next: Configuration management](../unit-06/07-configuration-management.md)
