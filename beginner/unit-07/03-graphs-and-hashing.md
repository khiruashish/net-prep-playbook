# Graphs and hashing

[Back to Unit 7 lessons](../unit-07.md) · [Detailed notes for this unit](../../paper-2/07-data-structures-algorithms.md)

*Networks of points, and finding data instantly from a computed address*

**In this lesson:** the basics; Adjacency matrix and list, worked; Hash functions; Collision methods, worked; Sets and union-find, worked; Universal hashing; Two facts about hashing and one about graphs.

**Exam weight:** 13 questions in 10 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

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

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q25.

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

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q66; [November 2021](../../previous-papers/sessions/november-2021.md) Q49; [September 2022](../../previous-papers/sessions/september-2022.md) Q57; [June 2023](../../previous-papers/sessions/june-2023.md) Q44; [December 2023](../../previous-papers/sessions/december-2023.md) Q26; [June 2025](../../previous-papers/sessions/june-2025.md) Q45; [June 2026](../../previous-papers/sessions/june-2026.md) Q95.

## Sets and union-find, worked

Start with {1}, {2}, {3}, {4}. Union(1, 2) and Union(3, 4) give two trees. Union(2, 4) joins the roots. Find(1) and Find(3) now give the same root, so they are in the same set.

Two tricks make it nearly constant time: **union by rank** (the shorter tree goes under the taller) and **path compression** (while finding, link every node straight to the root).

**Bit vector:** a set of small numbers as 0s and 1s; union is OR and intersection is AND.

## Universal hashing

If someone knows your hash function, they can choose keys that all collide. **Universal hashing** picks the function at random from a family where any two different keys collide with chance at most 1/m.

**Worked example.** n keys in m places: a given key meets on average (n − 1)/m others. If n ≤ m, that is **less than 1**.

**Perfect hashing:** no collisions at all for a fixed set of keys.

**Worked example.** Linear probing, h = k mod 7: insert 15, 8, 22, 3. 15 → 1. 8 → 1, taken → 2. 22 → 1, 2 taken → 3. 3 → 3, taken → **4**.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q24; [July 2018](../../previous-papers/july-2018-paper-2.md) Q23, Q70.

## Two facts about hashing and one about graphs

**Universal hashing:** choose the hash function by chance from a good family. With n keys in a table of size **n²**, the chance of any collision is **less than ½**.

**Adjacency matrix** = "sequential representation"; adjacency list = "linked representation".

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q28; [June 2025](../../previous-papers/sessions/june-2025.md) Q48.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q24: Expected collisions of one key under universal hashing, n ≤ m.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q23: Hashing mod 7 with linear probing. Where does 18 go?
- Q70: h = (7x + 3) mod 4, insert 1, 3, 8, 10.

---

[Previous: Trees](../unit-07/02-trees.md) · [Next: Performance analysis](../unit-07/04-performance-analysis.md)
