# Query processing and optimization

[Back to Unit 4 lessons](../unit-04.md) · [Detailed notes for this unit](../../paper-2/04-database-management-systems.md)

*How the database finds the fastest way to answer*

**In this lesson:** the basics; Steps of query processing; Heuristic optimisation, worked; Cost of selections and joins; External sorting; Indexes: dense, sparse and multilevel; Clustered and unclustered index cost; How many pointers fit in one index block?; Hash files that can grow.

**Exam weight:** 8 questions in 6 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## Steps of query processing

```mermaid
flowchart LR
  Q[SQL] --> P[Parser] --> A[Relational algebra] --> O[Optimiser] --> E[Execution plan] --> R[Result]
```

The optimiser uses facts from the catalogue: number of rows, number of blocks, number of different values, and which indexes exist.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q20.

## Heuristic optimisation, worked

Question: names of students in CS who take course C1.

**Slow:** Student × Enrols, then pick rows. With 1000 students and 5000 enrolments, that makes 5,000,000 pairs.

**Quick:** first pick CS students (say 100) and C1 enrolments (say 50), then join: 100 × 50 = 5000 comparisons at most.

Same answer, a thousand times less work.

## Cost of selections and joins

| Method | Blocks read |
|---|---|
| Linear search of b blocks | b (b/2 on average for a key) |
| Binary search on a sorted file | ⌈log₂ b⌉ |
| B+ tree of height h on a key | h + 1 |
| Block nested loop, 3 buffers | bR + bR × bS |
| Sorted merge join (already sorted) | bR + bS |
| Hash join | 3(bR + bS) |

**Worked example.** bR = 100, bS = 400: hash join 1500, against 40,100 for the nested loop.

## External sorting

A file larger than memory is sorted in parts. **Pass 0:** fill memory, sort, write a **run**. **Next passes:** merge several runs at a time.

**Worked example.** 108 blocks with 5 buffers. Pass 0: ⌈108/5⌉ = 22 runs. Then merge 4 at a time: 6, then 2, then 1. In total 4 passes, and 2 × 108 × 4 = **864** block transfers.

## Indexes: dense, sparse and multilevel

**Worked example.** A file has 30,000 records of 100 bytes and blocks of 1024 bytes. Records per block = 10, so 3000 blocks. An index entry is 15 bytes, so 68 fit in a block. A **sparse** primary index has 3000 entries = 45 blocks. Binary search: ⌈log₂ 45⌉ = 6, plus 1 for the data = **7** reads, against 12 without an index.

**Hash index:** instant for "equals", useless for "between". **B+ tree:** good for both.

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q50.

## Clustered and unclustered index cost

In a **clustered** index the rows lie in the same order as the index, so a range reads few blocks. In an **unclustered** one each row may lie in another block.

**Worked example.** Read 1000 matching rows, 50 rows to a block. Clustered: 1000/50 = 20 blocks. Unclustered: up to 1000 blocks. A full scan of a 400-block table would be cheaper than that.

**Index facts:** it is separate from the data file, can be made and dropped at any time, can enforce a unique key, speeds up reading and slows down writing.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q14; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q77.

## How many pointers fit in one index block?

**Worked example.** Block 1024 bytes, key 12, block pointer 8. A node with P pointers has P − 1 keys: 8P + 12(P − 1) ≤ 1024, so 20P ≤ 1036 and P = **51**.

**B+ tree leaf:** it holds pairs (key, record pointer) and one pointer to the next leaf. Example: Key 12, record pointer 8, next 8: 20 × n + 8 ≤ 1024: n = 50.

**Kinds of index:** primary (ordering key field), clustering (ordering **non-key** field), secondary (field that does not order the file).

**Binary search** in a sorted file of B blocks: log₂ B block reads.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q85; [December 2019](../../previous-papers/sessions/december-2019.md) Q38; [November 2021](../../previous-papers/sessions/november-2021.md) Q48, Q63, Q66.

## Hash files that can grow

Plain hashing uses a fixed number of buckets. When the file grows, chains of overflow blocks make it slow.

**Extendible hashing:** a **directory** uses the first (or last) few bits of the hash value. The number of bits is the **global depth**. When a bucket is full, only that bucket is split; sometimes the directory doubles.

**Worked example.** Global depth 2: the directory has 2² = 4 entries: 00, 01, 10, 11. If a full bucket needs a third bit, it grows to 8 entries.

**Linear hashing** needs no directory: it splits the buckets one after another, in a fixed order.

**Hashing or B+ tree?** Hashing is good for "key = 25". Only a tree helps with "key between 20 and 30".

---

[Previous: Transactions and concurrency](../unit-04/05-transactions-and-concurrency.md) · [Next: Enhanced data models](../unit-04/07-enhanced-data-models.md)
