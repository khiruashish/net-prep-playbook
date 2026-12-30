# Query processing and optimization

[Unit 4: Database Management Systems](../04-database-management-systems.md)

*How the database finds the fastest way to answer*

**Exam weight:** 8 questions in 6 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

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

### Steps of query processing

```mermaid
flowchart LR
  Q[SQL] --> P[Parser] --> A[Relational algebra] --> O[Optimiser] --> E[Execution plan] --> R[Result]
```

The optimiser uses facts from the catalogue: number of rows, number of blocks, number of different values, and which indexes exist.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q20.

### Heuristic optimisation, worked

Question: names of students in CS who take course C1.

**Slow:** Student × Enrols, then pick rows. With 1000 students and 5000 enrolments, that makes 5,000,000 pairs.

**Quick:** first pick CS students (say 100) and C1 enrolments (say 50), then join: 100 × 50 = 5000 comparisons at most.

Same answer, a thousand times less work.

### Cost of selections and joins

| Method | Blocks read |
|---|---|
| Linear search of b blocks | b (b/2 on average for a key) |
| Binary search on a sorted file | ⌈log₂ b⌉ |
| B+ tree of height h on a key | h + 1 |
| Block nested loop, 3 buffers | bR + bR × bS |
| Sorted merge join (already sorted) | bR + bS |
| Hash join | 3(bR + bS) |

**Worked example.** bR = 100, bS = 400: hash join 1500, against 40,100 for the nested loop.

### External sorting

A file larger than memory is sorted in parts. **Pass 0:** fill memory, sort, write a **run**. **Next passes:** merge several runs at a time.

```mermaid
flowchart TD
  N0["Read as much as fits in memory"] --> N1
  N1["Sort it and write a run"] --> N2
  N2["Repeat for all data"] --> N3
  N3["Merge the runs"] --> N4
  N4["One sorted file"]
```

**Worked example.** 108 blocks with 5 buffers. Pass 0: ⌈108/5⌉ = 22 runs. Then merge 4 at a time: 6, then 2, then 1. In total 4 passes, and 2 × 108 × 4 = **864** block transfers.

### Indexes: dense, sparse and multilevel

**Worked example.** A file has 30,000 records of 100 bytes and blocks of 1024 bytes. Records per block = 10, so 3000 blocks. An index entry is 15 bytes, so 68 fit in a block. A **sparse** primary index has 3000 entries = 45 blocks. Binary search: ⌈log₂ 45⌉ = 6, plus 1 for the data = **7** reads, against 12 without an index.

```mermaid
flowchart LR
  R["Indexes"] --> N0["Dense: an entry for every key value"]
  R --> N1["Sparse: an entry for each block"]
  R --> N2["Multilevel: an index on the index"]
```

**Hash index:** instant for "equals", useless for "between". **B+ tree:** good for both.

**Asked in:** [December 2023](../../previous-papers/2023.md?id=december-2023) Q50.

### Clustered and unclustered index cost

In a **clustered** index the rows lie in the same order as the index, so a range reads few blocks. In an **unclustered** one each row may lie in another block.

**Worked example.** Read 1000 matching rows, 50 rows to a block. Clustered: 1000/50 = 20 blocks. Unclustered: up to 1000 blocks. A full scan of a 400-block table would be cheaper than that.

**Index facts:** it is separate from the data file, can be made and dropped at any time, can enforce a unique key, speeds up reading and slows down writing.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q14; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q77.

### How many pointers fit in one index block?

**Worked example.** Block 1024 bytes, key 12, block pointer 8. A node with P pointers has P − 1 keys: 8P + 12(P − 1) ≤ 1024, so 20P ≤ 1036 and P = **51**.

**B+ tree leaf:** it holds pairs (key, record pointer) and one pointer to the next leaf. Example: Key 12, record pointer 8, next 8: 20 × n + 8 ≤ 1024: n = 50.

**Kinds of index:** primary (ordering key field), clustering (ordering **non-key** field), secondary (field that does not order the file).

**Binary search** in a sorted file of B blocks: log₂ B block reads.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q85; [December 2019](../../previous-papers/2019.md?id=december-2019) Q38; [November 2021](../../previous-papers/2021.md?id=november-2021) Q48, Q63, Q66.

### Hash files that can grow

Plain hashing uses a fixed number of buckets. When the file grows, chains of overflow blocks make it slow.

**Extendible hashing:** a **directory** uses the first (or last) few bits of the hash value. The number of bits is the **global depth**. When a bucket is full, only that bucket is split; sometimes the directory doubles.

**Worked example.** Global depth 2: the directory has 2² = 4 entries: 00, 01, 10, 11. If a full bucket needs a third bit, it grows to 8 entries.

**Linear hashing** needs no directory: it splits the buckets one after another, in a fixed order.

**Hashing or B+ tree?** Hashing is good for "key = 25". Only a tree helps with "key between 20 and 30".

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Files and blocks

A disk is read in **blocks**. The cost of a query is mostly the number of blocks read.

**Blocking factor** = ⌊block size ÷ record size⌋. For 30,000 records of 100 bytes in 1,024-byte blocks: 10 per block, so **3,000 blocks**. A binary search on the sorted file reads ⌈log₂ 3000⌉ = **12** blocks.

### Indexes

**Start here.** An index is like the one at the back of a book: a small sorted list that points to the page.

| Index | Data file sorted on this field? | Field is a key? | Entries |
|---|---|---|---|
| Primary | Yes | Yes | One per block (*sparse*) |
| Clustering | Yes | No | One per distinct value |
| Secondary | No | Either | One per record for a key (*dense*) |

A table has at most **one** primary or clustering index, but many secondary ones.

**Worked example.** The file above, key 9 bytes, pointer 6 bytes. An index entry is 15 bytes, so 68 fit in one block. The primary index has 3,000 entries = 45 blocks. A search reads ⌈log₂ 45⌉ + 1 = 6 + 1 = **7** blocks in place of 12.

**Multilevel index:** an index on the index. 45 blocks need one block above them, so a search reads 1 + 1 + 1 = **3** blocks. The B+ tree is a multilevel index that stays balanced; see [Trees](../unit-07/02-trees.md).

**Hash index:** best for `=`, useless for ranges.

- *Extendible hashing:* a directory that doubles. A bucket splits when full; the directory doubles only if local depth = global depth.
- *Linear hashing:* buckets split one after another; no directory.

**Bitmap index:** good for columns with few values, in warehouses.

### From SQL to result

```mermaid
flowchart LR
  A[SQL] --> B[Parse and check]
  B --> C[Relational algebra tree]
  C --> D[Optimiser]
  S[(Statistics)] --> D
  D --> E[Plan]
  E --> F[Execute]
```

### Heuristic optimisation

**Start here.** Make tables small as early as possible.

1. Do **selections** first (push σ down).
2. Then **projections**.
3. Change σ with × into a **join**.
4. Join the smallest results first.

*Example.* Names of employees in the IT department who earn over 50:

```mermaid
flowchart BT
  E[(EMP)] --> S1["σ salary > 50"]
  D[(DEPT)] --> S2["σ title = 'IT'"]
  S1 --> J["⋈ dept = id"]
  S2 --> J
  J --> P["π name"]
```

If EMP has 10,000 rows and DEPT 50, the cross product alone has 500,000 rows. After pushing the selections, the join handles only a few.

**Useful equalities:** σ_{a ∧ b}(R) = σ_a(σ_b(R)); σ can move through a join to the table that owns the column; joins are commutative and associative.

### Join algorithms

R has bᵣ blocks and nᵣ rows; S has bₛ blocks; R is the outer table.

| Algorithm | Block reads | Good when |
|---|---|---|
| Nested loop (row by row) | nᵣ × bₛ + bᵣ | Tiny tables |
| Block nested loop | bᵣ × bₛ + bᵣ | Little memory |
| Same with M buffers | ⌈bᵣ/(M − 2)⌉ × bₛ + bᵣ | More memory |
| Indexed nested loop | bᵣ + nᵣ × (index search) | Few outer rows, index on S |
| Sort-merge | bᵣ + bₛ, plus sorting | Already sorted |
| Hash join | 3(bᵣ + bₛ) | Large tables, `=` condition |

**Worked example.** bᵣ = 100, bₛ = 400, nᵣ = 5,000.

- Row by row, R outside: 5000 × 400 + 100 = 2,000,100.
- Block by block, R outside: 100 × 400 + 100 = **40,100**. With S outside: 400 × 100 + 400 = 40,400.
- Hash join: 3 × 500 = **1,500**.

So the **smaller** table should be the outer one in a block nested loop.

**External merge sort.** With b blocks and M buffers: ⌈b/M⌉ sorted runs, then ⌈log_{M−1}(runs)⌉ merge passes. For b = 1,000 and M = 11: 91 runs and 2 merge passes. Each pass reads and writes everything.

### Cost-based optimisation

The optimiser estimates sizes from statistics. If column A has V(A, R) different values, `A = x` is expected to return n/V rows. A join on A is about nᵣ·nₛ/max(V(A, R), V(A, S)).

**Expert note.** n tables have (2(n − 1))!/(n − 1)! join orders: 12 for 3 tables and 1,680 for 5. So optimisers use dynamic programming, and often only *left-deep* trees, which can be pipelined.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. How many clustering indexes can a table have?
2. 8,192-byte blocks, 200-byte records, 100,000 records with no record split. How many blocks?
3. Which index supports `BETWEEN`: hash or B+ tree?
4. bᵣ = 50, bₛ = 80. What is the best block nested loop cost?

<details>
<summary>Show answers</summary>

1. **One**.
2. **2,500**. 40 per block.
3. **B+ tree**.
4. **4,050**. 50 × 80 + 50.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Query processing.* Put the steps in order.

- **A.** Choose a cheap plan
- **B.** Turn it into relational algebra
- **C.** Run the plan
- **D.** Parse and check the query

Options:

- (A) C, B, A, D
- (B) A, B, C, D
- (C) D, B, A, C
- (D) D, A, B, C

<details><summary>Show answer</summary>

**(C)** D, B, A, C

The third step is the work of the optimiser.

</details>

**Q2.** *Heuristic.* Which rule usually makes a query quicker?

- (A) Join the largest tables first
- (B) Do Cartesian products first
- (C) Do projections last
- (D) Do selections as early as possible

<details><summary>Show answer</summary>

**(D)** Do selections as early as possible

Early selection makes all later steps smaller.

</details>

**Q3.** *Nested loops.* Table R has 40 blocks and S has 300 blocks. Block nested loops use one block for each. How many block reads are needed at least?

- (A) 12,300
- (B) 12,040
- (C) 12,000
- (D) 340

<details><summary>Show answer</summary>

**(B)** 12,040

Smaller table outside: 40 + 40 × 300 = 12,040.

</details>

**Q4.** *Dense and sparse.* Read the assertion and the reason, then choose.

- **Assertion A:** A sparse index can be used only if the file is ordered by the key.
- **Reason R:** A sparse index has one entry for each block and not for each row.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

The rows between two entries can be found only if they lie in order.

</details>

## Past papers

8 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 77 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 50 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 14 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 48, 63, 66 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 20 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 85 |
