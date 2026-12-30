# Graphs and hashing

[Unit 7: Data Structures and Algorithms](../07-data-structures-algorithms.md)

*Networks of points, and finding data instantly from a computed address*

**Exam weight:** 13 questions in 10 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

In a cloakroom you get a number, and the coat hangs on that hook. Nobody searches. Hashing turns a key into such a hook number.

### Words you need first

| Word | Meaning |
|---|---|
| **Graph** | dots and lines |
| **Adjacency** | being neighbours |
| **Hash function** | turns a key into a place |
| **Collision** | two keys, one place |
| **Load factor** | keys divided by places |

### The whole picture

```mermaid
flowchart LR
K[Key 27] --> H[27 mod 10 = 7] --> P[Place 7]
```

### Data structure for sets

A set must answer: is x in it? Tools: bit vector (small range), hash table, balanced tree, union-find for separate groups.

**Example:** Union-find: "are these two cities already connected?"

**Advantages**

- **Bit vector:** union and intersection in one step per word
- **Union-find:** nearly constant time

**Disadvantages and limits**

- **Bit vector:** only for a small range

### Graphs in memory

Adjacency matrix: a table n × n. Adjacency list: for each dot, its neighbours.

**Advantages**

- **Matrix:** instant "is there an edge?"
- **List:** little space for few edges

**Disadvantages and limits**

- **Matrix:** always n² places
- **List:** slower check of one edge

### Hashing: the basics

Calculate the place from the key.

**Advantages**

- Search, insert, delete in O(1) on average

**Disadvantages and limits**

- Worst case O(n)
- No sorted order
- Needs free space

**Where it is used**

- Dictionaries, password checks, caches, symbol tables

### Hash functions: the basics

Division (k mod m), mid-square, folding. A good one is quick and spreads the keys evenly.

**Disadvantages and limits**

- A bad function puts everything into a few places

> **Common mistake:** For the division method, a prime number of places is a good choice.

### Collisions: chaining

Every place has a small list.

```mermaid
flowchart LR
P7[Place 7] --> A[27] --> B[37] --> C[47]
P3[Place 3] --> D[13]
```

**Advantages**

- Never full
- Easy delete

**Disadvantages and limits**

- Extra memory for links

### Collisions: open addressing

Look for another place in the table: linear, quadratic or double hashing.

**Example:** Table of 10: 27 at 7, then 37 goes to 8, then 47 to 9.

**Advantages**

- No links

**Disadvantages and limits**

- Clusters grow
- Deleting is tricky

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

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Hashing and collisions

A collision is when the place is already taken. Each method has its own way to find another place.

**1.** Insert 52, 33, 90, 11, 77 into a hash table of size 13 with h(k) = k mod 13 and linear probing. Where does each key go?

<details><summary>Show the working</summary>

- 52 mod 13 = 0
- 33 mod 13 = 7
- 90 mod 13 = 12
- 11 mod 13 = 11
- 77 mod 13 = 12 is taken, try 0, 1, placed at 1
- **0: 52, 1: 77, 7: 33, 11: 11, 12: 90**
- Load factor = 5 ÷ 13 = 0.38

</details>

**2.** Insert 27, 38, 25, 98, 87, 32 into a hash table of size 11 with h(k) = k mod 11 and double hashing, step = 5 − (k mod 5). Where does each key go?

<details><summary>Show the working</summary>

- 27 mod 11 = 5
- 38 mod 11 = 5 is taken, try 7, placed at 7
- 25 mod 11 = 3
- 98 mod 11 = 10
- 87 mod 11 = 10 is taken, try 2, placed at 2
- 32 mod 11 = 10 is taken, try 2, 5, 8, placed at 8
- **2: 87, 3: 25, 5: 27, 7: 38, 8: 32, 10: 98**
- Load factor = 6 ÷ 11 = 0.55

</details>

**3.** Insert 95, 65, 27, 49, 30, 25 into a hash table of size 13 with h(k) = k mod 13 and double hashing, step = 5 − (k mod 5). Where does each key go?

<details><summary>Show the working</summary>

- 95 mod 13 = 4
- 65 mod 13 = 0
- 27 mod 13 = 1
- 49 mod 13 = 10
- 30 mod 13 = 4 is taken, try 9, placed at 9
- 25 mod 13 = 12
- **0: 65, 1: 27, 4: 95, 9: 30, 10: 49, 12: 25**
- Load factor = 6 ÷ 13 = 0.46

</details>

**4.** Insert 49, 92, 12, 27, 23, 80 into a hash table of size 10 with h(k) = k mod 10 and linear probing. Where does each key go?

<details><summary>Show the working</summary>

- 49 mod 10 = 9
- 92 mod 10 = 2
- 12 mod 10 = 2 is taken, try 3, placed at 3
- 27 mod 10 = 7
- 23 mod 10 = 3 is taken, try 4, placed at 4
- 80 mod 10 = 0
- **0: 80, 2: 92, 3: 12, 4: 23, 7: 27, 9: 49**
- Load factor = 6 ÷ 10 = 0.6

</details>

**5.** Insert 53, 37, 65, 56, 75, 13 into a hash table of size 13 with h(k) = k mod 13 and double hashing, step = 5 − (k mod 5). Where does each key go?

<details><summary>Show the working</summary>

- 53 mod 13 = 1
- 37 mod 13 = 11
- 65 mod 13 = 0
- 56 mod 13 = 4
- 75 mod 13 = 10
- 13 mod 13 = 0 is taken, try 2, placed at 2
- **0: 65, 1: 53, 2: 13, 4: 56, 10: 75, 11: 37**
- Load factor = 6 ÷ 13 = 0.46

</details>

**6.** Insert 87, 89, 59, 30, 54, 49 into a hash table of size 11 with h(k) = k mod 11 and double hashing, step = 5 − (k mod 5). Where does each key go?

<details><summary>Show the working</summary>

- 87 mod 11 = 10
- 89 mod 11 = 1
- 59 mod 11 = 4
- 30 mod 11 = 8
- 54 mod 11 = 10 is taken, try 0, placed at 0
- 49 mod 11 = 5
- **0: 54, 1: 89, 4: 59, 5: 49, 8: 30, 10: 87**
- Load factor = 6 ÷ 11 = 0.55

</details>

**7.** Insert 70, 15, 90, 48, 65, 38 into a hash table of size 11 with h(k) = k mod 11 and double hashing, step = 5 − (k mod 5). Where does each key go?

<details><summary>Show the working</summary>

- 70 mod 11 = 4
- 15 mod 11 = 4 is taken, try 9, placed at 9
- 90 mod 11 = 2
- 48 mod 11 = 4 is taken, try 6, placed at 6
- 65 mod 11 = 10
- 38 mod 11 = 5
- **2: 90, 4: 70, 5: 38, 6: 48, 9: 15, 10: 65**
- Load factor = 6 ÷ 11 = 0.55

</details>

**8.** Insert 16, 51, 40, 75, 67 into a hash table of size 11 with h(k) = k mod 11 and chaining. Where does each key go?

<details><summary>Show the working</summary>

- 16 mod 11 = 5
- 51 mod 11 = 7
- 40 mod 11 = 7, chain 51 → 40
- 75 mod 11 = 9
- 67 mod 11 = 1
- **1: 67, 5: 16, 7: 51 → 40, 9: 75**
- Load factor = 5 ÷ 11 = 0.45

</details>

**9.** Insert 49, 28, 14, 55, 81 into a hash table of size 7 with h(k) = k mod 7 and quadratic probing, trying h + i². Where does each key go?

<details><summary>Show the working</summary>

- 49 mod 7 = 0
- 28 mod 7 = 0 is taken, try 1, placed at 1
- 14 mod 7 = 0 is taken, try 1, 4, placed at 4
- 55 mod 7 = 6
- 81 mod 7 = 4 is taken, try 5, placed at 5
- **0: 49, 1: 28, 4: 14, 5: 81, 6: 55**
- Load factor = 5 ÷ 7 = 0.71

</details>

**10.** Insert 48, 96, 88, 89, 46, 21 into a hash table of size 10 with h(k) = k mod 10 and chaining. Where does each key go?

<details><summary>Show the working</summary>

- 48 mod 10 = 8
- 96 mod 10 = 6
- 88 mod 10 = 8, chain 48 → 88
- 89 mod 10 = 9
- 46 mod 10 = 6, chain 96 → 46
- 21 mod 10 = 1
- **1: 21, 6: 96 → 46, 8: 48 → 88, 9: 89**
- Load factor = 6 ÷ 10 = 0.6

</details>

**11.** Insert 44, 10, 15, 51, 31 into a hash table of size 13 with h(k) = k mod 13 and quadratic probing, trying h + i². Where does each key go?

<details><summary>Show the working</summary>

- 44 mod 13 = 5
- 10 mod 13 = 10
- 15 mod 13 = 2
- 51 mod 13 = 12
- 31 mod 13 = 5 is taken, try 6, placed at 6
- **2: 15, 5: 44, 6: 31, 10: 10, 12: 51**
- Load factor = 5 ÷ 13 = 0.38

</details>

**12.** Insert 70, 77, 61, 83, 98 into a hash table of size 13 with h(k) = k mod 13 and double hashing, step = 5 − (k mod 5). Where does each key go?

<details><summary>Show the working</summary>

- 70 mod 13 = 5
- 77 mod 13 = 12
- 61 mod 13 = 9
- 83 mod 13 = 5 is taken, try 7, placed at 7
- 98 mod 13 = 7 is taken, try 9, 11, placed at 11
- **5: 70, 7: 83, 9: 61, 11: 98, 12: 77**
- Load factor = 5 ÷ 13 = 0.38

</details>

**13.** Insert 79, 52, 86, 60, 30, 49 into a hash table of size 13 with h(k) = k mod 13 and quadratic probing, trying h + i². Where does each key go?

<details><summary>Show the working</summary>

- 79 mod 13 = 1
- 52 mod 13 = 0
- 86 mod 13 = 8
- 60 mod 13 = 8 is taken, try 9, placed at 9
- 30 mod 13 = 4
- 49 mod 13 = 10
- **0: 52, 1: 79, 4: 30, 8: 86, 9: 60, 10: 49**
- Load factor = 6 ÷ 13 = 0.46

</details>

**14.** Insert 98, 48, 73, 51, 62 into a hash table of size 11 with h(k) = k mod 11 and double hashing, step = 5 − (k mod 5). Where does each key go?

<details><summary>Show the working</summary>

- 98 mod 11 = 10
- 48 mod 11 = 4
- 73 mod 11 = 7
- 51 mod 11 = 7 is taken, try 0, placed at 0
- 62 mod 11 = 7 is taken, try 10, 2, placed at 2
- **0: 51, 2: 62, 4: 48, 7: 73, 10: 98**
- Load factor = 5 ÷ 11 = 0.45

</details>

**15.** Insert 31, 19, 38, 53, 82, 80 into a hash table of size 7 with h(k) = k mod 7 and double hashing, step = 5 − (k mod 5). Where does each key go?

<details><summary>Show the working</summary>

- 31 mod 7 = 3
- 19 mod 7 = 5
- 38 mod 7 = 3 is taken, try 5, 0, placed at 0
- 53 mod 7 = 4
- 82 mod 7 = 5 is taken, try 1, placed at 1
- 80 mod 7 = 3 is taken, try 1, 6, placed at 6
- **0: 38, 1: 82, 3: 31, 4: 53, 5: 19, 6: 80**
- Load factor = 6 ÷ 7 = 0.86

</details>

**16.** Insert 60, 16, 94, 18, 28 into a hash table of size 10 with h(k) = k mod 10 and chaining. Where does each key go?

<details><summary>Show the working</summary>

- 60 mod 10 = 0
- 16 mod 10 = 6
- 94 mod 10 = 4
- 18 mod 10 = 8
- 28 mod 10 = 8, chain 18 → 28
- **0: 60, 4: 94, 6: 16, 8: 18 → 28**
- Load factor = 5 ÷ 10 = 0.5

</details>

**17.** Insert 74, 50, 63, 67, 96 into a hash table of size 7 with h(k) = k mod 7 and double hashing, step = 5 − (k mod 5). Where does each key go?

<details><summary>Show the working</summary>

- 74 mod 7 = 4
- 50 mod 7 = 1
- 63 mod 7 = 0
- 67 mod 7 = 4 is taken, try 0, 3, placed at 3
- 96 mod 7 = 5
- **0: 63, 1: 50, 3: 67, 4: 74, 5: 96**
- Load factor = 5 ÷ 7 = 0.71

</details>

**18.** Insert 38, 25, 63, 49, 99 into a hash table of size 13 with h(k) = k mod 13 and quadratic probing, trying h + i². Where does each key go?

<details><summary>Show the working</summary>

- 38 mod 13 = 12
- 25 mod 13 = 12 is taken, try 0, placed at 0
- 63 mod 13 = 11
- 49 mod 13 = 10
- 99 mod 13 = 8
- **0: 25, 8: 99, 10: 49, 11: 63, 12: 38**
- Load factor = 5 ÷ 13 = 0.38

</details>

**19.** Insert 48, 46, 51, 23, 32, 57 into a hash table of size 11 with h(k) = k mod 11 and double hashing, step = 5 − (k mod 5). Where does each key go?

<details><summary>Show the working</summary>

- 48 mod 11 = 4
- 46 mod 11 = 2
- 51 mod 11 = 7
- 23 mod 11 = 1
- 32 mod 11 = 10
- 57 mod 11 = 2 is taken, try 5, placed at 5
- **1: 23, 2: 46, 4: 48, 5: 57, 7: 51, 10: 32**
- Load factor = 6 ÷ 11 = 0.55

</details>

**20.** Insert 49, 20, 57, 98, 37, 77 into a hash table of size 10 with h(k) = k mod 10 and quadratic probing, trying h + i². Where does each key go?

<details><summary>Show the working</summary>

- 49 mod 10 = 9
- 20 mod 10 = 0
- 57 mod 10 = 7
- 98 mod 10 = 8
- 37 mod 10 = 7 is taken, try 8, 1, placed at 1
- 77 mod 10 = 7 is taken, try 8, 1, 6, placed at 6
- **0: 20, 1: 37, 6: 77, 7: 57, 8: 98, 9: 49**
- Load factor = 6 ÷ 10 = 0.6

</details>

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
