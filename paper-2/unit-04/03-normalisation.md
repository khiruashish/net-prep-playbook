# Normalisation

[Back to Unit 4](../04-database-management-systems.md)

**Syllabus covered:** functional dependencies and normalisation for relational databases.

## The problem

**Start here.** One table holds everything:

| roll | name | course | teacher | teacher_phone |
|---|---|---|---|---|
| 1 | Asha | DB | Rao | 111 |
| 1 | Asha | OS | Sen | 222 |
| 2 | Ravi | DB | Rao | 111 |

- **Update anomaly:** Rao's new phone number must be changed in many rows.
- **Insertion anomaly:** a new course with no student cannot be stored.
- **Deletion anomaly:** if student 1 leaves OS, Sen's phone number is lost.

The cure: *one fact in one place*. Normalisation splits tables by a clear rule.

## Functional dependencies

X → Y means: two rows with the same X must have the same Y. Here roll → name, course → teacher, teacher → teacher_phone.

**Trap.** Data can only *disprove* a dependency. It comes from the meaning, not from today's rows.

**Armstrong's axioms:** reflexivity (Y ⊆ X gives X → Y), augmentation (X → Y gives XZ → YZ), transitivity. From them follow union, decomposition and pseudotransitivity. **Not** allowed: from XY → Z to X → Z.

## Closure and keys

**Closure X⁺** = everything that X determines. Start with X and keep adding.

**Worked example.** R(A, B, C, D, E) with A → B, BC → D, D → E.

- A⁺ = {A, B}.
- AC⁺ = {A, C, B, D, E}: everything. So AC is a key.
- A and C never appear on a right side, so they are in *every* key. **AC is the only key.**

**Method for keys**

1. Attributes that are never on a right side are in every key.
2. Find the closure of that set. If it is everything, it is the only key.
3. If not, add other attributes one at a time.

**Several keys.** R(A, B, C) with A → B, B → C, C → A has three keys: A, B, C.

**Minimal cover.** (1) one attribute on each right side; (2) remove extra attributes on the left; (3) remove dependencies that follow from others. *Example:* A → BC, B → C, AB → C. Split: A → B, A → C, B → C, AB → C. In AB → C, A is extra as B → C. A → C follows from A → B → C. Result: **A → B, B → C**.

## Normal forms

```mermaid
flowchart LR
  A["1NF: atomic values"] --> B["2NF: no part-key dependency"]
  B --> C["3NF: no non-key to non-key"]
  C --> D["BCNF: every determinant is a super key"]
  D --> E["4NF: no multivalued mix"]
  E --> F["5NF: no join dependency left"]
```

**A line to remember for 1NF to 3NF:** every non-key fact depends on *the key, the whole key, and nothing but the key*.

*Prime* attribute = part of some candidate key.

| Form | Test for each non-trivial X → A |
|---|---|
| 2NF | A non-prime attribute must not depend on a *part* of a candidate key |
| 3NF | X is a super key **or** A is prime |
| BCNF | X is a super key |

**Worked example: normalise the table above.** The key is {roll, course}.

1. roll → name and course → teacher are part-key: **2NF fails**. Split: STUDENT(roll, name), COURSE(course, teacher, teacher_phone), TAKES(roll, course).
2. In COURSE, teacher → teacher_phone is transitive: **3NF fails**. Split: COURSE(course, teacher), TEACHER(teacher, teacher_phone).

All four tables are now in BCNF.

### Find the highest normal form

| Relation | Dependencies | Key | Highest |
|---|---|---|---|
| R(A, B, C, D) | A → B, C → D | AC | 1NF: A is part of the key |
| R(A, B, C) | A → B, B → C | A | 2NF: B → C is transitive |
| R(A, B, C) | AB → C, C → B | AB, AC | 3NF: B is prime, C is no super key |
| R(A, B) | any | – | BCNF, for every two-attribute relation |

## 3NF or BCNF?

**The classic case.** TEACH(student, subject, teacher). Each teacher teaches one subject (teacher → subject), and {student, subject} → teacher. It is in 3NF, since *subject* is prime, but not in BCNF. Splitting into (teacher, subject) and (student, teacher) is lossless but **loses** the rule {student, subject} → teacher.

| | 3NF | BCNF |
|---|---|---|
| Lossless split always possible | Yes | Yes |
| Dependencies always kept | **Yes** | No |
| Redundancy from dependencies | A little may stay | None |

## Lossless and dependency-preserving

**Start here.** After splitting, joining the parts must give back exactly the original: no lost rows and no *extra* ones.

> R into R1 and R2 is lossless if the common attributes are a key of R1 or of R2.

*Example.* R(A, B, C), A → B. Split AB and AC: common A → B, lossless. Split AB and BC: common B determines neither A nor C, so it is **lossy**.

**Trap.** "Lossy" gives **more** rows, not fewer. Information is lost because you cannot tell which are true.

## 4NF and 5NF

A **multivalued dependency** X →→ Y: the Y values do not depend on the rest. If a student has 3 hobbies and 2 phones in one table, 3 × 2 = **6** rows are needed. 4NF splits it into (student, hobby) and (student, phone): 5 rows.

**5NF** (project-join form): a table that can be rebuilt only from three or more parts together is split.

**Expert note.** Finding all keys, or testing if an attribute is prime, is NP-complete in general. In practice, tables are often kept in 3NF, and *denormalised* on purpose for reports.

## Check yourself

1. R(A, B, C, D) with AB → C, C → D, D → A. Find all candidate keys.
2. What is the highest normal form of question 1's relation?
3. R(P, Q, R, S) with P → QR, R → S. Is the split (P, Q, R), (R, S) lossless?
4. Can a relation with a one-attribute key only fail 2NF?

<details>
<summary>Show answers</summary>

1. **AB, BC, BD**.
2. **3NF**. All attributes are prime. C → D breaks BCNF.
3. **Yes**. R is the key of (R, S). It also keeps the dependencies.
4. **No**, if it is in 1NF. A one-attribute key has no proper part.

</details>
