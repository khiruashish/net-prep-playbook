# Unit 4 from zero: Database Management Systems

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/04-database-management-systems.md)

## Database concepts and architecture

*A database is an organised store of facts: schemas, instances, three levels, data independence*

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

## Data modelling

*Planning tables: ER diagrams, relational model, keys, constraints, relational algebra and calculus*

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

## SQL

*The language for asking a database questions: create, insert, select, join, views, triggers, injection*

**SQL** is the language for talking to a relational database. It reads almost like English.

- Make a table: CREATE TABLE Student (id INT PRIMARY KEY, name VARCHAR(30), marks INT);
- Add: INSERT INTO Student VALUES (1, 'Asha', 82);
- Change: UPDATE Student SET marks = 85 WHERE id = 1;
- Remove: DELETE FROM Student WHERE id = 1;
- Ask: SELECT name FROM Student WHERE marks > 80;

**Order of working:** FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY. **WHERE** filters rows. **HAVING** filters groups.

**Totals:** COUNT, SUM, AVG, MIN, MAX.

**Worked example.** Departments with more than 10 students: SELECT dept, COUNT(\*) FROM Student GROUP BY dept HAVING COUNT(\*) > 10;

**Joins:** **inner** keeps only matches. **Left outer** keeps all left rows too. **Full outer** keeps everything.

**View:** a saved question that acts like a table. **Trigger:** an action that runs by itself when data changes. **Index:** speeds up search, slows down inserts a little. **Subquery:** a question inside a question.

**NULL** means unknown. Test it with IS NULL, never with = NULL.

**SQL injection:** an attacker types SQL into a form box to trick the database. Prevent it with **prepared statements**, which treat input only as data.

**Exam tip.** DELETE removes rows, TRUNCATE empties the table, DROP removes the table itself. COUNT(\*) counts all rows; COUNT(col) skips NULLs.

**Quick check.** Which clause filters after grouping?

<details>
<summary>Show the answer</summary>

HAVING.

</details>

## Normalisation

*Splitting tables to avoid repeated facts: functional dependency, 1NF to 5NF, BCNF*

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

## Transactions and concurrency

*Many users at once without mistakes: ACID, serializability, locks, recovery*

A **transaction** is a group of steps that must all happen or none. Sending ₹500: take from A, add to B. If the power fails in between, both must be undone.

**ACID:**

- **Atomicity:** all or nothing.
- **Consistency:** the rules stay true.
- **Isolation:** transactions do not disturb each other.
- **Durability:** once saved, it stays saved.

**Problems when many run together:** **lost update** (one overwrites the other), **dirty read** (reading unsaved data), **unrepeatable read** (the value changes between two reads), **phantom** (new rows appear).

A **schedule** is the order of steps. It is **serializable** if the result equals running them one by one. **Test:** draw an arrow from Ti to Tj when an earlier step of Ti conflicts with a later step of Tj. Steps conflict if they are in different transactions, use the same item, and at least one writes. **No loop means conflict-serializable.**

**Worked example.** Schedule: R1(A), W2(A), W1(A). R1 before W2 gives T1→T2. W2 before W1 gives T2→T1. There is a loop, so it is not conflict-serializable.

**Locks:** **shared** for reading, **exclusive** for writing. **Two-phase locking (2PL):** first only take locks, then only release them. It ensures serializability, but deadlock can still happen. **Timestamp ordering** uses arrival time and has no deadlock.

**Recovery:** a **log** is written before the data. After a crash, **redo** finished work and **undo** unfinished work. A **checkpoint** shortens this.

**Exam tip.** Strict 2PL holds write locks until the end, which prevents cascading rollbacks.

**Quick check.** Which ACID property covers a crash after "payment successful"?

<details>
<summary>Show the answer</summary>

Durability.

</details>

## Query processing and optimization

*How the database finds the fastest way to answer*

The same question can be answered in many ways. **Query processing** finds and runs a good one, like a map app choosing a route.

**Steps:** check and parse the SQL, change it to relational algebra, find the cheapest plan (**optimization**), run it.

**Simple rules that save work (heuristics):**

- Pick rows (σ) as early as possible, so fewer rows move on.
- Pick columns (π) early too.
- Replace × followed by a condition with a join.
- Do the smallest join first.

**Cost-based optimization** estimates disk reads using table sizes and counts, because the disk is the slow part.

**Join methods:**

- **Nested loop:** for each row of one table, scan the other.
- **Block nested loop:** the same, but block by block.
- **Sort-merge:** sort both, then walk together.
- **Hash join:** put matching keys in the same bucket.

**Worked example.** Tables R of 100 blocks and S of 400 blocks. Block nested loop with 3 buffer pages and R outside: 100 + 100 × 400 = 40,100 reads. With S outside: 400 + 400 × 100 = 40,400. The smaller table should be outside.

**Indexes** help find rows quickly. A **primary index** is on the ordering key, a **clustering index** on an ordering non-key, and a **secondary index** on anything else. **B+ trees** keep all data pointers in the leaves, which are linked, so range searches are fast.

**Exam tip.** A **dense** index has an entry for every search value. A **sparse** index has one per block and needs sorted data.

**Quick check.** Why push selections down the query tree?

<details>
<summary>Show the answer</summary>

To make the intermediate results smaller, so later steps cost less.

</details>

## Enhanced data models

*Time-based, multimedia, deductive, XML, mobile, geographic and distributed databases*

Some data does not fit simple tables. These models extend the database.

- **Temporal:** keeps history. **Valid time** is when the fact was true in life. **Transaction time** is when it was entered.
- **Multimedia:** pictures, sound and video. Search by content, such as "find similar photos".
- **Spatial / geographic (GIS):** maps, points and areas. "Find hospitals within 5 km." Uses the **R-tree** index.
- **Deductive:** stores facts and rules, then works out new facts. Its language is **Datalog**.
- **Active:** reacts by itself using **event-condition-action** rules, as in triggers.
- **XML databases:** store tagged documents, and use **XPath** and **XQuery** to ask questions.
- **Mobile databases:** work while the connection comes and goes.
- **Object-oriented and object-relational:** store objects with inheritance.

**Distributed database:** one database kept in several cities.

- **Horizontal fragmentation:** split by rows (Mumbai customers in Mumbai). Rebuild with union.
- **Vertical fragmentation:** split by columns, keeping the key in each. Rebuild with join.
- **Replication:** keep copies, for speed and safety.
- **Transparency:** the user does not notice any of this.

**Two-phase commit (2PC):** the coordinator first asks "ready?". Only if all say yes does it say "commit".

**Worked example.** Deductive example: parent(Ram, Sita), parent(Sita, Gita). Rule: grandparent(X, Z) if parent(X, Y) and parent(Y, Z). The database works out grandparent(Ram, Gita).

**Exam tip.** In 2PC, if the coordinator fails after everyone votes yes, the others must wait. This is called **blocking**.

**Quick check.** Which fragmentation keeps the primary key in every part?

<details>
<summary>Show the answer</summary>

Vertical.

</details>

## Data warehousing and mining

*A big store for analysis, and finding patterns: OLAP, association rules, classification, clustering*

Daily systems (**OLTP**) handle many small updates, such as ticket booking. A **data warehouse** is a separate, large store of history used for analysis (**OLAP**).

A warehouse is **subject-oriented** (about sales or customers), **integrated** (one format), **time-variant** (keeps history) and **non-volatile** (loaded, rarely changed). **ETL** means extract, transform, load. A **data mart** is a small warehouse for one department.

**Star schema:** a central **fact table** (sales amounts) with **dimension tables** around it (time, place, product). **Snowflake schema:** the dimensions are normalised further.

**OLAP actions:** **roll-up** (day to month), **drill-down** (month to day), **slice** (fix one dimension), **dice** (choose ranges on several), **pivot** (turn the table).

**Data mining** finds hidden patterns:

- **Association rules:** "who buys bread also buys butter".
- **Classification:** put items into known groups (spam or not). Learns from labelled examples.
- **Clustering:** find groups with no labels. **k-means** is common.
- **Regression:** predict a number.

**Worked example.** 100 bills: 40 have bread, 30 have bread and butter. For bread → butter: **support** = 30/100 = 30%, **confidence** = 30/40 = 75%.

**Apriori rule:** if an item set is not frequent, no larger set containing it can be frequent.

**Exam tip.** Classification is supervised. Clustering is unsupervised.

**Quick check.** Moving from yearly to monthly sales is which OLAP action?

<details>
<summary>Show the answer</summary>

Drill-down.

</details>

## Big data and NoSQL

*Data too large for ordinary databases: Hadoop, MapReduce, CAP, key-value, document and graph stores*

**Big data** is too large, too fast or too mixed for ordinary databases. The usual description is **V words**: **volume** (size), **velocity** (speed), **variety** (tables, text, video), and often **veracity** (trust) and **value**.

**Hadoop** spreads the work over many cheap computers.

- **HDFS** stores files in large blocks (128 MB by default) and keeps 3 copies. The **NameNode** knows where the blocks are; the **DataNodes** hold them.
- **MapReduce** does the work. **Map** breaks it up, **shuffle** groups it, **reduce** adds it up.
- **YARN** shares out the computers. **Hive** gives SQL-like queries and **Pig** gives scripts.

**Worked example.** Word count of "tea milk tea": map gives (tea,1), (milk,1), (tea,1). Shuffle gives tea [1,1] and milk [1]. Reduce gives tea 2, milk 1.

**NoSQL** databases do not need fixed tables.

- **Key-value** (Redis): like a locker number and its contents.
- **Document** (MongoDB): each record is a flexible document.
- **Column-family** (Cassandra, HBase): suited to very large tables.
- **Graph** (Neo4j): for links, such as friends of friends.

**CAP theorem:** a distributed store cannot promise all three of **consistency** (everyone sees the latest), **availability** (always answers) and **partition tolerance** (works when the network splits). When the network splits, you must choose between consistency and availability.

**BASE** (basically available, soft state, eventually consistent) is the relaxed partner of ACID.

**Exam tip.** Sharding splits data across machines. Replication copies it.

**Quick check.** Which NoSQL type best fits a social network's friend links?

<details>
<summary>Show the answer</summary>

Graph.

</details>

[Previous unit](unit-03.md) · [Next unit](unit-05.md)
