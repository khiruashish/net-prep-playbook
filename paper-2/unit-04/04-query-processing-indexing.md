# Files, indexes and query processing

[Back to Unit 4](../04-database-management-systems.md)

**Syllabus covered:** algorithms for query processing and optimisation, with the indexes that they use.

## Files and blocks

A disk is read in **blocks**. The cost of a query is mostly the number of blocks read.

**Blocking factor** = ⌊block size ÷ record size⌋. For 30,000 records of 100 bytes in 1,024-byte blocks: 10 per block, so **3,000 blocks**. A binary search on the sorted file reads ⌈log₂ 3000⌉ = **12** blocks.

## Indexes

**Start here.** An index is like the one at the back of a book: a small sorted list that points to the page.

| Index | Data file sorted on this field? | Field is a key? | Entries |
|---|---|---|---|
| Primary | Yes | Yes | One per block (*sparse*) |
| Clustering | Yes | No | One per distinct value |
| Secondary | No | Either | One per record for a key (*dense*) |

A table has at most **one** primary or clustering index, but many secondary ones.

**Worked example.** The file above, key 9 bytes, pointer 6 bytes. An index entry is 15 bytes, so 68 fit in one block. The primary index has 3,000 entries = 45 blocks. A search reads ⌈log₂ 45⌉ + 1 = 6 + 1 = **7** blocks in place of 12.

**Multilevel index:** an index on the index. 45 blocks need one block above them, so a search reads 1 + 1 + 1 = **3** blocks. The B+ tree is a multilevel index that stays balanced; see [Trees](../unit-07/02-trees-and-heaps.md).

**Hash index:** best for `=`, useless for ranges.

- *Extendible hashing:* a directory that doubles. A bucket splits when full; the directory doubles only if local depth = global depth.
- *Linear hashing:* buckets split one after another; no directory.

**Bitmap index:** good for columns with few values, in warehouses.

## From SQL to result

```mermaid
flowchart LR
  A[SQL] --> B[Parse and check]
  B --> C[Relational algebra tree]
  C --> D[Optimiser]
  S[(Statistics)] --> D
  D --> E[Plan]
  E --> F[Execute]
```

## Heuristic optimisation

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

## Join algorithms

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

## Cost-based optimisation

The optimiser estimates sizes from statistics. If column A has V(A, R) different values, `A = x` is expected to return n/V rows. A join on A is about nᵣ·nₛ/max(V(A, R), V(A, S)).

**Expert note.** n tables have (2(n − 1))!/(n − 1)! join orders: 12 for 3 tables and 1,680 for 5. So optimisers use dynamic programming, and often only *left-deep* trees, which can be pipelined.

## Check yourself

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
