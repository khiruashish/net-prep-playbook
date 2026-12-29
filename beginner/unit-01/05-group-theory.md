# Group theory

[Back to Unit 1 lessons](../unit-01.md) · [Detailed notes for this unit](../../paper-2/01-discrete-structures-optimization.md)

*Sets with one operation that follow fixed rules: groups, subgroups, cosets, homomorphism, rings, fields*

**In this lesson:** the basics; From semigroup to group; Reading a Cayley table; Subgroups, cosets and Lagrange's theorem; Homomorphism, isomorphism and automorphism; Normal subgroups, quotients and products; Rings, integral domains and fields; Inverses, identity and orders; Automorphisms of the integers, and quasigroups; Quick facts about groups; Subrings, ideals, integral domains and fields.

**Exam weight:** 15 questions in 10 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

A **group** is a set with one operation that follows four rules. Think of whole numbers with addition.

- **Closure:** adding two whole numbers gives a whole number.
- **Associative:** (a + b) + c = a + (b + c).
- **Identity:** something that changes nothing. Here it is 0.
- **Inverse:** something that undoes it. For 5 it is −5.

If order also does not matter (a + b = b + a), it is an **abelian group**. With fewer rules we get: closure and associative = **semigroup**; add an identity = **monoid**.

A **subgroup** is a smaller group inside, using the same operation. A **coset** is a subgroup shifted by one element. A **cyclic group** can be made by repeating one element, called the generator, as a clock face is made by repeating "+1 hour".

**Lagrange's theorem:** the size of a subgroup always divides the size of the group. A group of 12 cannot have a subgroup of 5.

A **homomorphism** is a map between groups that keeps the operation. If it is also one-one and onto, it is an **isomorphism**: the same group with different names.

A **ring** has addition and multiplication, like whole numbers. A **field** also lets you divide by anything except 0, like fractions.

**Worked example.** Is {0, 1, 2, 3} with addition mod 4 a group? 3 + 2 = 5, which is 1 mod 4, so it stays inside. The identity is 0. The inverse of 1 is 3 because 1 + 3 = 4 = 0. Yes, and it is cyclic with generator 1.

**Exam tip.** The generators of the integers mod n are the numbers with no common factor with n. For n = 8 they are 1, 3, 5, 7.

**Quick check.** Is the set of whole numbers with multiplication a group?

<details>
<summary>Show the answer</summary>

No. The inverse of 2 would be 1/2, which is not a whole number.

</details>

## From semigroup to group

Each step adds one rule.

| Structure | Closed | Associative | Identity | Inverse | Example |
|---|---|---|---|---|---|
| Groupoid (magma) | Yes | | | | Whole numbers with − |
| Semigroup | Yes | Yes | | | 1, 2, 3, … with + |
| Monoid | Yes | Yes | Yes | | 0, 1, 2, … with + |
| Group | Yes | Yes | Yes | Yes | All integers with + |

If order does not matter as well, we add the word **abelian** (or commutative).

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q72; [June 2023](../../previous-papers/sessions/june-2023.md) Q82; [June 2026](../../previous-papers/sessions/june-2026.md) Q63.

## Reading a Cayley table

A **Cayley table** is a multiplication table for the group. This is {0, 1, 2} with addition mod 3.

| + | 0 | 1 | 2 |
|---|---|---|---|
| **0** | 0 | 1 | 2 |
| **1** | 1 | 2 | 0 |
| **2** | 2 | 0 | 1 |

Every item appears once in each row and column. The row that copies the heading belongs to the identity (0). Where you see 0, the two items are inverses: 1 and 2. The table is a mirror image across the diagonal, so the group is abelian.

The **order of an element** is how many times you combine it to reach the identity. Here 1 + 1 + 1 = 0, so 1 has order 3.

## Subgroups, cosets and Lagrange's theorem

In integers mod 6, H = {0, 2, 4} is a **subgroup**: it is closed and has an identity and inverses. Shift it by 1: 1 + H = {1, 3, 5}. This is a **coset**. The two cosets have the same size and cover the whole group: 6 = 3 × 2.

That is **Lagrange's theorem**. The number of cosets is the **index** = 6/3 = 2.

**Useful results:** a group with a prime number of elements is cyclic, and its only subgroups are {identity} and itself. The converse of Lagrange is not always true.

A cyclic group of n elements has exactly one subgroup for each divisor of n. For 12 the divisors are 1, 2, 3, 4, 6, 12, so there are 6 subgroups.

## Homomorphism, isomorphism and automorphism

A **homomorphism** f keeps the operation: f(a ∗ b) = f(a) ∘ f(b). Example: f(x) = x mod 2 sends integers to {0, 1}. Even + odd = odd matches 0 + 1 = 1.

- The **kernel** is everything sent to the identity. Here it is the even numbers.
- **Isomorphism:** also one-one and onto. The two groups are the same with new names.
- **Automorphism:** an isomorphism from a group to itself. Example: x → −x on the integers.

## Normal subgroups, quotients and products

A subgroup is **normal** if its left and right cosets match. Every subgroup of an abelian group is normal. Then the cosets themselves form a group, the **quotient group** G/H. For integers mod 6 with H = {0, 2, 4}, G/H has two members: "even" and "odd".

A **direct product** G × H uses pairs and works on each part separately. Its size is |G| × |H|. ℤ₂ × ℤ₃ is cyclic because 2 and 3 share no factor. ℤ₂ × ℤ₂ is not cyclic.

**Asked in:** [June 2026](../../previous-papers/sessions/june-2026.md) Q51.

## Rings, integral domains and fields

- **Ring:** + makes an abelian group, × is associative, and × distributes over +. Integers are a ring.
- **Integral domain:** a commutative ring with 1 and no **zero divisors**. A zero divisor is a non-zero item that gives 0 when multiplied by another non-zero item. In mod 6, 2 × 3 = 0, so ℤ₆ is not one.
- **Field:** every non-zero item has a multiplicative inverse. Fractions and real numbers are fields. ℤₙ is a field only when n is prime.

**Worked example.** In ℤ₇, the inverse of 3 is 5, because 3 × 5 = 15 = 1 (mod 7).

Finite fields have pⁿ elements, with p prime. They are used in codes and in encryption such as AES.

## Inverses, identity and orders

- The identity is unique, and each item has exactly one inverse.
- **Inverse of a product:** (ab)⁻¹ = b⁻¹a⁻¹. The order turns round, like taking off shoes before socks.
- **Cancellation:** ab = ac gives b = c.
- a and a⁻¹ have the same order. The order of a divides the size of the group.
- If a² = e for every a, the group is abelian.

**Worked example.** Operation a ∗ b = a + b − 3 on integers. Identity: a + e − 3 = a, so e = 3. Inverse of a: a + x − 3 = 3, so x = 6 − a.

**Permutation group Sₙ** has n! members; it is not abelian for n ≥ 3. A **cycle** (1 2 3) sends 1 → 2 → 3 → 1. A permutation is **even** or **odd** by its number of swaps; a cycle of length k needs k − 1.

**Asked in:** December 2024 Q2 (from an unofficial copy); June 2025 Q6 (from an unofficial copy).

## Automorphisms of the integers, and quasigroups

An automorphism of (ℤ, +) must send the generator 1 to a generator: 1 or −1. So there are only **two**: x → x and x → −x. For ℤₙ there are φ(n). Example: ℤ₈ has 4.

**Quasigroup:** every equation a ∗ x = b has exactly one answer, but it need not be associative. A quasigroup with an identity is a **loop**. An associative loop is a group.

**The sign map** sends each non-zero real number to +1 or −1. It is a homomorphism, because sign(ab) = sign(a) × sign(b). Its kernel is the positive numbers.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q4, Q67; [June 2026](../../previous-papers/sessions/june-2026.md) Q63.

## Quick facts about groups

- The inverse of xy is y⁻¹x⁻¹: the order turns round. = If x⁵ = e and y³ = e, the inverse of x²y is y²x³.
- If (xy)² = x²y² for all x and y, the group is **commutative**.
- A non-empty **finite** set inside a group that is closed under the operation is already a subgroup.
- The size of a subgroup divides the size of the group. So does the order of every element.
- A group with an even number of elements has an element a ≠ e with a ∗ a = e.
- The only idempotent (a ∗ a = a) in a group is e. In a semigroup there can be many.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q66; [November 2021](../../previous-papers/sessions/november-2021.md) Q29; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q41; [December 2023](../../previous-papers/sessions/december-2023.md) Q86; [December 2024](../../previous-papers/sessions/december-2024.md) Q40; [June 2025](../../previous-papers/sessions/june-2025.md) Q53; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q53.

## Subrings, ideals, integral domains and fields

- **Subring:** a smaller ring inside a ring. Check that subtraction and multiplication stay inside.
- **Left ideal:** multiplying from the left by **any** element of the big ring stays inside. **Right ideal:** the same from the right.
- **Integral domain:** if ab = 0, then a = 0 or b = 0. = In ℤ₆, 2 × 3 = 0, so it is not one.
- **Field:** every non-zero element has an inverse.

Every field is an integral domain. The integers are an integral domain but **not** a field. A **finite** integral domain is always a field. ℤₙ is a field exactly when n is prime.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q51, Q52, Q53.

---

[Previous: Probability](../unit-01/04-probability.md) · [Next: Graph theory](../unit-01/06-graph-theory.md)
