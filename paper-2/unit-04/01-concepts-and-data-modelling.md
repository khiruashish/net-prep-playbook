# Database concepts and data modelling

[Back to Unit 4](../04-database-management-systems.md)

**Syllabus covered:** data models, schemas and instances; three-schema architecture; data independence; languages and interfaces; centralised and client/server architectures; ER diagram; relational model; constraints and violations; relational algebra and calculus; Codd's rules.

## Why a DBMS?

**Start here.** Imagine a college where fees, library and exams each keep their own file of students. An address changes in one file and not in the others. A *database management system* keeps one shared copy, with rules, security and recovery.

| Term | Meaning | Like |
|---|---|---|
| Data model | The way we describe data | Drawing style |
| Schema | The design | Java class |
| Instance | The data now | Objects in memory |

**Models over time:** hierarchical (tree) → network (graph) → relational (tables) → object and object-relational → NoSQL.

## Three-schema architecture

```mermaid
flowchart TD
  U1[Student view] --> C[Conceptual: all tables and rules]
  U2[Accounts view] --> C
  C --> I[Internal: files, indexes, blocks]
  I --> D[(Disk)]
```

| Independence | You can change | Without changing | Difficulty |
|---|---|---|---|
| Physical | Files, indexes | The conceptual schema | Easier |
| Logical | Tables, columns | The user views and programs | Harder |

**Languages:** DDL defines, DML works with data. A *procedural* language says **how** (relational algebra). A *declarative* one says **what** (SQL, calculus).

**Architectures:** centralised; two-tier (client ↔ database); three-tier (client ↔ application server ↔ database). A Spring Boot application with a browser and a database is three-tier.

## Entity-relationship model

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

### ER to tables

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

## Relational model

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

## Relational algebra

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

## Relational calculus

- **Tuple calculus:** variables stand for rows. {t.name : STUDENT(t) ∧ t.marks > 60}
- **Domain calculus:** variables stand for values. {n : ∃r ∃m (STUDENT(r, n, m) ∧ m > 60)}

*Safe* expressions give finite answers. {t : ¬STUDENT(t)} is unsafe. Relational algebra and safe calculus have **equal power** (Codd's theorem). Neither can find *all* ancestors at any depth; SQL needs recursion for this.

## Codd's rules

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

## Check yourself

1. An M:N relationship joins two strong entities. How many tables are needed at least?
2. R(A, B, C, D, E) has the only candidate key AB. How many super keys are there?
3. Which operation can break only referential integrity?
4. Which independence protects programs when a new index is added?

<details>
<summary>Show answers</summary>

1. **3**.
2. **8**. 2³.
3. **Delete**.
4. **Physical**.

</details>
