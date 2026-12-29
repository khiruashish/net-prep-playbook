# Normalisation

[Back to Unit 4 lessons](../unit-04.md) · [Detailed notes for this unit](../../paper-2/04-database-management-systems.md)

*Splitting tables to avoid repeated facts: functional dependency, 1NF to 5NF, BCNF*

**In this lesson:** the basics; Why bad tables hurt: anomalies; Rules for functional dependencies; Finding candidate keys, worked; Minimal (canonical) cover, worked; Testing the normal form, worked; Lossless join and dependency preservation; Fourth and fifth normal forms.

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

## Finding candidate keys, worked

R(A, B, C, D, E) with A → B, BC → D, D → E.

1. A and C never appear on a right side, so every key must contain them.
2. (AC)⁺: start AC. A → B gives ABC. BC → D gives ABCD. D → E gives ABCDE. All columns.
3. So **AC** is the only candidate key.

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

## Lossless join and dependency preservation

Splitting R into R1 and R2 is **lossless** if their shared columns are a key of R1 or R2. In the example, the shared column B is the key of R2, so it is lossless. If not, joining creates false rows (**spurious tuples**).

## Fourth and fifth normal forms

A person has several hobbies and several languages, and they are not connected. In one table every hobby must be repeated with every language. This is a **multivalued dependency**: person →→ hobby. **4NF** puts them in two tables.

**Worked example.** 3 hobbies and 2 languages need 6 rows in one table, but 3 + 2 = 5 rows in two tables. With 10 and 10 it is 100 against 20.

**5NF** splits tables that can be rebuilt only by joining three or more parts.

---

[Previous: SQL](../unit-04/03-sql.md) · [Next: Transactions and concurrency](../unit-04/05-transactions-and-concurrency.md)
