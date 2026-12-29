# Data modelling

[Back to Unit 4 lessons](../unit-04.md) · [Detailed notes for this unit](../../paper-2/04-database-management-systems.md)

*Planning tables: ER diagrams, relational model, keys, constraints, relational algebra and calculus*

**In this lesson:** the basics; Attributes in an ER diagram; Weak entities and extended ER; From ER diagram to tables, worked; Constraints and what breaks them; Counting super keys; Relational algebra, worked; Relational calculus and Codd's rules.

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

## Weak entities and extended ER

A **weak entity** has no key of its own. "Room 5" means nothing without the hostel name. It uses its owner's key plus a **partial key**.

**Extended ER** adds:

- **Specialisation:** top down, Employee into Engineer and Clerk.
- **Generalisation:** bottom up, Car and Truck into Vehicle.
- **Aggregation:** treats a relationship as one unit, so that another relationship can use it.

## From ER diagram to tables, worked

1. Each strong entity becomes a table.
2. A weak entity becomes a table with its owner's key added.
3. 1:1: add one key as a foreign key, best on the side that must take part.
4. 1:N: put the key of the "one" side into the table of the "many" side.
5. M:N: make a new table with both keys.
6. A multivalued attribute becomes its own table.

**Worked example.** Student (M) enrols in Course (N), and Teacher (1) teaches Course (N). Tables: Student, Course (with teacher_id), Teacher and Enrols (roll, course_id). That is **4 tables**.

## Constraints and what breaks them

| Operation | May break |
|---|---|
| Insert | Domain, key, entity integrity, referential integrity |
| Delete | Referential integrity only |
| Update | Any of them, depending on the column |

If you delete a department that still has students, the DBMS may **restrict** (refuse), **cascade** (delete the students too) or **set null**.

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

## Relational calculus and Codd's rules

**Tuple calculus:** { t.name ∣ Student(t) ∧ t.dept = 'CS' } means "names of all rows t in Student whose dept is CS". A **safe** expression gives a finite answer. Safe calculus and relational algebra have equal power.

**Codd's rules** (numbered 0 to 12) say what a truly relational system must do. Key ones: all data is in tables (information rule), every value can be reached by table, column and key (guaranteed access), NULL is handled in one way, the catalogue is itself in tables, views that can be updated in theory must be updatable, and physical and logical data independence.

---

[Previous: Database concepts and architecture](../unit-04/01-database-concepts-and-architecture.md) · [Next: SQL](../unit-04/03-sql.md)
