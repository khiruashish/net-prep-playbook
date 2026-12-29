# Database concepts and architecture

[Back to Unit 4 lessons](../unit-04.md) · [Detailed notes for this unit](../../paper-2/04-database-management-systems.md)

*A database is an organised store of facts: schemas, instances, three levels, data independence*

**In this lesson:** the basics; Data models; Three-schema architecture, with an example; Database languages and interfaces; People who use a database; Centralised and client-server architecture; Phases of database design.

**Exam weight:** 11 questions in 8 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

A **database** is an organised store of related facts, like a well-kept register. A **DBMS** is the software that manages it, such as Oracle or MySQL.

**Why not ordinary files?** Files repeat the same facts, disagree with each other, are hard to search, and are unsafe when many people edit together. A DBMS solves these.

- **Schema:** the design (column names and types). It rarely changes.
- **Instance:** the data in it right now. It changes often.

**Three levels:**

- **External (view):** what one user sees. A student sees only their own marks.
- **Conceptual (logical):** all tables and their links.
- **Internal (physical):** how it is stored on disk.

**Data independence** means changing one level without disturbing the one above. **Physical:** change the storage, tables stay the same. **Logical:** change the tables, users' views stay the same. Logical is harder.

**Languages:** **DDL** defines tables, **DML** works with data, **DCL** gives permissions.

**DBA** is the person in charge: access, backup, speed.

**Architecture:** **2-tier** means app and database. **3-tier** adds a middle server, as in most websites.

**Worked example.** A bank adds an index to make searching faster. The app does not change. That is physical data independence.

**Exam tip.** Schema is like a class; an instance is like the values at one moment.

**Quick check.** Which level describes how data is stored on disk?

<details>
<summary>Show the answer</summary>

Internal (physical).

</details>

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q61; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q48.

## Data models

A **data model** is a way of describing data.

| Model | Data looks like | Example |
|---|---|---|
| Hierarchical | A tree, one parent each | Old IBM IMS |
| Network | A graph, many parents | CODASYL |
| Relational | Tables | MySQL, Oracle |
| Object-oriented | Objects | ObjectDB |
| ER (conceptual) | Entities and links | Used for planning |

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q44.

## Three-schema architecture, with an example

```mermaid
flowchart TD
  V1[External view: student portal] --> C[Conceptual: all tables]
  V2[External view: accounts office] --> C
  C --> I[Internal: files and indexes on disk]
```

The student sees marks, the accounts office sees fees, and neither sees how the disk stores them. A question asked in a view is **mapped** down to the disk, and the answer is mapped back up.

## Database languages and interfaces

| Language | Job | Commands |
|---|---|---|
| DDL | Define | CREATE, ALTER, DROP |
| DML | Work with data | SELECT, INSERT, UPDATE, DELETE |
| DCL | Permissions | GRANT, REVOKE |
| TCL | Transactions | COMMIT, ROLLBACK, SAVEPOINT |

**Procedural** DML says what and how. **Declarative** DML, such as SQL, says only what. Interfaces include menus, forms, natural language and commands typed by the DBA.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q37; [November 2021](../../previous-papers/sessions/november-2021.md) Q70; [December 2023](../../previous-papers/sessions/december-2023.md) Q13; [December 2024](../../previous-papers/sessions/december-2024.md) Q35.

## People who use a database

**DBA** manages it. **Designers** plan it. **Application programmers** write programs. **End users** may be casual, naive (using ready screens, like a bank clerk) or sophisticated (writing their own queries).

## Centralised and client-server architecture

- **Centralised:** everything on one computer; users have only screens.
- **Two-tier:** the client runs the program, the server the database. Joined by ODBC or JDBC.
- **Three-tier:** client → **application server** (rules) → database. Safer, and it handles many users.

**Inside a DBMS:** the query processor, transaction manager, buffer manager and storage manager. The **data dictionary (catalogue)** stores data about data (**metadata**).

## Phases of database design

```mermaid
flowchart LR
  A[Collect requirements] --> B[Conceptual design: ER diagram] --> C[Logical design: tables, normalise] --> D[Physical design: indexes, files] --> E[Security and application]
```

Conceptual design does not depend on any DBMS. Logical design depends on the **kind** (relational). Physical design depends on the product.

**In a hierarchical database (IMS)** the root record may be found by hashing, and the rest through the tree.

**If a DBMS leaves permission checks to the operating system,** control is coarse: the OS knows files, not rows or columns.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q63, Q68; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q67; [December 2024](../../previous-papers/sessions/december-2024.md) Q10; [June 2026](../../previous-papers/sessions/june-2026.md) Q90.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q63: In a hierarchical database, hashing locates what?

---

[Previous: 3-D graphics](../unit-03/09-3-d-graphics.md) · [Next: Data modelling](../unit-04/02-data-modelling.md)
