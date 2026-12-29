# Object, distributed and other enhanced databases

[Back to Unit 4](../04-database-management-systems.md)

**Syllabus covered:** object and object-relational databases; temporal, multimedia, deductive, XML and internet, mobile, geographic and genome databases; distributed databases and client-server architectures.

## Why go beyond plain tables?

**Start here.** Rows and columns suit bank accounts. They suit maps, videos, family trees and changing history less well. Each model below adds what one kind of data needs.

## Object and object-relational

| | Object-oriented (OODB) | Object-relational (ORDB) |
|---|---|---|
| Base | Objects | Tables with extra types |
| Identity | OID, separate from values | Primary key; references possible |
| Language | OQL, or the programming language | SQL (from SQL:1999) |
| Adds | Persistence for objects | User-defined types, arrays, inheritance |

*Impedance mismatch:* objects and tables do not fit each other well. Hibernate is a bridge, not an object database.

## Temporal

**Start here.** "Where did Asha live on 1 March?" and "What did our database *say* on 1 March?" are two questions.

| Time | Meaning |
|---|---|
| Valid time | When the fact was true in the real world |
| Transaction time | When the database stored it |
| Bitemporal | Both |

| Name | City | Valid from | Valid to |
|---|---|---|---|
| Asha | Mysuru | 2020 | 2023 |
| Asha | Bengaluru | 2023 | now |

## Multimedia

Images, audio and video are large, and are searched by **content**: colour, shape, melody. Metadata and feature vectors are indexed. Playing video also needs a steady data rate.

## Deductive

Facts and **rules** in Datalog. The system *derives* new facts, also recursively, which plain relational algebra cannot do.

```text
ancestor(X, Y) :- parent(X, Y).
ancestor(X, Y) :- parent(X, Z), ancestor(Z, Y).
```

From parent(a, b) and parent(b, c) it derives **ancestor(a, c)**.

## XML and internet databases

XML is **semi-structured**: the data carries its own labels, and records may differ.

| | Purpose |
|---|---|
| DTD, XML Schema | Describe the allowed structure |
| XPath | Points to parts: `/library/book[price>300]/title` |
| XQuery | Full queries (FLWOR: for, let, where, order by, return) |

*Well-formed* = correct syntax. *Valid* = also follows its DTD or schema.

## Mobile

Problems: weak links, small battery, moving users. Answers: a local copy with later synchronisation, *broadcast* of popular data, and queries that depend on location.

## Geographic information systems

**Vector** data holds points, lines and polygons. **Raster** data holds a grid of cells, such as a satellite image. Spatial queries ask what is near, inside or crossing. The usual index is the **R-tree**, which groups nearby objects in rectangles.

## Genome data

The data is complex, very large and often revised; most users only read it; and the meaning of a field can change with new research. So flexible schemas and versions matter.

## Distributed databases

**Start here.** One logical database, stored on several sites. The user should not notice.

```mermaid
flowchart TD
  G[Global schema] --> F[Fragmentation schema]
  F --> A[Allocation schema]
  A --> L1[(Bengaluru)]
  A --> L2[(Delhi)]
  A --> L3[(Mumbai)]
```

| Fragmentation | Cuts | Rebuild with |
|---|---|---|
| Horizontal | Rows (σ) | Union |
| Vertical | Columns, each with the key (π) | Join |
| Mixed | Both | Both |

**Correct fragments** are *complete*, can be *reconstructed*, and are *disjoint* (apart from the key in vertical ones).

**Transparency:** location, fragmentation, replication. **Replication** makes reading fast and safe, but every write must reach all copies.

**Semijoin.** Send only the join column, filter the other table, then send back only the rows that match. It saves network traffic.

### Two-phase commit

```mermaid
sequenceDiagram
  participant C as Coordinator
  participant A as Site A
  participant B as Site B
  C->>A: Prepare
  C->>B: Prepare
  A->>C: Yes
  B->>C: Yes
  C->>A: Commit
  C->>B: Commit
```

If any site says No, all abort. **Weakness:** if the coordinator fails after the votes, the sites must wait (*blocking*). Three-phase commit reduces this but fails if the network splits. Microservices often use the *Saga* pattern instead.

| | Homogeneous | Heterogeneous (federated) |
|---|---|---|
| DBMS at the sites | Same | Different |

## Check yourself

1. A salary change for last month is entered today. Which two times differ?
2. How is a vertically fragmented table rebuilt?
3. An XML file has correct tags but breaks its DTD. What is it called?
4. Which index suits "find all hospitals within this rectangle"?

<details>
<summary>Show answers</summary>

1. **Valid time and transaction time**.
2. By a **join** on the key.
3. **Well-formed but not valid**.
4. **R-tree**.

</details>
