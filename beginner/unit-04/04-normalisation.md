# Normalisation

[Back to Unit 4 lessons](../unit-04.md) · [Detailed notes for this unit](../../paper-2/04-database-management-systems.md)

*Splitting tables to avoid repeated facts: functional dependency, 1NF to 5NF, BCNF*

**In this lesson:** the basics; Why bad tables hurt: anomalies; Rules for functional dependencies; Finding candidate keys, worked; Minimal (canonical) cover, worked; Testing the normal form, worked; Lossless join and dependency preservation; Fourth and fifth normal forms; Lossless or not? Three quick cases; Several candidate keys, worked; Minimal cover, worked.

**Exam weight:** 32 questions in 18 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

**Normalisation** splits tables so that each fact is stored once. If a teacher's phone number is written in 50 rows, you must change it 50 times and may miss one.

**Functional dependency X → Y:** if you know X, you know Y. Roll number → name.

**Closure X⁺:** everything you can find out from X. If X⁺ has all columns, X is a super key.

**Steps:**

- **1NF:** one value per cell.
- **2NF:** 1NF, and no non-key column depends on only part of a key.
- **3NF:** 2NF, and no non-key column depends on another non-key column (no **transitive** dependency).
- **BCNF:** for every X → Y that is not trivial, X is a super key.
- **4NF:** no unwanted **multivalued** dependency. **5NF:** no unwanted **join** dependency.

**Worked example.** Student(roll, name, dept, dept_head). roll → dept and dept → dept_head. The head depends on the key only through dept, so it breaks 3NF. Split: Student(roll, name, dept) and Dept(dept, dept_head).

**Worked example.** R(A, B, C, D) with A → B, B → C, C → D. A⁺ = {A, B, C, D}, so A is the key. B → C breaks 3NF, so R is only in 2NF.

**Good splitting:** **lossless** means joining gives back exactly the original. For two parts, the shared columns must be a key of at least one part. **Dependency preserving** means every rule can still be checked inside one table.

**Exam tip.** 3NF can always be both lossless and dependency preserving. BCNF can always be lossless, but may lose a dependency.

**Quick check.** If every candidate key has a single column, which normal form is automatic after 1NF?

<details>
<summary>Show the answer</summary>

2NF, because there is no "part of a key".

</details>

## Why bad tables hurt: anomalies

Table: (roll, name, course, teacher, teacher_phone).

- **Insert anomaly:** you cannot add a new teacher until a student takes the course.
- **Update anomaly:** a new phone number must be changed in many rows.
- **Delete anomaly:** if the last student leaves, the teacher's details vanish.

Splitting into Student, Course and Teacher cures all three.

## Rules for functional dependencies

**Armstrong's rules:**

- **Reflexive:** if Y is part of X, then X → Y.
- **Augmentation:** if X → Y, then XZ → YZ.
- **Transitive:** if X → Y and Y → Z, then X → Z.

From these come **union** (X → Y and X → Z give X → YZ), **decomposition** (the reverse) and **pseudo-transitivity**.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q67; [September 2022](../../previous-papers/sessions/september-2022.md) Q61; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q16; [June 2023](../../previous-papers/sessions/june-2023.md) Q51; [June 2025](../../previous-papers/sessions/june-2025.md) Q33; [June 2026](../../previous-papers/sessions/june-2026.md) Q88.

## Finding candidate keys, worked

R(A, B, C, D, E) with A → B, BC → D, D → E.

1. A and C never appear on a right side, so every key must contain them.
2. (AC)⁺: start AC. A → B gives ABC. BC → D gives ABCD. D → E gives ABCDE. All columns.
3. So **AC** is the only candidate key.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q82; [December 2019](../../previous-papers/sessions/december-2019.md) Q97; [November 2020](../../previous-papers/sessions/november-2020.md) Q14; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q14; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q8.

## Minimal (canonical) cover, worked

Remove everything extra from A → BC, B → C, A → B, AB → C.

1. Split the right sides: A → B, A → C, B → C, AB → C.
2. In AB → C, A alone gives C, so B is extra: it becomes A → C.
3. A → C follows from A → B and B → C, so remove it.
4. Result: **A → B, B → C**.

## Testing the normal form, worked

R(A, B, C, D), key AB, with AB → C and B → D.

- B → D: B is only a part of the key, so there is a partial dependency. R is not in 2NF; it is only in **1NF**.
- Split: R1(A, B, C) and R2(B, D). Both are in BCNF.

**3NF test:** for each X → Y, either X is a super key or Y is a **prime attribute** (part of some key). **BCNF test:** X must be a super key, with no exception.

**Worked example.** R(Student, Subject, Teacher): (Student, Subject) → Teacher and Teacher → Subject. Teacher is not a super key, but Subject is prime. So R is in 3NF and not in BCNF.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q98; [June 2023](../../previous-papers/sessions/june-2023.md) Q29; [June 2025](../../previous-papers/sessions/june-2025.md) Q52.

## Lossless join and dependency preservation

Splitting R into R1 and R2 is **lossless** if their shared columns are a key of R1 or R2. In the example, the shared column B is the key of R2, so it is lossless. If not, joining creates false rows (**spurious tuples**).

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q100; [June 2023](../../previous-papers/sessions/june-2023.md) Q24; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q21.

## Fourth and fifth normal forms

A person has several hobbies and several languages, and they are not connected. In one table every hobby must be repeated with every language. This is a **multivalued dependency**: person →→ hobby. **4NF** puts them in two tables.

**Worked example.** 3 hobbies and 2 languages need 6 rows in one table, but 3 + 2 = 5 rows in two tables. With 10 and 10 it is 100 against 20.

**5NF** splits tables that can be rebuilt only by joining three or more parts.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q34; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q35; [December 2024](../../previous-papers/sessions/december-2024.md) Q34, Q78.

## Lossless or not? Three quick cases

| Split | Shared | Lossless? | Dependencies kept? |
|---|---|---|---|
| R(A,B,C), A→B: (A,B), (A,C) | A, key of (A,B) | Yes | Yes |
| R(A,B,C), A→B, B→C: (A,B), (A,C) | A | Yes | No, B→C is lost |
| R(A,B,C,D), A→B, C→D: (A,B), (C,D) | None | No | Yes |

If the parts share nothing, joining gives every pair, so the original is lost.

**Worked example.** R(a, b, c, d) with a → c and b → d. The key is **ab**. c depends on only a, a part of the key, so R is only in **1NF**.

**Good ER designs usually give 3NF tables.** Only 1NF is truly guaranteed.

**Prime attribute:** part of some candidate key. **BCNF** may lose a dependency; 3NF never needs to.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q10; [December 2016](../../previous-papers/december-2016-paper-2.md) Q19; [November 2017](../../previous-papers/november-2017-paper-2.md) Q19; [July 2018](../../previous-papers/july-2018-paper-2.md) Q64, Q66.

## Several candidate keys, worked

R(A, B, C, D, E) with A → B, BC → D, D → A.

1. E and C are on no right side, so every key contains **CE**.
2. (CE)⁺ = CE, not enough.
3. Add one letter: ACE⁺: A → B, BC → D: all. BCE⁺: D, then A: all. DCE⁺: A, then B: all.
4. Keys: **ACE, BCE, CDE**. Every letter is prime, so R is at least in 3NF.

**When BCNF loses a dependency:** AB → C with C → B. Splitting on C → B separates A, B and C, so AB → C can no longer be checked in one table.

**5NF** is about **join dependency**; **4NF** about multivalued dependency; **DKNF** about domains and keys.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q2, Q41; [June 2026](../../previous-papers/sessions/june-2026.md) Q88.

## Minimal cover, worked

Make the smallest set of rules that means the same.

1. One letter on each right side.
2. Remove letters from the left side that are not needed.
3. Remove rules that follow from the others.

**Worked example.** A → BC, B → C, AB → D. Step 1: A → B, A → C, B → C, AB → D. Step 2: A gives B, so AB → D becomes A → D. Step 3: A → C follows from A → B → C, so drop it. Answer: **A → B, B → C, A → D**.

**Match quickly:** BCNF: every FD comes from a key. 4NF: every MVD. 5NF (project-join normal form): every join dependency. 1NF: single values only.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q96, Q99; [September 2022](../../previous-papers/sessions/september-2022.md) Q61; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q50; [December 2023](../../previous-papers/sessions/december-2023.md) Q69; [December 2024](../../previous-papers/sessions/december-2024.md) Q78.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q19: R(MNPQ), M→N, P→Q, split into MN and PQ.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q10: R(A, B, C, D), A→C, B→D.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q19: What prevents modification anomalies?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q64: Which normal form do relations from an E-R model have?
- Q66: R(a, b, c, d) with a → c and b → d.

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/04-normalisation.md), in the style of the exam.

---

[Previous: SQL](../unit-04/03-sql.md) · [Next: Transactions and concurrency](../unit-04/05-transactions-and-concurrency.md)
