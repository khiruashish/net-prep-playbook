# Sets and relations

[Back to Unit 1](../01-discrete-structures-optimization.md)

**Syllabus covered:** set operations; representation and properties of relations; equivalence relations; partial ordering.

## Sets

**Start here.** A set is a collection of *different* objects with no order. {1, 2, 2} = {2, 1}.

| Operation | Contains | A = {1, 2, 3}, B = {3, 4} |
|---|---|---|
| A ∪ B | In A or B | {1, 2, 3, 4} |
| A ∩ B | In both | {3} |
| A − B | In A, not in B | {1, 2} |
| A ⊕ B | In exactly one | {1, 2, 4} |
| A × B | Ordered pairs | 3 × 2 = 6 pairs |
| Power set P(A) | All subsets | 2³ = 8 subsets |

**∈ and ⊆ are different.** For A = {1, {2}}: {2} ∈ A is true and {2} ⊆ A is false, because 2 itself is not in A. ∅ ⊆ every set.

**Infinite sets.** A set is *countable* if its elements can be listed. Integers and rationals are countable. Real numbers and P(ℕ) are uncountable, by Cantor's diagonal argument.

## Representing a relation

**Start here.** A relation from A to B is any set of ordered pairs. It is like a two-column table that joins keys.

Let A = {1, 2, 3} and R = {(1, 1), (1, 2), (2, 3)}.

| As a matrix | 1 | 2 | 3 |
|---|---|---|---|
| **1** | 1 | 1 | 0 |
| **2** | 0 | 0 | 1 |
| **3** | 0 | 0 | 0 |

```mermaid
flowchart LR
  1((1)) --> 1
  1 --> 2((2))
  2 --> 3((3))
```

## Properties

| Property | Rule | In the matrix | In the graph | Number on n elements |
|---|---|---|---|---|
| Reflexive | (a, a) for **all** a | Diagonal all 1 | Loop at each node | 2^(n² − n) |
| Irreflexive | (a, a) for **no** a | Diagonal all 0 | No loops | 2^(n² − n) |
| Symmetric | (a, b) gives (b, a) | M = Mᵀ | Arrows go both ways | 2^(n(n + 1)/2) |
| Antisymmetric | (a, b) and (b, a) give a = b | No matching 1s off the diagonal | No two-way arrows | 2ⁿ · 3^(n(n − 1)/2) |
| Asymmetric | (a, b) forbids (b, a) | As above, and a 0 diagonal | No loops or two-way arrows | 3^(n(n − 1)/2) |
| Transitive | (a, b), (b, c) give (a, c) | M² adds no new 1 | Every two-step path has a shortcut | No simple formula |

**Why 2^(n² − n)?** There are n² cells. The n diagonal cells are fixed at 1. Each of the others can be 0 or 1.

**Traps**

- *Antisymmetric* is not "not symmetric". Equality is **both** symmetric and antisymmetric. {(1, 2), (2, 1), (1, 3)} is neither.
- The empty relation on a non-empty set is symmetric, antisymmetric and transitive, but **not** reflexive.

## Closures

A closure adds the *fewest* pairs needed to gain a property.

- Reflexive: R ∪ {(a, a)}. Symmetric: R ∪ R⁻¹.
- Transitive: join a to b whenever a path exists. **Warshall's algorithm** does this in O(n³).

**Worked example.** R = {(1, 2), (2, 3), (3, 1)} on {1, 2, 3}. Every node reaches every node, itself included. The transitive closure has all **9** pairs.

**Expert note.** The closure of symmetric and transitive properties must be done in that order: symmetric first, then transitive. The symmetric closure of a transitive relation may stop being transitive.

## Equivalence relations

**Start here.** An equivalence relation means "same in some way". It is **reflexive, symmetric and transitive**. It cuts the set into separate groups called *classes*.

**Example.** On integers, a ~ b if a − b is divisible by 3.

```mermaid
flowchart LR
  Z[Integers] --> A["[0] = …, −3, 0, 3, 6, …"]
  Z --> B["[1] = …, −2, 1, 4, 7, …"]
  Z --> C["[2] = …, −1, 2, 5, 8, …"]
```

- Two classes are either equal or have nothing in common. So every equivalence relation gives a **partition**, and every partition gives one equivalence relation.
- The number of equivalence relations on n elements is the **Bell number**: 1, 2, 5, 15, 52 for n = 1 to 5.
- Classes of sizes 2, 3 and 1 give 2² + 3² + 1² = **14** pairs in the relation.

**In Java,** `equals()` must be an equivalence relation, and `hashCode()` must agree within each class.

## Partial orders

**Start here.** A partial order means "comes before or equals", but some pairs may not be comparable. It is **reflexive, antisymmetric and transitive**. Task dependencies in a build are a daily example.

**Hasse diagram:** leave out loops and shortcuts, and draw smaller elements lower. This one shows the divisors of 12 ordered by "divides":

```mermaid
flowchart BT
  1((1)) --- 2((2))
  1 --- 3((3))
  2 --- 4((4))
  2 --- 6((6))
  3 --- 6
  4 --- 12((12))
  6 --- 12
```

| Term | Meaning | In this diagram |
|---|---|---|
| Minimal / maximal | Nothing below / above it | 1 / 12 |
| Least / greatest | Below / above **everything** | 1 / 12 |
| Chain | All comparable | 1, 2, 4, 12 |
| Antichain | No two comparable | 4, 6 |
| Join (LUB) | Smallest above both | 4 ∨ 6 = 12 (the LCM) |
| Meet (GLB) | Largest below both | 4 ∧ 6 = 2 (the GCD) |

- A set can have many maximal elements but at most one greatest element.
- A **total order** compares every pair, as ≤ on numbers. A **well order** also needs a least element in every non-empty subset.
- **Topological sorting** turns a partial order into a compatible total order.

## Lattices

A **lattice** is a partial order in which *every pair* has a join and a meet.

| Lattice | Extra rule |
|---|---|
| Bounded | Has 0 and 1 |
| Complemented | Every a has some b with a ∨ b = 1 and a ∧ b = 0 |
| Distributive | ∧ distributes over ∨; each complement is then unique |
| Boolean algebra | Distributive **and** complemented |

**Expert note.** A lattice is distributive if and only if it has no sublattice shaped like M₃ (diamond) or N₅ (pentagon). The divisors of 12 are distributive but not complemented: 2 has no complement.

**Dilworth's theorem:** the largest antichain has the same size as the fewest chains that cover the finite order.

## Functions as special relations

Each input has exactly one output. For |A| = m and |B| = n:

| Kind | Rule | Count |
|---|---|---|
| Any function | – | nᵐ |
| One-to-one | Different inputs, different outputs | n!/(n − m)! for m ≤ n |
| Onto | Every output is used | Σ (−1)ⁱ C(n, i)(n − i)ᵐ |
| Bijection | Both | n! if m = n |

**Worked example.** Onto functions from 4 elements to 3: 3⁴ − 3·2⁴ + 3·1 = 81 − 48 + 3 = **36**.

## Check yourself

1. How many relations on 3 elements are symmetric?
2. Is "x is a brother of y" symmetric among all people?
3. How many pairs are in the equivalence relation with classes {1, 2}, {3, 4, 5}?
4. In the divisors of 30 under "divides", what is the complement of 6?

<details>
<summary>Show answers</summary>

1. **64**. 2^(3·4/2) = 2⁶.
2. **No**. If y is a woman, y is not a brother of x.
3. **13**. 4 + 9.
4. **5**. LCM is 30 and GCD is 1.

</details>
