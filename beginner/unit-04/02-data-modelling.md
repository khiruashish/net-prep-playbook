# Data modelling

[Back to Unit 4 lessons](../unit-04.md) · [Detailed notes for this unit](../../paper-2/04-database-management-systems.md)

*Planning tables: ER diagrams, relational model, keys, constraints, relational algebra and calculus*

**In this lesson:** the basics; Attributes in an ER diagram; Weak entities and extended ER; From ER diagram to tables, worked; Constraints and what breaks them; Counting super keys; Relational algebra, worked; Relational calculus and Codd's rules; How the kinds of keys relate; Specialisation and generalisation, in exam words; Kinds of attributes, and counting join rows; Kinds of join.

**Exam weight:** 46 questions in 18 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

Before making tables, we draw a plan called an **ER diagram** (entity-relationship).

- **Entity** (rectangle): a thing, such as Student.
- **Attribute** (oval): a fact about it, such as name. **Multivalued** (double oval): several phone numbers. **Derived** (dashed oval): age from birth date.
- **Relationship** (diamond): a link, such as "enrols in".
- **Cardinality:** 1:1, 1:N or M:N. A **weak entity** cannot be identified without another entity.

The **relational model** stores data in tables. A row is a **tuple**, a column is an **attribute**. Number of rows = **cardinality**; number of columns = **degree**.

**Keys:** a **super key** identifies a row. A **candidate key** is a super key with nothing extra. The **primary key** is the chosen one. A **foreign key** points to a key in another table.

**Constraints:** the primary key cannot be empty (**entity integrity**). A foreign key must match an existing row or be empty (**referential integrity**).

**Relational algebra:** **σ** picks rows, **π** picks columns, **∪** joins lists, **−** removes, **×** pairs every row with every row, **⋈** joins matching rows, **÷** answers "for all" questions.

**Worked example.** Names of students in CS: π_name(σ_dept='CS'(Student)). Pick the rows, then the column.

**Relational calculus** says what you want, not how. **Tuple calculus** uses rows, **domain calculus** uses values.

**Exam tip.** An M:N relationship always becomes its own table, with both keys. A 1:N link goes on the "many" side as a foreign key.

**Quick check.** R has 5 rows and S has 4. How many rows in R × S?

<details>
<summary>Show the answer</summary>

20.

</details>

## Attributes in an ER diagram

| Kind | Example | Drawn as |
|---|---|---|
| Simple | Age | Oval |
| Composite | Name = first + last | Oval with ovals |
| Multivalued | Phone numbers | Double oval |
| Derived | Age from birth date | Dashed oval |
| Key | Roll number | Underlined |

**Participation:** **total** (double line) means every entity must take part. **Partial** (single line) means it may.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q61.

## Weak entities and extended ER

A **weak entity** has no key of its own. "Room 5" means nothing without the hostel name. It uses its owner's key plus a **partial key**.

**Extended ER** adds:

- **Specialisation:** top down, Employee into Engineer and Clerk.
- **Generalisation:** bottom up, Car and Truck into Vehicle.
- **Aggregation:** treats a relationship as one unit, so that another relationship can use it.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q67.

## From ER diagram to tables, worked

1. Each strong entity becomes a table.
2. A weak entity becomes a table with its owner's key added.
3. 1:1: add one key as a foreign key, best on the side that must take part.
4. 1:N: put the key of the "one" side into the table of the "many" side.
5. M:N: make a new table with both keys.
6. A multivalued attribute becomes its own table.

**Worked example.** Student (M) enrols in Course (N), and Teacher (1) teaches Course (N). Tables: Student, Course (with teacher_id), Teacher and Enrols (roll, course_id). That is **4 tables**.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q23; [November 2021](../../previous-papers/sessions/november-2021.md) Q68.

## Constraints and what breaks them

| Operation | May break |
|---|---|
| Insert | Domain, key, entity integrity, referential integrity |
| Delete | Referential integrity only |
| Update | Any of them, depending on the column |

If you delete a department that still has students, the DBMS may **restrict** (refuse), **cascade** (delete the students too) or **set null**.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q35, Q39; [November 2021](../../previous-papers/sessions/november-2021.md) Q64; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q14, Q15; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q31; [June 2025](../../previous-papers/sessions/june-2025.md) Q70.

## Counting super keys

**Worked example.** R(A, B, C, D) with one candidate key A. A super key is A plus any of the other 3 columns: 2³ = **8**.

**Worked example.** If A and B are each candidate keys of R(A, B, C, D): 8 + 8 − 4 = **12** (inclusion-exclusion).

## Relational algebra, worked

Student: (1, Asha, CS), (2, Ravi, IT), (3, Meena, CS). Marks: (1, 80), (3, 65).

| Question | Algebra | Answer |
|---|---|---|
| CS students | σ dept=CS (Student) | Rows 1 and 3 |
| All names | π name (Student) | Asha, Ravi, Meena |
| Names with marks | π name, marks (Student ⋈ Marks) | (Asha, 80), (Meena, 65) |
| Students with no marks | π roll (Student) − π roll (Marks) | 2 |

**Basic operators:** σ, π, ∪, −, ×, ρ (rename). ⋈, ∩ and ÷ can be made from them.

**Division** answers "for all": Takes ÷ Courses gives students who take **every** course.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q31, Q32, Q33, Q34, Q35; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q50; [June 2025](../../previous-papers/sessions/june-2025.md) Q17; [June 2026](../../previous-papers/sessions/june-2026.md) Q84.

## Relational calculus and Codd's rules

**Tuple calculus:** { t.name ∣ Student(t) ∧ t.dept = 'CS' } means "names of all rows t in Student whose dept is CS". A **safe** expression gives a finite answer. Safe calculus and relational algebra have equal power.

**Codd's rules** (numbered 0 to 12) say what a truly relational system must do. Key ones: all data is in tables (information rule), every value can be reached by table, column and key (guaranteed access), NULL is handled in one way, the catalogue is itself in tables, views that can be updated in theory must be updatable, and physical and logical data independence.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q31; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q87; [June 2026](../../previous-papers/sessions/june-2026.md) Q85.

## How the kinds of keys relate

Every **primary** key is a **candidate** key, and every candidate key is a **super** key. **Alternate keys** are candidate keys not chosen. A **composite** key has several columns. A **surrogate** key is an invented number.

**A many-to-one relationship as a rule:** if many rows of R1 go with one row of R2, then pk(R1) → pk(R2). One-to-one gives arrows both ways.

**Kinds of integrity:** **entity** (no duplicate or empty key), **domain** (allowed values), **referential** (links are valid), **user-defined** (business rules).

**When can a foreign key from R1 to R2 break?** On **insert into R1**, **delete from R2**, and updates of these columns. Delete from R1 and insert into R2 are always safe.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q8, Q9; [December 2016](../../previous-papers/december-2016-paper-2.md) Q17; [November 2017](../../previous-papers/november-2017-paper-2.md) Q18; [July 2018](../../previous-papers/july-2018-paper-2.md) Q67, Q69; [June 2019](../../previous-papers/sessions/june-2019.md) Q36; [June 2026](../../previous-papers/sessions/june-2026.md) Q87.

## Specialisation and generalisation, in exam words

**Specialisation:** start with Employee and define **subclasses** such as Engineer, each with its own extra attributes and relationships. **Generalisation:** start with Car and Truck and define a **general** type, Vehicle. Making a general type is therefore not specialisation.

**Constraints:** **disjoint** (one subclass at most) or **overlapping**; **total** (must be in one) or **partial**.

A relationship set is a subset of the **Cartesian product** of the entity sets.

**ON DELETE CASCADE, worked:** R(A, C), where C refers to A: (2,4), (3,4), (4,3), (5,2), (7,2). Delete (2,4). Then rows with C = 2 go: (5,2), (7,2). Then rows with C = 5 or 7: none. In all, **3** rows go.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q71; [June 2026](../../previous-papers/sessions/june-2026.md) Q89.

## Kinds of attributes, and counting join rows

| Attribute | Example |
|---|---|
| Simple | Age |
| Composite (has parts) | Address: street, city, PIN |
| Multivalued | Phone numbers |
| Derived | Age, worked out from date of birth |
| Complex | Composite and multivalued mixed |

**Join counts:** X has 5 rows and Y has 3. The product has 15. A natural join has from 0 to 15.

**Worked example.** Keys in X: a, b, c, d. Keys in Y: b, c, e. Inner join 2; left outer 4; right outer 3; full outer 5.

**Degree** = number of columns. **Cardinality** = number of rows.

**Alternate key:** a candidate key that was not chosen as the primary key.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q32; [December 2019](../../previous-papers/sessions/december-2019.md) Q21; [November 2021](../../previous-papers/sessions/november-2021.md) Q62; [September 2022](../../previous-papers/sessions/september-2022.md) Q89; [December 2023](../../previous-papers/sessions/december-2023.md) Q96, Q97, Q98, Q99, Q100; [December 2024](../../previous-papers/sessions/december-2024.md) Q11, Q65.

## Kinds of join

| Join | Keeps |
|---|---|
| Theta join | Pairs that meet any condition, such as A.x > B.y |
| Equi join | Pairs with equal values; both columns stay |
| Natural join | Like equi join on all columns with the same name; the repeated column is dropped |
| Semi join | Rows of A that have a partner in B, only the columns of A |
| Anti join | Rows of A that have **no** partner in B |
| Outer joins | Also the rows without a partner, filled with NULL |

Every join can be made from a Cartesian product followed by a selection.

**Set operations** from mathematics (union, intersection, difference, product) are also part of relational algebra. The first three need tables with matching columns.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q33; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q13.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q17: Examples of integrity constraints.
- Q18: Tables for M, N, a 1-to-many and a many-to-many relationship.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q8: Relation among keys.
- Q9: Many-to-one from R1 to R2.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q18: Match kinds of integrity.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q67: Many-to-one from r1 to r2 as a functional dependency.
- Q69: Which operations can violate a foreign key from R1 to R2?

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/04-data-modelling.md), in the style of the exam.

---

[Previous: Database concepts and architecture](../unit-04/01-database-concepts-and-architecture.md) · [Next: SQL](../unit-04/03-sql.md)
