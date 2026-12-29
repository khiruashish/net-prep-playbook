# Graphs and hashing

[Back to Unit 7 lessons](../unit-07.md) · [Detailed notes for this unit](../../paper-2/07-data-structures-algorithms.md)

*Networks of points, and finding data instantly from a computed address*

**In this lesson:** the basics; Adjacency matrix and list, worked; Hash functions; Collision methods, worked; Sets and union-find, worked.

## The basics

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

## Adjacency matrix and list, worked

Edges: 1–2, 1–3, 2–3, 3–4.

| | 1 | 2 | 3 | 4 | List |
|---|---|---|---|---|---|
| **1** | 0 | 1 | 1 | 0 | 2, 3 |
| **2** | 1 | 0 | 1 | 0 | 1, 3 |
| **3** | 1 | 1 | 0 | 1 | 1, 2, 4 |
| **4** | 0 | 0 | 1 | 0 | 3 |

Multiply the matrix by itself k times, and the entry (i, j) counts the walks of length k from i to j.

## Hash functions

| Method | Example for key 1234, table 100 |
|---|---|
| Division | 1234 mod 97 = 70 |
| Mid-square | 1234² = 1522756; take the middle digits 27 |
| Folding | 12 + 34 = 46 |
| Multiplication | Multiply by a fraction and use the fractional part |

A good hash function is quick and spreads keys evenly.

## Collision methods, worked

Table size 10, h(k) = k mod 10, insert 23, 43, 13, 27.

| Method | Where they go |
|---|---|
| Chaining | Place 3 holds the list 23, 43, 13; place 7 holds 27 |
| Linear probing | 23 at 3, 43 at 4, 13 at 5, 27 at 7 |
| Quadratic probing | 23 at 3, 43 at 4 (3 + 1), 13 at 7 (3 + 4), 27 at 8 (7 + 1) |

**Double hashing:** place = (h₁ + i × h₂) mod size. h₂ must never be 0.

**Deleting with probing:** mark the place "deleted" and do not leave it empty, or later searches will stop too early.

**Worked example.** Expected probes in linear probing, load α: success ½(1 + 1/(1 − α)). For α = 0.5: 1.5. For α = 0.9: 5.5.

## Sets and union-find, worked

Start with {1}, {2}, {3}, {4}. Union(1, 2) and Union(3, 4) give two trees. Union(2, 4) joins the roots. Find(1) and Find(3) now give the same root, so they are in the same set.

Two tricks make it nearly constant time: **union by rank** (the shorter tree goes under the taller) and **path compression** (while finding, link every node straight to the root).

**Bit vector:** a set of small numbers as 0s and 1s; union is OR and intersection is AND.

---

[Previous: Trees](../unit-07/02-trees.md) · [Next: Performance analysis](../unit-07/04-performance-analysis.md)
