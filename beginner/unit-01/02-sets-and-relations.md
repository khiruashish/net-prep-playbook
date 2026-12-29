# Sets and relations

[Back to Unit 1 lessons](../unit-01.md) · [Detailed notes for this unit](../../paper-2/01-discrete-structures-optimization.md)

*Groups of things and links between them: equivalence relations, partial order, lattices*

**In this lesson:** the basics; Set operations and their laws; How to show a relation: matrix and graph; Closures; Equivalence classes; Partial order, Hasse diagram and lattice.

## The basics

A **set** is a collection of different things, like {tea, coffee, milk}. Order does not matter and repeats are ignored.

- **Union A ∪ B:** everything in either. **Intersection A ∩ B:** only what is in both. **Difference A − B:** in A but not in B.
- **Power set:** all possible subsets. A set of n items has 2ⁿ subsets, including the empty set.

A **relation** is a set of pairs that says who is linked to whom, such as "is a brother of".

- **Reflexive:** everyone is linked to themselves.
- **Symmetric:** if a is linked to b, then b is linked to a.
- **Antisymmetric:** a and b are linked both ways only when a = b.
- **Transitive:** if a links to b and b links to c, then a links to c.

Reflexive + symmetric + transitive is an **equivalence relation**, such as "has the same birthday as". It splits people into separate groups. Reflexive + antisymmetric + transitive is a **partial order**, such as ≤. A partial order in which every pair has a least upper bound and a greatest lower bound is a **lattice**.

A **function** gives each input exactly one output. **One-one:** no two inputs share an output. **Onto:** every possible output is used.

**Worked example.** A = {1, 2, 3}. How many relations are possible on A? There are 3 × 3 = 9 pairs. Each pair is in or out, so 2⁹ = 512.

**Exam tip.** On n items: relations 2^(n²), reflexive relations 2^(n²−n), symmetric relations 2^(n(n+1)/2).

**Quick check.** Is "is taller than" an equivalence relation?

<details>
<summary>Show the answer</summary>

No. It is not reflexive (nobody is taller than themselves) and not symmetric.

</details>

## Set operations and their laws

Take U = {1, …, 8}, A = {1, 2, 3, 4}, B = {3, 4, 5}.

- A ∪ B = {1, 2, 3, 4, 5}
- A ∩ B = {3, 4}
- A − B = {1, 2}
- A′ (everything not in A) = {5, 6, 7, 8}
- **Symmetric difference** A ⊕ B = {1, 2, 5}: in exactly one of them.

De Morgan also works for sets: (A ∪ B)′ = A′ ∩ B′. **Disjoint** sets share nothing. A **partition** cuts a set into pieces that do not overlap and leave nothing out.

**Cartesian product** A × B is every pair (a, b). If A has m items and B has n, it has m × n pairs.

## How to show a relation: matrix and graph

Let A = {1, 2, 3} and R = {(1,1), (1,2), (2,3)}. In a **matrix**, write 1 where the pair exists.

| | 1 | 2 | 3 |
|---|---|---|---|
| **1** | 1 | 1 | 0 |
| **2** | 0 | 0 | 1 |
| **3** | 0 | 0 | 0 |

In a **directed graph**, draw an arrow for each pair.

```mermaid
flowchart LR
  a((1)) --> a
  a --> b((2)) --> c((3))
```

**Read the property from the matrix:** reflexive means all 1s on the main diagonal. Symmetric means the matrix is a mirror image across the diagonal.

## Closures

A **closure** adds the fewest pairs needed to give a relation some property.

- **Reflexive closure:** add all (a, a).
- **Symmetric closure:** for every (a, b), add (b, a).
- **Transitive closure:** if there is a path from a to b, add (a, b). **Warshall's algorithm** finds it in O(n³).

**Worked example.** R = {(1,2), (2,3)} on {1, 2, 3}. Transitive closure: add (1,3). Reflexive closure: add (1,1), (2,2), (3,3).

## Equivalence classes

An equivalence relation puts items into boxes. Each box is an **equivalence class**. Everyone in a box is related to everyone else in it, and to nobody outside.

**Worked example.** On whole numbers, say a R b if a − b is divisible by 3. The classes are {…, 0, 3, 6, …}, {…, 1, 4, 7, …} and {…, 2, 5, 8, …}: three boxes, by remainder.

**The number of equivalence relations** on n items equals the number of ways to partition them. These are the **Bell numbers**: 1, 2, 5, 15, 52 for n = 1 to 5.

## Partial order, Hasse diagram and lattice

A partial order is "comes before" where some pairs cannot be compared. Example: "divides" on {1, 2, 3, 6}. 2 does not divide 3, and 3 does not divide 2.

A **Hasse diagram** draws it simply: smaller below, no loops, no arrows that follow from others.

```mermaid
flowchart BT
  n1[1] --- n2[2]
  n1 --- n3[3]
  n2 --- n6[6]
  n3 --- n6
```

- **Maximal:** nothing above it. **Greatest:** above everything. There can be many maximal items but at most one greatest.
- **Least upper bound (join)** of 2 and 3 is 6. **Greatest lower bound (meet)** is 1.
- If every pair has a join and a meet, it is a **lattice**. This one is.
- **Total order:** every pair can be compared, as with ≤ on numbers. Its Hasse diagram is a straight line.

---

[Previous: Mathematical logic](../unit-01/01-mathematical-logic.md) · [Next: Counting and induction](../unit-01/03-counting-and-induction.md)
