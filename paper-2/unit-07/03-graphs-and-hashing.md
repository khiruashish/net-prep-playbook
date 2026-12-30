# Graphs and hashing

[Unit 7: Data Structures and Algorithms](../07-data-structures-algorithms.md)

*Networks of points, and finding data instantly from a computed address*

**Exam weight:** 13 questions in 10 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

**Storing a graph:**

- **Adjacency matrix:** a table of 0s and 1s. Fast check for one edge, but uses V² space. Good for many edges.
- **Adjacency list:** for each dot, a list of neighbours. Uses V + E space. Good for few edges.

**Hashing** finds data almost at once. A **hash function** turns a key into a position, as a coat-check number tells you the hook.

**Worked example.** h(k) = k mod 10. Key 57 goes to place 7. Key 87 also goes to 7. This is a **collision**.

**Fixing collisions:**

- **Chaining:** each place keeps a list.
- **Linear probing:** try the next place, and the next. It causes crowds, called **primary clustering**.
- **Quadratic probing:** jump 1, 4, 9 … places. It causes milder **secondary clustering**.
- **Double hashing:** use a second function for the jump.

**Worked example.** Table size 7, linear probing, insert 10, 17, 3. 10 mod 7 = 3. 17 mod 7 = 3, taken, so 4. 3 mod 7 = 3, taken, 4 taken, so 5.

**Load factor α** = items ÷ places. More than about 0.7 with probing makes it slow, so we make a bigger table (**rehash**).

**Hash functions:** division, mid-square, folding and multiplication. A prime table size usually spreads keys better.

**Disjoint sets (union-find):** quickly answers "are these two in the same group?". Used by Kruskal's algorithm.

**Exam tip.** Average search is O(1), worst case O(n), when all keys collide.

**Quick check.** 30 items in a table of 50 places. Load factor?

<details>
<summary>Show the answer</summary>

0.6.

</details>

**Asked in:** [December 2023](../../previous-papers/2023.md?id=december-2023) Q25.

### Adjacency matrix and list, worked

Edges: 1–2, 1–3, 2–3, 3–4.

| | 1 | 2 | 3 | 4 | List |
|---|---|---|---|---|---|
| **1** | 0 | 1 | 1 | 0 | 2, 3 |
| **2** | 1 | 0 | 1 | 0 | 1, 3 |
| **3** | 1 | 1 | 0 | 1 | 1, 2, 4 |
| **4** | 0 | 0 | 1 | 0 | 3 |

Multiply the matrix by itself k times, and the entry (i, j) counts the walks of length k from i to j.

### Hash functions

| Method | Example for key 1234, table 100 |
|---|---|
| Division | 1234 mod 97 = 70 |
| Mid-square | 1234² = 1522756; take the middle digits 27 |
| Folding | 12 + 34 = 46 |
| Multiplication | Multiply by a fraction and use the fractional part |

A good hash function is quick and spreads keys evenly.

### Universal hashing

If someone knows your hash function, they can choose keys that all collide. **Universal hashing** picks the function at random from a family where any two different keys collide with chance at most 1/m.

**Worked example.** n keys in m places: a given key meets on average (n − 1)/m others. If n ≤ m, that is **less than 1**.

**Perfect hashing:** no collisions at all for a fixed set of keys.

**Worked example.** Linear probing, h = k mod 7: insert 15, 8, 22, 3. 15 → 1. 8 → 1, taken → 2. 22 → 1, 2 taken → 3. 3 → 3, taken → **4**.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q24; [July 2018](../../previous-papers/july-2018-paper-2.md) Q23, Q70.

### Collision methods, worked

Table size 10, h(k) = k mod 10, insert 23, 43, 13, 27.

```mermaid
flowchart LR
  R["Collisions"] --> N0["Chaining: a list in each box"]
  R --> N1["Linear probing: next box"]
  R --> N2["Quadratic probing: 1, 4, 9 away"]
  R --> N3["Double hashing: a second function gives the step"]
```

| Method | Where they go |
|---|---|
| Chaining | Place 3 holds the list 23, 43, 13; place 7 holds 27 |
| Linear probing | 23 at 3, 43 at 4, 13 at 5, 27 at 7 |
| Quadratic probing | 23 at 3, 43 at 4 (3 + 1), 13 at 7 (3 + 4), 27 at 8 (7 + 1) |

**Double hashing:** place = (h₁ + i × h₂) mod size. h₂ must never be 0.

**Deleting with probing:** mark the place "deleted" and do not leave it empty, or later searches will stop too early.

**Worked example.** Expected probes in linear probing, load α: success ½(1 + 1/(1 − α)). For α = 0.5: 1.5. For α = 0.9: 5.5.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q66; [November 2021](../../previous-papers/2021.md?id=november-2021) Q49; [September 2022](../../previous-papers/2022.md?id=september-2022) Q57; [June 2023](../../previous-papers/2023.md?id=june-2023) Q44; [December 2023](../../previous-papers/2023.md?id=december-2023) Q26; [June 2025](../../previous-papers/2025.md?id=june-2025) Q45; [June 2026](../../previous-papers/2026.md?id=june-2026) Q95.

### Two facts about hashing and one about graphs

**Universal hashing:** choose the hash function by chance from a good family. With n keys in a table of size **n²**, the chance of any collision is **less than ½**.

**Adjacency matrix** = "sequential representation"; adjacency list = "linked representation".

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q28; [June 2025](../../previous-papers/2025.md?id=june-2025) Q48.

### Sets and union-find, worked

Start with {1}, {2}, {3}, {4}. Union(1, 2) and Union(3, 4) give two trees. Union(2, 4) joins the roots. Find(1) and Find(3) now give the same root, so they are in the same set.

Two tricks make it nearly constant time: **union by rank** (the shorter tree goes under the taller) and **path compression** (while finding, link every node straight to the root).

**Bit vector:** a set of small numbers as 0s and 1s; union is OR and intersection is AND.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Hashing

**Start here.** A cloakroom gives you a token number, and your coat is on that hook. A *hash function* turns a key into a position, so searching takes O(1) on average.

Two keys may get the same position: a **collision**. There are two families of answers.

```mermaid
flowchart TD
  C[Collision] --> S[Separate chaining: a list at each slot]
  C --> O[Open addressing: try other slots]
  O --> L["Linear: h + i"]
  O --> Q["Quadratic: h + i²"]
  O --> D["Double: h₁ + i × h₂"]
```

| Method | Weakness |
|---|---|
| Chaining | Extra pointers |
| Linear probing | *Primary clustering*: long runs grow longer |
| Quadratic probing | *Secondary clustering*: keys with the same h follow the same path; may miss free slots |
| Double hashing | h₂ must never be 0 and should have no common factor with m |

**Worked example.** m = 7, h(k) = k mod 7, linear probing. Insert 15, 22, 8, 3.

| Key | h | Slots tried | Placed at |
|---|---|---|---|
| 15 | 1 | 1 | 1 |
| 22 | 1 | 1, 2 | 2 |
| 8 | 1 | 1, 2, 3 | 3 |
| 3 | 3 | 3, 4 | 4 |

Key 3 was pushed away by keys with a *different* hash. That is primary clustering.

**Deletion in open addressing** must leave a "deleted" mark (tombstone). An empty slot would stop later searches too early.

**Load factor** α = keys ÷ slots. Expected probes with uniform hashing:

| Search | Open addressing | Chaining |
|---|---|---|
| Not found | 1/(1 − α) | 1 + α |
| Found | (1/α) ln(1/(1 − α)) | 1 + α/2 (about) |

At α = 0.5 an unsuccessful open-addressing search takes 2 probes; at 0.9 it takes 10. So tables are enlarged early. Java's `HashMap` resizes at 0.75.

**Good hash functions:** division (m prime, not near a power of 2), multiplication, folding, mid-square. **Universal hashing** picks the function at random, so no input is always bad.

### Data structures for sets

| Need | Structure | Cost |
|---|---|---|
| Small fixed universe | Bit vector: union is OR, intersection is AND | O(universe/word) |
| Membership only | Hash table | O(1) average |
| Ordered output | Balanced tree | O(log n) |
| Merge groups, ask "same group?" | **Disjoint sets** | almost O(1) |

**Disjoint sets (union-find).** Each group is a tree, and its root is the name of the group.

```mermaid
flowchart BT
  B((2)) --> A((1))
  C((3)) --> A
  D((4)) --> C
  F((6)) --> E((5))
```

- **Union by rank:** hang the shorter tree under the taller. Height ≤ log₂ n.
- **Path compression:** after a find, point each visited node at the root.
- Both together: O(α(n)) amortised, where α(n) ≤ 4 for any practical n.

### Storing a graph

| | Matrix | Adjacency list |
|---|---|---|
| Space | V² | V + E |
| Is there an edge u–v? | O(1) | O(degree) |
| Visit all neighbours | O(V) | O(degree) |
| Best for | Dense graphs | Sparse graphs |

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. A hash table has 20 slots and 16 keys. What is α, and the expected probes for an unsuccessful open-addressing search?

<details>
<summary>Show answers</summary>

1. **0.8 and 5**. 1/(1 − 0.8).

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Adjacency matrix.* An undirected graph has 100 vertices and 200 edges. How many entries has its adjacency matrix, and how many nodes have its adjacency lists?

- (A) 400 and 10,000
- (B) 10,000 and 400
- (C) 10,000 and 200
- (D) 200 and 400

<details><summary>Show answer</summary>

**(B)** 10,000 and 400

100 × 100, and each edge appears in two lists. Lists are better for thin graphs.

</details>

**Q2.** *Quadratic probing.* A table has 10 places, h(k) = k mod 10, and quadratic probing adds 1, 4, 9 … Keys 23, 43, 13 are inserted. Where does 13 go?

- (A) 5
- (B) 7
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(B)** 7

3 is taken by 23, 4 by 43. Then 3 + 4 = 7 is free.

</details>

**Q3.** *Load factor.* 30 keys are in a table with chaining and 12 places. What is the load factor?

- (A) 18
- (B) 42
- (C) 2.5
- (D) 0.4

<details><summary>Show answer</summary>

**(C)** 2.5

30/12. With chaining it may be larger than 1; with open addressing it may not.

</details>

**Q4.** *Union-find.* Which are true?

- **A.** Union by rank keeps the trees low
- **B.** Path compression makes later searches quicker
- **C.** Two items are in the same set if their depths are equal
- **D.** Kruskal's method uses it to find loops

Options:

- (A) A, B and D only
- (B) B, C and D only
- (C) A and D only
- (D) A and B only

<details><summary>Show answer</summary>

**(A)** A, B and D only

Two items are in the same set if they have the same **root**.

</details>

## Past papers

10 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 95 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 45, 48 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 25, 26 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 44 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 28 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 57 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 49 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 66 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q24: Expected collisions of one key under universal hashing, n ≤ m.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q23: Hashing mod 7 with linear probing. Where does 18 go?
- Q70: h = (7x + 3) mod 4, insert 1, 3, 8, 10.
