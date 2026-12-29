# Boolean algebra

[Back to Unit 1 lessons](../unit-01.md) · [Detailed notes for this unit](../../paper-2/01-discrete-structures-optimization.md)

*Algebra with 0 and 1, and simplifying functions*

**In this lesson:** the basics; Building a function from a truth table; Simplifying by algebra, step by step; Complement, dual and self-dual; Functionally complete sets; The laws in one place, with names; Which lattices are Boolean algebras?.

**Exam weight:** 8 questions in 7 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

Boolean algebra has its own full lesson with laws and circuits in **[Unit 2, lesson 1](../unit-02/01-logic-gates-and-boolean-algebra.md)**. This is the part that belongs to discrete mathematics.

A **Boolean algebra** is any set with AND, OR and NOT in which the usual laws hold: commutative, distributive, identity and complement. The set {0, 1} is the smallest one. The subsets of a set are another: union acts as OR, intersection as AND, and "everything else" as NOT.

- A finite Boolean algebra always has 2ⁿ elements: 2, 4, 8, 16 and so on, never 6.
- It is a **lattice** that is both distributive and complemented.
- **Duality:** swap AND with OR and 0 with 1 in any true law, and you get another true law.

A **Boolean function** of n inputs has a truth table with 2ⁿ rows. Each row can be 0 or 1, so there are 2^(2ⁿ) different functions.

**Worked example.** How many Boolean functions of 2 variables are there? 2² = 4 rows, so 2⁴ = 16 functions. AND, OR, NAND, NOR, XOR and XNOR are six of them.

**Worked example.** Find the dual of A + 0 = A. Swap + with · and 0 with 1: A·1 = A.

**Exam tip.** The dual is not the complement. To complement a function you also flip every letter.

**Quick check.** How many Boolean functions of 3 variables are there?

<details>
<summary>Show the answer</summary>

2^(2³) = 2⁸ = 256.

</details>

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q13.

## Building a function from a truth table

Suppose a lamp must light when at least two of three switches are on.

| A | B | C | F |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 |

Rows are numbered by reading ABC as binary. F is 1 in rows 3, 5, 6, 7, so F = Σ(3, 5, 6, 7). The other rows give F = Π(0, 1, 2, 4).

Write each 1 row as a product: A′BC + AB′C + ABC′ + ABC. This is the **canonical SOP**. A K-map shortens it to **AB + BC + CA**.

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q9.

## Simplifying by algebra, step by step

**Worked example.** F = A′B′C + A′BC + AB. First two terms: A′C(B′ + B) = A′C. So F = A′C + AB.

**Worked example.** F = (A + B)(A + B′). Use A + BC = (A + B)(A + C) backwards: A + BB′ = A + 0 = **A**.

**Worked example.** F = AB + A′C + BC. By consensus, BC is extra: if B = C = 1, then either A = 1 makes AB true or A = 0 makes A′C true. So F = AB + A′C.

## Complement, dual and self-dual

**Complement:** swap · and +, swap 0 and 1, and flip every letter. The complement of AB + C′ is (A′ + B′)C.

**Dual:** the same, but do not flip letters. The dual of AB + C′ is (A + B)C′.

A function is **self-dual** if it equals its dual. The "at least two of three" function is self-dual. There are 2^(2ⁿ⁻¹) self-dual functions of n letters: 16 for n = 3.

## Functionally complete sets

A set of gates is **functionally complete** if it can build every Boolean function. {AND, OR, NOT}, {AND, NOT}, {OR, NOT}, {NAND} and {NOR} are complete. {AND, OR} is not, because it can never turn all-1 inputs into 0.

## The laws in one place, with names

These are the axioms and theorems that define a Boolean algebra. Proofs and pictures are in [logic gates and Boolean algebra](../unit-02/01-logic-gates-and-boolean-algebra.md).

| Name | + form | · form |
|---|---|---|
| Closure | A + B is 0 or 1 | A·B is 0 or 1 |
| Commutative | A + B = B + A | AB = BA |
| Associative | A + (B + C) = (A + B) + C | A(BC) = (AB)C |
| Distributive | A + BC = (A + B)(A + C) | A(B + C) = AB + AC |
| Identity | A + 0 = A | A·1 = A |
| Complement | A + A′ = 1 | A·A′ = 0 |
| Idempotent | A + A = A | AA = A |
| Domination | A + 1 = 1 | A·0 = 0 |
| Absorption | A + AB = A | A(A + B) = A |
| De Morgan | (A + B)′ = A′B′ | (AB)′ = A′ + B′ |

**Huntington's postulates** take only closure, commutative, distributive, identity and complement as starting points. All the others can be proved from them, even the associative law.

**The same laws appear three times in this course:** for switches (here), for statements ([logic](01-mathematical-logic.md)) and for sets ([sets](02-sets-and-relations.md)). Learn them once.

| Switches | Statements | Sets |
|---|---|---|
| + | ∨ | ∪ |
| · | ∧ | ∩ |
| ′ | ¬ | Complement |
| 0 and 1 | False and true | ∅ and U |

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q28; [December 2024](../../previous-papers/sessions/december-2024.md) Q79.

## Which lattices are Boolean algebras?

- A finite Boolean algebra has 2ⁿ elements. So none has 5 or 6 elements.
- Every element has exactly **one** complement.
- It is distributive and complemented, and also relatively complemented.
- **Distributive → modular,** but not the other way.

**Modular lattice rule:** if a ≤ c, then a ∨ (b ∧ c) = (a ∨ b) ∧ c.

Two Boolean algebras with the same number of atoms have the same shape.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q5, Q6; [September 2022](../../previous-papers/sessions/september-2022.md) Q93; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q42.

---

[Previous: Graph theory](../unit-01/06-graph-theory.md) · [Next: Optimization](../unit-01/08-optimization.md)
