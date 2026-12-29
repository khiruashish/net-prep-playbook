# Sets and relations

[Back to Unit 1 lessons](../unit-01.md) · [Detailed notes for this unit](../../paper-2/01-discrete-structures-optimization.md)

*Groups of things and links between them: equivalence relations, partial order, lattices*

**In this lesson:** the basics; Set operations and their laws; How to show a relation: matrix and graph; Closures; Equivalence classes; Partial order, Hasse diagram and lattice; Laws of set algebra; Functions: one-one, onto, inverse and composition; Boolean product of matrices; Testing relations quickly; Relations given as lists: which properties?; Power sets inside power sets; Joining two relations, and counting relations; Member or subset? And dictionary order; Floor and ceiling, worked; Numbers that are in two lists at once; Counting more kinds of relations and functions.

**Exam weight:** 30 questions in 16 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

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

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q5.

## Set operations and their laws

Take U = {1, …, 8}, A = {1, 2, 3, 4}, B = {3, 4, 5}.

- A ∪ B = {1, 2, 3, 4, 5}
- A ∩ B = {3, 4}
- A − B = {1, 2}
- A′ (everything not in A) = {5, 6, 7, 8}
- **Symmetric difference** A ⊕ B = {1, 2, 5}: in exactly one of them.

De Morgan also works for sets: (A ∪ B)′ = A′ ∩ B′. **Disjoint** sets share nothing. A **partition** cuts a set into pieces that do not overlap and leave nothing out.

**Cartesian product** A × B is every pair (a, b). If A has m items and B has n, it has m × n pairs.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q64; [June 2023](../../previous-papers/sessions/june-2023.md) Q76.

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

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q9.

## Equivalence classes

An equivalence relation puts items into boxes. Each box is an **equivalence class**. Everyone in a box is related to everyone else in it, and to nobody outside.

**Worked example.** On whole numbers, say a R b if a − b is divisible by 3. The classes are {…, 0, 3, 6, …}, {…, 1, 4, 7, …} and {…, 2, 5, 8, …}: three boxes, by remainder.

**The number of equivalence relations** on n items equals the number of ways to partition them. These are the **Bell numbers**: 1, 2, 5, 15, 52 for n = 1 to 5.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q33; [December 2023](../../previous-papers/sessions/december-2023.md) Q43.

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

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q1; [December 2019](../../previous-papers/sessions/december-2019.md) Q4; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q2.

## Laws of set algebra

| Law | ∪ form | ∩ form |
|---|---|---|
| Commutative | A ∪ B = B ∪ A | A ∩ B = B ∩ A |
| Associative | (A ∪ B) ∪ C = A ∪ (B ∪ C) | (A ∩ B) ∩ C = A ∩ (B ∩ C) |
| Distributive | A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C) | A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C) |
| Identity | A ∪ ∅ = A | A ∩ U = A |
| Domination | A ∪ U = U | A ∩ ∅ = ∅ |
| Idempotent | A ∪ A = A | A ∩ A = A |
| Complement | A ∪ A′ = U | A ∩ A′ = ∅ |
| Absorption | A ∪ (A ∩ B) = A | A ∩ (A ∪ B) = A |
| De Morgan | (A ∪ B)′ = A′ ∩ B′ | (A ∩ B)′ = A′ ∪ B′ |

**Difference:** A − B = A ∩ B′. It is neither commutative nor associative. **Symmetric difference** A ⊕ B = (A − B) ∪ (B − A) is both.

**Worked example.** Simplify (A − B) ∪ (A ∩ B). It is (A ∩ B′) ∪ (A ∩ B) = A ∩ (B′ ∪ B) = A ∩ U = **A**.

**Worked example.** The union of {−1, 0, 1}, {−2, …, 2}, {−3, …, 3}, and so on for ever is the set of **all integers**. Their intersection is {−1, 0, 1}.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q86.

## Functions: one-one, onto, inverse and composition

| Kind | Test | Example |
|---|---|---|
| One-one (injective) | f(a) = f(b) forces a = b | f(x) = 2x on integers |
| Onto (surjective) | Every target is hit | f(x) = x − 1 on integers |
| Bijective | Both | f(x) = x + 5 on integers |
| Constant | One output for all | f(x) = 7 |
| Identity | f(x) = x | |

Only a **bijection** has an inverse. To find it, solve y = f(x) for x. f(x) = 2x + 3 on real numbers has f⁻¹(y) = (y − 3)/2.

**Composition** (f ∘ g)(x) = f(g(x)): do g first, then f.

**Worked example.** f(x) = x², g(x) = x + 1. (f ∘ g)(2) = f(3) = 9, but (g ∘ f)(2) = g(4) = 5. So composition is **not commutative**. It is **associative**: f ∘ (g ∘ h) = (f ∘ g) ∘ h. Also (f ∘ g)⁻¹ = g⁻¹ ∘ f⁻¹.

**Counting functions** from m items to n items: all nᵐ; one-one n!/(n − m)! when m ≤ n; onto by inclusion-exclusion.

**Worked example.** From 4 items onto 2 items: 2⁴ − 2 = 14.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q3; [July 2018](../../previous-papers/july-2018-paper-2.md) Q87.

## Boolean product of matrices

To join relation R (matrix A) with S (matrix B), multiply the matrices with AND in place of × and OR in place of +. The answer has a 1 where a path goes through some middle item.

**Worked example.** A has rows (1 0) and (1 1). B has rows (0 1) and (1 0).

- Row 1: (1∧0) ∨ (0∧1) = 0, (1∧1) ∨ (0∧0) = 1 → (0 1)
- Row 2: (1∧0) ∨ (1∧1) = 1, (1∧1) ∨ (1∧0) = 1 → (1 1)

A 4 × 3 matrix with a 3 × 4 matrix gives a 4 × 4 result.

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q3.

## Testing relations quickly

**Worked example.** On {0, 1, 2, 3}, is R = {(0,0), (1,1), (2,2), (3,3), (1,2), (2,1)} an equivalence? All (a, a) are there: reflexive. (1,2) has (2,1): symmetric. (1,2) and (2,1) need (1,1), which is there: transitive. **Yes**, with classes {0}, {1, 2}, {3}.

**Worked example.** On functions from Z to Z, "f(1) = g(1)" is an equivalence. "f(0) = g(0) **or** f(1) = g(1)" is not: f may agree with g at 0 and g with h at 1, while f and h agree nowhere.

**Order words:**

- **Poset:** reflexive, antisymmetric, transitive. Example: ⊆ on a power set.
- **Total (linear) order:** a poset where any two can be compared. Example: ≤ on integers.
- **Well-order:** a total order where every non-empty subset has a least item. Example: ≤ on 0, 1, 2, … but not on all integers.
- **Strict order:** irreflexive and transitive, such as &lt;.

≠ is not a partial order, because it is not reflexive.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q88, Q89, Q90; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q7.

## Relations given as lists: which properties?

On {1, 2, 3, 4}:

| Relation | Check |
|---|---|
| {(1,1), (2,2), (3,3), (4,4), (1,3)} | Reflexive; antisymmetric; transitive |
| {(1,2), (2,1)} | Symmetric only; not transitive, because (1,1) is missing |
| {(1,2), (2,3), (1,3)} | Transitive and antisymmetric |
| {(1,2), (2,3)} | Antisymmetric; not transitive, because (1,3) is missing |

**Trap: "or" in a definition.** On pairs, "(a, b) R (c, d) if a ≤ c **and** b ≤ d" is a partial order. With **or** it is not: (1, 5) R (2, 3) and (2, 3) R (1, 5) both hold, yet the pairs differ, so it is not antisymmetric.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q39; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q43; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q54; [June 2026](../../previous-papers/sessions/june-2026.md) Q61.

## Power sets inside power sets

The power set of n items has 2ⁿ members. Count the **top-level** items only.

**Worked example.** {x, {x, y}, z} has 3 items, because {x, y} counts as one. Its power set has 8.

**Worked example.** P(∅) = {∅} has 1. P(P(∅)) has 2. P(P(P(∅))) has 4.

**Asked in:** [June 2026](../../previous-papers/sessions/june-2026.md) Q62.

## Joining two relations, and counting relations

**Composition:** go from a to b with the first relation, then from b to c with the second.

**Worked example.** First {(1, 2), (3, 4)}, then {(2, 5), (4, 1)}: the result is {(1, 5), (3, 1)}. Books differ about which one the sign R ∘ S does first, so check the wording.

**How many relations on n items?** There are n² possible pairs.

| Kind | Number | For n = 3 |
|---|---|---|
| All | 2^(n²) | 512 |
| Reflexive | 2^(n² − n) | 64 |
| Symmetric | 2^(n(n + 1)/2) | 64 |

**"Nearly equal" is not transitive.** Let x R y mean "x and y differ by less than 1". 0 R 0.7 and 0.7 R 1.4, but 0 and 1.4 differ too much. It is reflexive and symmetric only.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q8; [September 2022](../../previous-papers/sessions/september-2022.md) Q74; [June 2026](../../previous-papers/sessions/june-2026.md) Q64.

## Member or subset? And dictionary order

**∈** means "is one of the items". **⊆** means "all its items are in".

| Statement | True? |
|---|---|
| ∅ ∈ {∅} | Yes |
| ∅ ⊆ {0} | Yes |
| ∅ ∈ {0} | No |
| {∅} ∈ {∅} | No |
| {∅} ⊂ {∅, {∅}} | Yes |

**Lexicographic (dictionary) order:** compare from the left; a shorter word that is the start of a longer one comes first. Example: 0 &lt; 00 &lt; 01 &lt; 010 &lt; 1.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q74; [December 2023](../../previous-papers/sessions/december-2023.md) Q66; [December 2024](../../previous-papers/sessions/december-2024.md) Q89.

## Floor and ceiling, worked

**Floor** ⌊x⌋ is the largest whole number not above x. **Ceiling** ⌈x⌉ is the smallest whole number not below x.

| x | ⌊x⌋ | ⌈x⌉ |
|---|---|---|
| 4.2 | 4 | 5 |
| 7 | 7 | 7 |
| −4.2 | −5 | −4 |

**Watch the minus sign:** the floor always goes **down**, so ⌊−4.2⌋ is −5.

**Always true:** ⌈−x⌉ = −⌊x⌋, and ⌊2x⌋ = ⌊x⌋ + ⌊x + ½⌋.

**Not always true:** ⌈x + y⌉ = ⌈x⌉ + ⌈y⌉. Example: x = y = 0.5: the left side is 1 and the right side is 2.

**A handy test:** to show that a rule is false, one example is enough. Try 0.5 first.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q22.

## Numbers that are in two lists at once

Which numbers are in both 3k + 1 and 5k + 2 (k = 0, 1, 2 …)?

1. Write both: 1, 4, **7**, 10, 13, 16, 19, **22** … and 2, **7**, 12, 17, **22** …
2. The first common number is 7.
3. After that they meet again every LCM(3, 5) = 15 steps.

So the common numbers are **15k + 7**: 7, 22, 37 …

If the two steps share a factor, there may be no common number at all. Example: 4k + 1 is always odd and 6k + 2 always even: they never meet.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q84.

## Counting more kinds of relations and functions

For a set with n items:

| Kind | Number | n = 3 |
|---|---|---|
| Antisymmetric | 2ⁿ × 3^(n(n − 1)/2) | 216 |
| Equivalence relations (Bell numbers) | 1, 2, 5, 15, 52 … | 5 |
| Functions to itself | nⁿ | 27 |
| One-to-one functions to itself | n! | 6 |

**Why 3 in the first line?** For two different items a and b there are three choices: only (a, b), only (b, a), or neither.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q3: Compositions of three functions.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q3: Boolean product of a 4 × 3 and a 3 × 4 matrix.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q86: Union of {−i, ..., i} for all i ≥ 1.
- Q87: Match conditions with injective, surjective and constant.
- Q88: Which relation on {0, 1, 2, 3} is an equivalence?
- Q89: Which relation on functions Z to Z is an equivalence?
- Q90: Which statement on orderings is true?

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/01-sets-and-relations.md), in the style of the exam.

---

[Previous: Mathematical logic](../unit-01/01-mathematical-logic.md) · [Next: Counting and induction](../unit-01/03-counting-and-induction.md)
