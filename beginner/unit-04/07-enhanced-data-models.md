# Enhanced data models

[Back to Unit 4 lessons](../unit-04.md) · [Detailed notes for this unit](../../paper-2/04-database-management-systems.md)

*Time-based, multimedia, deductive, XML, mobile, geographic and distributed databases*

**In this lesson:** the basics; Object and object-relational databases; Temporal data, worked; Multimedia and spatial data; Deductive databases and Datalog; XML and internet databases; Mobile and genome databases; Distributed databases in detail.

**Exam weight:** 0 questions in 0 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## Object and object-relational databases

A **relational** table holds simple values. An **object database** stores whole objects with methods, inheritance and an **object identity (OID)** that never changes. An **object-relational** database (PostgreSQL, Oracle) keeps tables but adds user-defined types, arrays, nested tables and inheritance.

## Temporal data, worked

| name | salary | valid from | valid to |
|---|---|---|---|
| Asha | 40000 | 2024-01-01 | 2025-03-31 |
| Asha | 50000 | 2025-04-01 | now |

"What was Asha's salary in June 2024?" is easy: 40000. If the April rise was typed in on 10 April, the **valid time** is 1 April and the **transaction time** is 10 April. A **bitemporal** table keeps both.

## Multimedia and spatial data

Pictures are searched by colour, texture and shape (**content-based retrieval**) or by tags. They need much space, so they are compressed.

**GIS** stores maps as **vector** (points, lines, areas) or **raster** (a grid of cells, such as satellite pictures). Spatial questions: range ("inside this area"), nearest neighbour, and overlay (put two maps on top of each other). Indexes: **R-tree** and **quadtree**.

## Deductive databases and Datalog

Facts are stored and rules add new facts, even through repetition.

```text
parent(ram, sita).  parent(sita, gita).
ancestor(X, Y) :- parent(X, Y).
ancestor(X, Y) :- parent(X, Z), ancestor(Z, Y).
```

Ask ancestor(ram, gita): yes. Plain relational algebra cannot do this for any depth, because it has no recursion.

## XML and internet databases

**Structured** data has a fixed plan (tables). **Semi-structured** data has tags but may vary (XML, JSON). **Unstructured** data has none (text, video).

**XPath** picks parts: /class/student[marks > 80]/name. **XQuery** asks full questions with FLWOR: for, let, where, order by, return.

## Mobile and genome databases

**Mobile databases** face weak signals, low battery and moving users. They keep a local copy, work offline and synchronise later. **Broadcast disks** send popular data to everyone repeatedly.

**Genome databases** hold very long sequences of the letters A, C, G and T. The data is huge, changes format often and needs approximate matching ("find something similar"). GenBank is a well-known one.

## Distributed databases in detail

**Horizontal fragment:** chosen rows. **Vertical fragment:** chosen columns plus the key. **Mixed:** both. A good split is **complete** (nothing lost), **can be rebuilt** and is **disjoint** (no repeats, except keys).

**Semijoin** saves sending: send only the joining column first, and return only the rows that match.

**Worked example.** S has 10,000 rows of 100 bytes, but only 500 match. Sending all costs 1,000,000 bytes. With a semijoin you send 1000 keys of 4 bytes and get back 500 rows: 4000 + 50,000 = 54,000 bytes.

**Homogeneous:** all sites run the same DBMS. **Heterogeneous (federated):** different ones.

```mermaid
sequenceDiagram
  Coordinator->>Sites: Prepare?
  Sites->>Coordinator: Yes / No
  Coordinator->>Sites: Commit (only if all said yes)
  Sites->>Coordinator: Done
```

---

[Previous: Query processing and optimization](../unit-04/06-query-processing-and-optimization.md) · [Next: Data warehousing and mining](../unit-04/08-data-warehousing-and-mining.md)
