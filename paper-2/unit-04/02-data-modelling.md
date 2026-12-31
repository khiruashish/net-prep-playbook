# Data modelling

[Unit 4: Database Management Systems](../04-database-management-systems.md)

*Planning tables: ER diagrams, relational model, keys, constraints, relational algebra and calculus*

**Exam weight:** 46 questions in 18 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

Before building a house you draw a plan. Before building a database you draw things (entities), facts about them (attributes) and links between them (relationships).

### Words you need first

| Word | Meaning |
|---|---|
| **Entity** | a thing we store facts about |
| **Attribute** | one fact |
| **Relationship** | a link |
| **Key** | what makes a row unique |
| **Tuple** | a row |
| **Constraint** | a rule for data |

### The whole picture

```mermaid
erDiagram
STUDENT ||--o{ ENROLMENT : makes
COURSE ||--o{ ENROLMENT : has
```

### Entity-relationship diagram

Rectangle: entity. Oval: attribute. Diamond: relationship. Underline: key.

**Main points**

- **One to one:** person and passport
- **One to many:** department and employees
- **Many to many:** students and courses
- **Weak entity:** cannot be identified alone (double rectangle)

**Advantages**

- Easy to discuss with people who do not know computers

**Disadvantages and limits**

- Cannot show every rule

### Relational model: the basics

Everything is in tables. Rows have no order, and each cell has one value.

**Advantages**

- Simple
- Strong mathematics
- One language, SQL

**Disadvantages and limits**

- Joining many tables is slow
- Not natural for pictures or graphs

### Keys and constraints

Super key: any set that is unique. Candidate key: a smallest one. Primary key: the chosen one. Foreign key: points to the key of another table.

**Main points**

- **Domain:** right kind of value
- **Key:** no two alike
- **Entity:** primary key is never NULL
- **Referential:** a foreign key must match or be NULL

**Example:** Roll number is a candidate key. Roll number with name is only a super key.

**Advantages**

- Wrong and double entries are stopped

**Disadvantages and limits**

- Checks slow down large loads

### From diagram to tables

Each entity becomes a table. One to many: put the key of the "one" side into the "many" side. Many to many: make a new table with both keys.

```mermaid
erDiagram
DEPARTMENT ||--o{ EMPLOYEE : has
EMPLOYEE }o--o{ PROJECT : works_on
```

**Where it is used**

- The step from the plan to a real database

### Update operations and violations

Insert, delete and update can break rules. The system may refuse, set NULL, or cascade (change the others too).

**Example:** Deleting a department that still has employees breaks referential integrity.

**Advantages**

- **Cascade:** nothing left hanging
- **Refuse:** safe

**Disadvantages and limits**

- **Cascade:** one delete may remove much more than expected

### Relational algebra: the basics

Operations that take tables and give a table. It says how to get the answer.

**Main points**

- σ select rows
- π select columns
- ⋈ join
- ∪ union
- − difference
- × product
- ÷ division ("for all")

**Where it is used**

- Inside every query optimiser

### Relational calculus: the basics

Says what is wanted and not how. Tuple calculus uses rows as variables; domain calculus uses values.

**Advantages**

- You think about the result and not the steps

**Disadvantages and limits**

- Unsafe expressions could give endless answers

**Where it is used**

- The idea behind SQL and QBE

> **Common mistake:** Algebra and safe calculus have equal power.

### Codd's rules: the basics

Thirteen rules, numbered 0 to 12, that say what a truly relational system must do: all data in tables, proper NULLs, one full language, independence.

**Where it is used**

- A yardstick; hardly any product satisfies all of them

## Learn

### The basics

Before making tables, we draw a plan called an **ER diagram** (entity-relationship).

![ER diagram: Student enrols in Course, many to many, with attributes](../../assets/diagrams/er-diagram.svg)

*Underline = key. Double oval = multivalued. Dashed oval = derived.*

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

### Attributes in an ER diagram

| Kind | Example | Drawn as |
|---|---|---|
| Simple | Age | Oval |
| Composite | Name = first + last | Oval with ovals |
| Multivalued | Phone numbers | Double oval |
| Derived | Age from birth date | Dashed oval |
| Key | Roll number | Underlined |

**Participation:** **total** (double line) means every entity must take part. **Partial** (single line) means it may.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q61.

### Weak entities and extended ER

A **weak entity** has no key of its own. "Room 5" means nothing without the hostel name. It uses its owner's key plus a **partial key**.

**Extended ER** adds:

- **Specialisation:** top down, Employee into Engineer and Clerk.
- **Generalisation:** bottom up, Car and Truck into Vehicle.
- **Aggregation:** treats a relationship as one unit, so that another relationship can use it.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q67.

### Specialisation and generalisation, in exam words

**Specialisation:** start with Employee and define **subclasses** such as Engineer, each with its own extra attributes and relationships. **Generalisation:** start with Car and Truck and define a **general** type, Vehicle. Making a general type is therefore not specialisation.

**Constraints:** **disjoint** (one subclass at most) or **overlapping**; **total** (must be in one) or **partial**.

A relationship set is a subset of the **Cartesian product** of the entity sets.

**ON DELETE CASCADE, worked:** R(A, C), where C refers to A: (2,4), (3,4), (4,3), (5,2), (7,2). Delete (2,4). Then rows with C = 2 go: (5,2), (7,2). Then rows with C = 5 or 7: none. In all, **3** rows go.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q71; [June 2026](../../previous-papers/2026.md?id=june-2026) Q89.

### From ER diagram to tables, worked

```mermaid
flowchart TD
  E["Entity"] --> T["Its own table"]
  M["M:N relationship"] --> J["A new table with both keys"]
  O["1:N relationship"] --> F["Foreign key on the N side"]
  V["Multivalued attribute"] --> N["A new table"]
```

1. Each strong entity becomes a table.
2. A weak entity becomes a table with its owner's key added.
3. 1:1: add one key as a foreign key, best on the side that must take part.
4. 1:N: put the key of the "one" side into the table of the "many" side.
5. M:N: make a new table with both keys.
6. A multivalued attribute becomes its own table.

**Worked example.** Student (M) enrols in Course (N), and Teacher (1) teaches Course (N). Tables: Student, Course (with teacher_id), Teacher and Enrols (roll, course_id). That is **4 tables**.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q23; [November 2021](../../previous-papers/2021.md?id=november-2021) Q68.

### Constraints and what breaks them

| Operation | May break |
|---|---|
| Insert | Domain, key, entity integrity, referential integrity |
| Delete | Referential integrity only |
| Update | Any of them, depending on the column |

If you delete a department that still has students, the DBMS may **restrict** (refuse), **cascade** (delete the students too) or **set null**.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q35, Q39; [November 2021](../../previous-papers/2021.md?id=november-2021) Q64; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q14, Q15; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q31; [June 2025](../../previous-papers/2025.md?id=june-2025) Q70.

### How the kinds of keys relate

Every **primary** key is a **candidate** key, and every candidate key is a **super** key. **Alternate keys** are candidate keys not chosen. A **composite** key has several columns. A **surrogate** key is an invented number.

```mermaid
flowchart TD
  N0["Super key: identifies a row"] --> N1
  N1["Candidate key: no extra column"] --> N2
  N2["Primary key: the chosen one"]
```

**A many-to-one relationship as a rule:** if many rows of R1 go with one row of R2, then pk(R1) → pk(R2). One-to-one gives arrows both ways.

**Kinds of integrity:** **entity** (no duplicate or empty key), **domain** (allowed values), **referential** (links are valid), **user-defined** (business rules).

**When can a foreign key from R1 to R2 break?** On **insert into R1**, **delete from R2**, and updates of these columns. Delete from R1 and insert into R2 are always safe.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q8, Q9; [December 2016](../../previous-papers/december-2016-paper-2.md) Q17; [November 2017](../../previous-papers/november-2017-paper-2.md) Q18; [July 2018](../../previous-papers/july-2018-paper-2.md) Q67, Q69; [June 2019](../../previous-papers/2019.md?id=june-2019) Q36; [June 2026](../../previous-papers/2026.md?id=june-2026) Q87.

### Counting super keys

**Worked example.** R(A, B, C, D) with one candidate key A. A super key is A plus any of the other 3 columns: 2³ = **8**.

**Worked example.** If A and B are each candidate keys of R(A, B, C, D): 8 + 8 − 4 = **12** (inclusion-exclusion).

### Relational algebra, worked

Student: (1, Asha, CS), (2, Ravi, IT), (3, Meena, CS). Marks: (1, 80), (3, 65).

| Question | Algebra | Answer |
|---|---|---|
| CS students | σ dept=CS (Student) | Rows 1 and 3 |
| All names | π name (Student) | Asha, Ravi, Meena |
| Names with marks | π name, marks (Student ⋈ Marks) | (Asha, 80), (Meena, 65) |
| Students with no marks | π roll (Student) − π roll (Marks) | 2 |

**Basic operators:** σ, π, ∪, −, ×, ρ (rename). ⋈, ∩ and ÷ can be made from them.

**Division** answers "for all": Takes ÷ Courses gives students who take **every** course.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q31, Q32, Q33, Q34, Q35; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q50; [June 2025](../../previous-papers/2025.md?id=june-2025) Q17; [June 2026](../../previous-papers/2026.md?id=june-2026) Q84.

### Kinds of join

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

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q33; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q13.

### Kinds of attributes, and counting join rows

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

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q32; [December 2019](../../previous-papers/2019.md?id=december-2019) Q21; [November 2021](../../previous-papers/2021.md?id=november-2021) Q62; [September 2022](../../previous-papers/2022.md?id=september-2022) Q89; [December 2023](../../previous-papers/2023.md?id=december-2023) Q96, Q97, Q98, Q99, Q100; [December 2024](../../previous-papers/2024.md?id=december-2024) Q11, Q65.

### Relational calculus and Codd's rules

**Tuple calculus:** { t.name ∣ Student(t) ∧ t.dept = 'CS' } means "names of all rows t in Student whose dept is CS". A **safe** expression gives a finite answer. Safe calculus and relational algebra have equal power.

**Codd's rules** (numbered 0 to 12) say what a truly relational system must do. Key ones: all data is in tables (information rule), every value can be reached by table, column and key (guaranteed access), NULL is handled in one way, the catalogue is itself in tables, views that can be updated in theory must be updatable, and physical and logical data independence.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q31; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q87; [June 2026](../../previous-papers/2026.md?id=june-2026) Q85.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: From an ER story to a design

Decide the kind of attribute, link or entity, or the number of tables.

**1.** Age can be found from the date of birth.

<details><summary>Show the working</summary>

- It need not be stored.
- **Derived attribute (dashed oval)**

</details>

**2.** A person can have many phone numbers.

<details><summary>Show the working</summary>

- It needs its own table.
- **Multivalued attribute (double oval)**

</details>

**3.** Name is made of first name and last name.

<details><summary>Show the working</summary>

- It can be split into parts.
- **Composite attribute**

</details>

**4.** Roll number tells one student from another.

<details><summary>Show the working</summary>

- Its value is different for each one.
- **Key attribute (underlined)**

</details>

**5.** A room number has meaning only inside its hostel.

<details><summary>Show the working</summary>

- It needs the key of its owner.
- **Weak entity (double rectangle)**

</details>

**6.** Every loan must belong to a customer.

<details><summary>Show the working</summary>

- No loan can be alone.
- **Total participation of loan (double line)**

</details>

**7.** Some employees manage a department, but most do not.

<details><summary>Show the working</summary>

- Taking part is not a must.
- **Partial participation of employee (single line)**

</details>

**8.** One country has one capital, and a capital belongs to one country.

<details><summary>Show the working</summary>

- At most one on each side.
- **1 : 1**

</details>

**9.** One department has many employees, and each employee has one department.

<details><summary>Show the working</summary>

- The foreign key goes on the N side, in Employee.
- **1 : N**

</details>

**10.** Students take many courses, and a course has many students.

<details><summary>Show the working</summary>

- It needs a third table with both keys.
- **M : N**

</details>

**11.** How many tables for M : N between Student and Course, with no multivalued attributes?

<details><summary>Show the working</summary>

- Student, Course, and one for the link.
- **3 tables**

</details>

**12.** What is the smallest number of tables for 1 : N between Department and Employee?

<details><summary>Show the working</summary>

- The link becomes a foreign key in Employee.
- **2 tables**

</details>

**13.** What is the smallest number of tables for 1 : 1 when both sides take part totally?

<details><summary>Show the working</summary>

- Both can be joined in one.
- **1 table**

</details>

**14.** Entity Student has one multivalued attribute, phone. How many tables?

<details><summary>Show the working</summary>

- Student, and (roll number, phone).
- **2 tables**

</details>

**15.** What is the key of the table for a weak entity Room (room number) owned by Hostel (hostel id)?

<details><summary>Show the working</summary>

- The owner’s key and the partial key together.
- **(hostel id, room number)**

</details>

**16.** Car and Truck have common features, so you make Vehicle above them.

<details><summary>Show the working</summary>

- From below to above.
- **Generalisation**

</details>

**17.** You split Employee into Engineer and Clerk.

<details><summary>Show the working</summary>

- From above to below.
- **Specialisation**

</details>

**18.** A person can be both a student and an employee in the college.

<details><summary>Show the working</summary>

- One member may be in two subclasses.
- **Overlapping specialisation (o)**

</details>

**19.** Every account is either savings or current, never both.

<details><summary>Show the working</summary>

- Exactly one of the two.
- **Disjoint specialisation (d), total**

</details>

**20.** The link "works on" between Employee and Project has its own link to Manager.

<details><summary>Show the working</summary>

- A link is treated as one entity.
- **Aggregation**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Entity-relationship model

**Start here.** Before making tables, draw the *things* (entities), their *facts* (attributes) and how they are *connected* (relationships).

```mermaid
erDiagram
  DEPARTMENT ||--o{ STUDENT : has
  STUDENT }o--o{ COURSE : takes
  STUDENT ||--o{ GUARDIAN : "is supported by"
  STUDENT {
    int roll PK
    string name
  }
  COURSE {
    string code PK
    string title
  }
  GUARDIAN {
    string name "partial key"
    string phone
  }
```

| Chen symbol | Meaning |
|---|---|
| Rectangle, double rectangle | Entity, weak entity |
| Diamond, double diamond | Relationship, identifying relationship |
| Ellipse | Attribute; underlined = key, double = multivalued, dashed = derived |
| Double line | Total participation: every entity must take part |

A **weak entity** has no key of its own. GUARDIAN needs roll + name.

#### ER to tables

| In the diagram | In tables |
|---|---|
| Strong entity | One table |
| Weak entity | Owner's key + partial key = primary key |
| 1:N | Foreign key on the **N** side |
| M:N | New table with both keys |
| 1:1 | Foreign key on the side with total participation |
| Multivalued attribute | New table |

**Worked example.** The diagram above gives DEPARTMENT, STUDENT (with dept_id), COURSE, GUARDIAN and TAKES(roll, code): **5 tables**.

**Extended ER:** *specialisation* (top-down: Person → Student, Teacher), *generalisation* (bottom-up), *aggregation* (a relationship treated as an entity).

### Relational model

A relation is a set of tuples, so there are **no duplicate rows and no order**. *Degree* = columns; *cardinality* = rows.

| Key | Meaning |
|---|---|
| Super key | Any set of columns that identifies a row |
| Candidate key | A super key with nothing to spare |
| Primary key | The chosen candidate key; never NULL |
| Alternate key | The other candidate keys |
| Foreign key | Refers to a candidate key, perhaps of the same table; may be NULL |

**Counting.** R(A, B, C, D) with the only candidate key A has 2³ = **8** super keys. With candidate keys A and B: 8 + 8 − 4 = **12**.

**Which rule can each operation break?**

| | Domain | Key | Entity integrity | Referential |
|---|---|---|---|---|
| Insert | Yes | Yes | Yes | Yes |
| Delete | No | No | No | **Yes** |
| Update | Yes | Yes | Yes | Yes |

Reactions to a referential violation: RESTRICT, CASCADE, SET NULL, SET DEFAULT.

### Relational algebra

| Operator | Does | SQL |
|---|---|---|
| σ | Chooses rows | WHERE |
| π | Chooses columns and removes duplicates | SELECT DISTINCT |
| × | All pairs | CROSS JOIN |
| ⋈ | Matching pairs | JOIN |
| ∪, ∩, − | Set operations on compatible relations | UNION, INTERSECT, EXCEPT |
| ρ | Renames | AS |
| ÷ | "For all" | Double NOT EXISTS |

**Basic six:** σ, π, ×, ∪, −, ρ. The others are built from them: R ∩ S = R − (R − S).

**Worked example.** Names of students who took CS101: π_name(σ_code = 'CS101'(STUDENT ⋈ TAKES)).

**Division.** Who took *all* the required courses?

| TAKES | | REQUIRED | | TAKES ÷ REQUIRED |
|---|---|---|---|---|
| 1, C1 | | C1 | | **1** |
| 1, C2 | | C2 | | |
| 2, C1 | | | | |

**Sizes.** R has m rows and S has n. Then R × S has mn. A natural join has 0 to mn. If the join column is the key of S and a non-null foreign key in R, the join has exactly **m** rows. If there is no common column, a natural join becomes a cross product.

### Relational calculus

- **Tuple calculus:** variables stand for rows. {t.name : STUDENT(t) ∧ t.marks > 60}
- **Domain calculus:** variables stand for values. {n : ∃r ∃m (STUDENT(r, n, m) ∧ m > 60)}

*Safe* expressions give finite answers. {t : ¬STUDENT(t)} is unsafe. Relational algebra and safe calculus have **equal power** (Codd's theorem). Neither can find *all* ancestors at any depth; SQL needs recursion for this.

### Codd's rules

There are 13 rules, numbered 0 to 12. The ones usually asked:

| Rule | Says |
|---|---|
| 0 Foundation | Manage data entirely by relational means |
| 1 Information | All data as values in tables |
| 2 Guaranteed access | Table name + primary key + column name finds any value |
| 3 NULLs | Systematic treatment of missing values |
| 4 Catalogue | The description of the database is also in tables |
| 6 View updating | Views that can be updated in theory should be updatable |
| 8, 9 | Physical, logical data independence |
| 11 | Distribution independence |
| 12 Non-subversion | A low-level language must not bypass the rules |

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. An M:N relationship joins two strong entities. How many tables are needed at least?
2. R(A, B, C, D, E) has the only candidate key AB. How many super keys are there?
3. Which operation can break only referential integrity?

<details>
<summary>Show answers</summary>

1. **3**.
2. **8**. 2³.
3. **Delete**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Natural join size.* R(A, B) has 40 rows and S(B, C) has 12 rows. B is the primary key of S, and a non-null foreign key in R. How many rows does the natural join have?

- (A) 52
- (B) 40
- (C) 480
- (D) 12

<details><summary>Show answer</summary>

**(B)** 40

Each row of R finds exactly one partner in S, so the join has as many rows as R.

</details>

**Q2.** *Outer join.* Table X has keys 1, 2, 3, 4. Table Y has keys 3, 4, 5. How many rows has the full outer join on the key?

- (A) 2
- (B) 12
- (C) 7
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

Two keys match (3, 4). Add the lonely rows 1, 2 from X and 5 from Y: 2 + 2 + 1 = 5.

</details>

**Q3.** *Tables from an ER diagram.* Two entity sets E and F are linked by a many-to-many relationship that has one attribute. What is the smallest number of tables?

- (A) 1
- (B) 4
- (C) 3
- (D) 2

<details><summary>Show answer</summary>

**(C)** 3

One table for E, one for F and one for the relationship, which holds both keys and its attribute.

</details>

**Q4.** *Keys.* Which statements are true?

- **A.** Every candidate key is a superkey
- **B.** Every superkey is a candidate key
- **C.** A table can have several candidate keys
- **D.** A primary key may contain a null value

Options:

- (A) A and D only
- (B) C and D only
- (C) A and C only
- (D) B and C only

<details><summary>Show answer</summary>

**(C)** A and C only

A candidate key is a smallest superkey. One candidate key becomes the primary key, which can never be null.

</details>

**Q5.** *Attributes.* Match each kind of attribute with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | Composite | **I** | Languages a person speaks |
| **B** | Multivalued | **II** | Full name: first and last |
| **C** | Derived | **III** | Years of service, from the joining date |
| **D** | Key | **IV** | Employee number |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-I, B-IV, C-III, D-II
- (C) A-IV, B-II, C-III, D-I
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-III, D-IV

Derived values are worked out, so they are usually not stored.

</details>

**Q6.** *Algebra signs.* Match each operation with its result.

| | List I | | List II |
|---|---|---|---|
| **A** | Selection σ | **I** | Some of the rows |
| **B** | Projection π | **II** | Same rows, new names |
| **C** | Division ÷ | **III** | Some of the columns |
| **D** | Renaming ρ | **IV** | Rows linked with **every** row of another table |

Options:

- (A) A-II, B-III, C-I, D-IV
- (B) A-I, B-III, C-IV, D-II
- (C) A-III, B-II, C-IV, D-I
- (D) A-II, B-I, C-IV, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-III, C-IV, D-II

Division answers questions with the word "every", such as students who took every course.

</details>

**Q7.** *Division.* Took = {(s1, c1), (s1, c2), (s2, c1), (s3, c1), (s3, c2), (s3, c3)}. Need = {c1, c2}. What is Took ÷ Need?

- (A) {s1}
- (B) {s3}
- (C) {s1, s2, s3}
- (D) {s1, s3}

<details><summary>Show answer</summary>

**(D)** {s1, s3}

s1 has both c1 and c2. s3 has both and one more, which is fine. s2 misses c2.

</details>

**Q8.** *Foreign key.* Read the assertion and the reason, then choose.

- **Assertion A:** A foreign key can never hold a null value.
- **Reason R:** A foreign key value that is not null must exist in the table it refers to.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

A foreign key may be null unless NOT NULL is added. R states the rule correctly.

</details>

## Past papers

39 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 84, 85, 87, 89 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 71 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 17, 70 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 11, 65 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 31 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 96, 97, 98, 99, 100 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 61 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 14, 15, 50 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 13, 87 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 31, 32, 33, 34, 35, 89 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 62, 64, 68 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 67 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 21, 23 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 31, 32, 33, 35, 36, 39 |

### Official papers, 2016 to 2018

These have explained answers on this site.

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
