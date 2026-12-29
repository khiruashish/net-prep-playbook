# Big data and NoSQL

[Back to Unit 4 lessons](../unit-04.md) · [Detailed notes for this unit](../../paper-2/04-database-management-systems.md)

*Data too large for ordinary databases: Hadoop, MapReduce, CAP, key-value, document and graph stores*

**In this lesson:** the basics; Characteristics and types of big data; HDFS in detail; MapReduce, worked; NoSQL types with examples; Querying, indexing and scaling NoSQL; CAP theorem with an example; Tools around Hadoop; More names to match.

**Exam weight:** 8 questions in 7 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## Characteristics and types of big data

| V | Question it answers | Example |
|---|---|---|
| Volume | How much? | Billions of records |
| Velocity | How fast? | Live payments |
| Variety | How many forms? | Tables, photos, voice |
| Veracity | Can we trust it? | Fake reviews |
| Value | Is it useful? | Better decisions |

**Batch processing** works on stored data later (Hadoop). **Stream processing** works as data arrives (Spark Streaming, Flink).

**Layers of a big data system:** sources → collection → storage → processing → analysis → display.

## HDFS in detail

```mermaid
flowchart TD
  C[Client] -->|Where are the blocks?| N[NameNode: list of blocks]
  C -->|Read or write| D1[DataNode 1]
  C --> D2[DataNode 2]
  C --> D3[DataNode 3]
```

**Worked example.** A 500 MB file with 128 MB blocks: 4 blocks (the last holds 116 MB). With 3 copies it uses 1500 MB of disk.

Files are written once and read many times. Each DataNode sends a **heartbeat**; if it stops, its blocks are copied elsewhere. The **secondary NameNode** joins logs; it is not a live backup.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q76.

## MapReduce, worked

Find the highest temperature for each city from (Delhi, 30), (Pune, 28), (Delhi, 35), (Pune, 31).

1. **Map:** send out (city, temperature).
2. **Shuffle and sort:** Delhi [30, 35], Pune [28, 31].
3. **Reduce:** Delhi 35, Pune 31.

A **combiner** is a small reduce on each machine, to send less. It is safe for max and sum but not for a plain average. **Spark** keeps data in memory, so repeated work is much quicker than with MapReduce.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q74.

## NoSQL types with examples

| Type | Looks like | Good for | Product |
|---|---|---|---|
| Key-value | "cart:42" → list | Sessions, cache | Redis, DynamoDB |
| Document | A JSON document | Catalogues, profiles | MongoDB, CouchDB |
| Column-family | Row key → many columns | Logs, time data | Cassandra, HBase |
| Graph | Dots and links | Friends, fraud | Neo4j |

```text
{ "_id": 7, "name": "Asha", "phones": ["98...", "80..."] }
```

Another document in the same collection may have different fields.

## Querying, indexing and scaling NoSQL

MongoDB: db.students.find({marks: {$gt: 80}}). Cassandra uses CQL, which looks like SQL but has no joins. Data is arranged for the questions you will ask, so the same fact may be stored twice.

**Sharding** splits data by a **shard key**. **Consistent hashing** places data on a ring, so adding a machine moves only a small part. **Indexes** work as in SQL: quicker reads, slower writes.

**In the cloud** these are offered as ready services: DynamoDB, Bigtable, Cosmos DB.

## CAP theorem with an example

Two machines hold copies of your balance, and the link between them breaks. A withdrawal arrives at one.

- **Choose consistency (CP):** refuse until the link returns. Example: HBase.
- **Choose availability (AP):** accept now and agree later. Example: Cassandra.

**Eventual consistency:** if nothing new is written, all copies become equal after some time. Likes on a post can wait; a bank balance usually cannot.

## Tools around Hadoop

| Tool | Job |
|---|---|
| Hive | SQL-like questions |
| Pig | Data-flow scripts |
| HBase | Column store on HDFS |
| Sqoop | Moves data between SQL databases and Hadoop |
| Flume | Collects logs |
| ZooKeeper | Keeps machines in agreement |
| Oozie | Runs jobs in order |
| Mahout | Machine learning |

**Order in MapReduce:** split the input → map → shuffle and sort → reduce. **HDFS** has a master (NameNode, metadata) and workers (DataNodes, blocks).

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q80; [June 2019](../../previous-papers/sessions/june-2019.md) Q38; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q69; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q74, Q76.

## More names to match

| Name | What it is |
|---|---|
| Kafka | Message stream system, began at LinkedIn |
| Hive | Began at Facebook |
| Pig (language: Pig Latin) | Began at Yahoo |
| Memcached, Redis | Key-value stores |
| MongoDB, CouchDB | Document stores |
| Cassandra, HBase | Column stores |
| Neo4j, InfiniteGraph | Graph stores |

**Veracity** = can we trust the data? **Hadoop roles:** NameNode is the master, DataNodes are workers.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q13; [September 2022](../../previous-papers/sessions/september-2022.md) Q75; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q69; [December 2024](../../previous-papers/sessions/december-2024.md) Q61.

---

[Previous: Data warehousing and mining](../unit-04/08-data-warehousing-and-mining.md) · [Next: System software](../unit-05/01-system-software.md)
