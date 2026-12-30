# Group theory

[Unit 1: Discrete Structures and Optimization](../01-discrete-structures-optimization.md)

*Sets with one operation that follow fixed rules: groups, subgroups, cosets, homomorphism, rings, fields*

**Exam weight:** 15 questions in 10 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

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

### From semigroup to group

Each step adds one rule.

```mermaid
flowchart TD
  N0["Closed: magma"] --> N1
  N1["+ associative: semigroup"] --> N2
  N2["+ identity: monoid"] --> N3
  N3["+ inverse: group"] --> N4
  N4["+ commutative: abelian group"]
```

| Structure | Closed | Associative | Identity | Inverse | Example |
|---|---|---|---|---|---|
| Groupoid (magma) | Yes | | | | Whole numbers with − |
| Semigroup | Yes | Yes | | | 1, 2, 3, … with + |
| Monoid | Yes | Yes | Yes | | 0, 1, 2, … with + |
| Group | Yes | Yes | Yes | Yes | All integers with + |

If order does not matter as well, we add the word **abelian** (or commutative).

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q72; [June 2023](../../previous-papers/2023.md?id=june-2023) Q82; [June 2026](../../previous-papers/2026.md?id=june-2026) Q63.

### Reading a Cayley table

A **Cayley table** is a multiplication table for the group. This is {0, 1, 2} with addition mod 3.

| + | 0 | 1 | 2 |
|---|---|---|---|
| **0** | 0 | 1 | 2 |
| **1** | 1 | 2 | 0 |
| **2** | 2 | 0 | 1 |

Every item appears once in each row and column. The row that copies the heading belongs to the identity (0). Where you see 0, the two items are inverses: 1 and 2. The table is a mirror image across the diagonal, so the group is abelian.

The **order of an element** is how many times you combine it to reach the identity. Here 1 + 1 + 1 = 0, so 1 has order 3.

### Inverses, identity and orders

- The identity is unique, and each item has exactly one inverse.
- **Inverse of a product:** (ab)⁻¹ = b⁻¹a⁻¹. The order turns round, like taking off shoes before socks.
- **Cancellation:** ab = ac gives b = c.
- a and a⁻¹ have the same order. The order of a divides the size of the group.
- If a² = e for every a, the group is abelian.

**Worked example.** Operation a ∗ b = a + b − 3 on integers. Identity: a + e − 3 = a, so e = 3. Inverse of a: a + x − 3 = 3, so x = 6 − a.

**Permutation group Sₙ** has n! members; it is not abelian for n ≥ 3. A **cycle** (1 2 3) sends 1 → 2 → 3 → 1. A permutation is **even** or **odd** by its number of swaps; a cycle of length k needs k − 1.

**Asked in:** December 2024 Q2 (from an unofficial copy); June 2025 Q6 (from an unofficial copy).

### Subgroups, cosets and Lagrange's theorem

In integers mod 6, H = {0, 2, 4} is a **subgroup**: it is closed and has an identity and inverses. Shift it by 1: 1 + H = {1, 3, 5}. This is a **coset**. The two cosets have the same size and cover the whole group: 6 = 3 × 2.

That is **Lagrange's theorem**. The number of cosets is the **index** = 6/3 = 2.

**Useful results:** a group with a prime number of elements is cyclic, and its only subgroups are {identity} and itself. The converse of Lagrange is not always true.

A cyclic group of n elements has exactly one subgroup for each divisor of n. For 12 the divisors are 1, 2, 3, 4, 6, 12, so there are 6 subgroups.

### Homomorphism, isomorphism and automorphism

A **homomorphism** f keeps the operation: f(a ∗ b) = f(a) ∘ f(b). Example: f(x) = x mod 2 sends integers to {0, 1}. Even + odd = odd matches 0 + 1 = 1.

- The **kernel** is everything sent to the identity. Here it is the even numbers.
- **Isomorphism:** also one-one and onto. The two groups are the same with new names.
- **Automorphism:** an isomorphism from a group to itself. Example: x → −x on the integers.

### Normal subgroups, quotients and products

A subgroup is **normal** if its left and right cosets match. Every subgroup of an abelian group is normal. Then the cosets themselves form a group, the **quotient group** G/H. For integers mod 6 with H = {0, 2, 4}, G/H has two members: "even" and "odd".

A **direct product** G × H uses pairs and works on each part separately. Its size is |G| × |H|. ℤ₂ × ℤ₃ is cyclic because 2 and 3 share no factor. ℤ₂ × ℤ₂ is not cyclic.

**Asked in:** [June 2026](../../previous-papers/2026.md?id=june-2026) Q51.

### Quick facts about groups

- The inverse of xy is y⁻¹x⁻¹: the order turns round. = If x⁵ = e and y³ = e, the inverse of x²y is y²x³.
- If (xy)² = x²y² for all x and y, the group is **commutative**.
- A non-empty **finite** set inside a group that is closed under the operation is already a subgroup.
- The size of a subgroup divides the size of the group. So does the order of every element.
- A group with an even number of elements has an element a ≠ e with a ∗ a = e.
- The only idempotent (a ∗ a = a) in a group is e. In a semigroup there can be many.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q66; [November 2021](../../previous-papers/2021.md?id=november-2021) Q29; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q41; [December 2023](../../previous-papers/2023.md?id=december-2023) Q86; [December 2024](../../previous-papers/2024.md?id=december-2024) Q40; [June 2025](../../previous-papers/2025.md?id=june-2025) Q53; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q53.

### Rings, integral domains and fields

```mermaid
flowchart TD
  N0["Ring"] --> N1
  N1["Commutative ring with 1"] --> N2
  N2["Integral domain: no zero divisors"] --> N3
  N3["Field: every non-zero item has an inverse"]
```

- **Ring:** + makes an abelian group, × is associative, and × distributes over +. Integers are a ring.
- **Integral domain:** a commutative ring with 1 and no **zero divisors**. A zero divisor is a non-zero item that gives 0 when multiplied by another non-zero item. In mod 6, 2 × 3 = 0, so ℤ₆ is not one.
- **Field:** every non-zero item has a multiplicative inverse. Fractions and real numbers are fields. ℤₙ is a field only when n is prime.

**Worked example.** In ℤ₇, the inverse of 3 is 5, because 3 × 5 = 15 = 1 (mod 7).

Finite fields have pⁿ elements, with p prime. They are used in codes and in encryption such as AES.

### Subrings, ideals, integral domains and fields

- **Subring:** a smaller ring inside a ring. Check that subtraction and multiplication stay inside.
- **Left ideal:** multiplying from the left by **any** element of the big ring stays inside. **Right ideal:** the same from the right.
- **Integral domain:** if ab = 0, then a = 0 or b = 0. = In ℤ₆, 2 × 3 = 0, so it is not one.
- **Field:** every non-zero element has an inverse.

Every field is an integral domain. The integers are an integral domain but **not** a field. A **finite** integral domain is always a field. ℤₙ is a field exactly when n is prime.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q51, Q52, Q53.

### Automorphisms of the integers, and quasigroups

An automorphism of (ℤ, +) must send the generator 1 to a generator: 1 or −1. So there are only **two**: x → x and x → −x. For ℤₙ there are φ(n). Example: ℤ₈ has 4.

**Quasigroup:** every equation a ∗ x = b has exactly one answer, but it need not be associative. A quasigroup with an identity is a **loop**. An associative loop is a group.

**The sign map** sends each non-zero real number to +1 or −1. It is a homomorphism, because sign(ab) = sign(a) × sign(b). Its kernel is the positive numbers.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q4, Q67; [June 2026](../../previous-papers/2026.md?id=june-2026) Q63.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### The ladder of structures

**Start here.** Take a set and one operation, such as numbers with +. Each new rule moves you one step up.

```mermaid
flowchart LR
  A["Groupoid (magma): closed"] -->|+ associative| B[Semigroup]
  B -->|+ identity| C[Monoid]
  C -->|+ inverses| D[Group]
  D -->|+ commutative| E[Abelian group]
```

| Example | Structure | What is missing for the next step |
|---|---|---|
| Positive integers with + | Semigroup | No identity (0) |
| Strings with concatenation | Monoid | No inverse for "ab" |
| Integers with × | Monoid | 2 has no integer inverse |
| Integers with + | Abelian group | – |
| Invertible 2 × 2 matrices with × | Group | Not commutative |

Java's `reduce(identity, op)` works safely in parallel when `op` is **associative** and `identity` is a true identity. That is a monoid.

### Groups

A group (G, ∗) is closed and associative, has an identity e, and every a has an inverse a⁻¹.

**Facts from these rules:** the identity is unique, inverses are unique, and (ab)⁻¹ = **b⁻¹a⁻¹**. You put on socks and then shoes, but take off the shoes first.

**Example: Z₄ = {0, 1, 2, 3} with addition mod 4**

| + | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| **0** | 0 | 1 | 2 | 3 |
| **1** | 1 | 2 | 3 | 0 |
| **2** | 2 | 3 | 0 | 1 |
| **3** | 3 | 0 | 1 | 2 |

Each element appears once in every row and column. That is true for every finite group.

- **Order of a group** = number of elements. **Order of a** = the smallest k ≥ 1 with aᵏ = e. In Z₄, the orders of 0, 1, 2, 3 are 1, 4, 2, 4.
- **Quick test:** if a² = e for every a, the group is abelian.
- **Smallest non-abelian group:** S₃, with 6 elements.

### Subgroups and Lagrange

A subset H is a *subgroup* if it is a group with the same operation. **One-step test:** H is non-empty, and ab⁻¹ ∈ H for all a, b ∈ H.

**Coset:** shift H by an element: aH = {ah : h ∈ H}.

In Z₆ take H = {0, 3}. The cosets cut Z₆ into equal blocks:

```mermaid
flowchart LR
  Z["Z₆"] --> A["0 + H = {0, 3}"]
  Z --> B["1 + H = {1, 4}"]
  Z --> C["2 + H = {2, 5}"]
```

> **Lagrange:** the order of a subgroup divides the order of the finite group.

- So a group of order 12 has no subgroup of order 5. The order of each element also divides ∣G∣, and a^∣G∣ = e.
- A group of **prime** order is cyclic and has only two subgroups.
- **Trap: the converse is false.** A₄ has order 12 but no subgroup of order 6.

### Cyclic groups

All elements are powers of one *generator*.

| Fact about a cyclic group of order n | n = 12 |
|---|---|
| Number of generators is φ(n) | φ(12) = 4: 1, 5, 7, 11 |
| Exactly one subgroup for each divisor | 6 subgroups |
| Order of k in Zₙ is n/gcd(n, k) | order of 8 is 12/4 = 3 |

Every cyclic group is abelian. The converse is false: Z₂ × Z₂ is abelian but not cyclic.

### Permutation groups

Sₙ holds all n! arrangements of n items.

- **Cycle notation:** (1 3 2) sends 1 → 3 → 2 → 1.
- **Order** = LCM of the lengths of the disjoint cycles. (1 2 3)(4 5) has order **6**.
- **Even or odd:** a cycle of length k is k − 1 swaps. The even permutations form Aₙ, with n!/2 elements for n ≥ 2.

### Normal subgroups, quotients and products

- H is **normal** if aH = Ha for every a. All subgroups of an abelian group are normal, and so is every subgroup of index 2.
- **Quotient G/H:** treat each coset as one element. Its order is ∣G∣/∣H∣. Z₆/{0, 3} has three elements and behaves like Z₃.
- **Direct product G × H:** pairs, worked place by place. **Zₘ × Zₙ is cyclic if and only if gcd(m, n) = 1.** So Z₂ × Z₃ ≅ Z₆, but Z₂ × Z₂ is not Z₄.

### Maps between groups

**Start here.** A *homomorphism* keeps the operation: f(ab) = f(a)f(b). Combine first and then map, or map first and then combine; the answer is the same.

| Map | Homomorphism that is also | Example |
|---|---|---|
| Monomorphism | One-to-one | n → 2n on integers |
| Epimorphism | Onto | n → n mod 5, onto Z₅ |
| Isomorphism | Both | log from (ℝ⁺, ×) to (ℝ, +) |
| Automorphism | Isomorphism from G to itself | n → −n on integers |

- **Kernel** = the elements sent to the identity. It is always normal. f is one-to-one if and only if the kernel is {e}.
- **First isomorphism theorem:** G/ker f ≅ image of f.
- Zₙ has **φ(n)** automorphisms.

**To show two groups are not isomorphic,** compare size, commutativity and the orders of the elements. Z₄ has an element of order 4. Z₂ × Z₂ has none.

### Rings, integral domains and fields

**Start here.** Now use two operations, + and ×, as with ordinary numbers.

```mermaid
flowchart LR
  R["Ring: abelian group in +, associative ×, distributive"] --> C["Commutative ring with 1"]
  C -->|no zero divisors| I[Integral domain]
  I -->|every non-zero element has an inverse| F[Field]
```

| Structure | Type | Reason |
|---|---|---|
| Integers | Integral domain | 2 has no inverse |
| Z₆ | Commutative ring only | 2 × 3 = 0, so 2 and 3 are *zero divisors* |
| Z₇ | Field | 7 is prime |
| 2 × 2 real matrices | Non-commutative ring | AB ≠ BA in general |
| Rationals, reals, complex numbers | Fields | – |

- **Zₙ is a field if and only if n is prime.**
- Every field is an integral domain. Every **finite** integral domain is a field.
- A finite field has pᵏ elements for a prime p. So there is a field with 8 elements, but none with 6. **GF(8) is not Z₈.**

### Applications

- **RSA and Diffie-Hellman** use groups modulo n or p. RSA rests on a^φ(n) ≡ 1 (mod n).
- **AES** works in the field GF(2⁸).
- **Error-correcting codes:** the code words of a linear code form a subgroup, and cosets are used for decoding. A minimum distance d detects d − 1 errors and corrects ⌊(d − 1)/2⌋.

**Worked example.** The code {000, 111} has d = 3. It detects 2 errors and corrects **1**.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. How many generators does Z₁₅ have?
2. A group has 35 elements. What are the possible orders of its elements?
3. What is the inverse of 3 in (Z₁₀*, ×)?
4. Is Z₄ × Z₆ cyclic?
5. What is the order of the permutation (1 2 3 4)(5 6)?

<details>
<summary>Show answers</summary>

1. **8**. φ(15) = 2 × 4.
2. **1, 5, 7 or 35**, by Lagrange.
3. **7**. 3 × 7 = 21 ≡ 1.
4. **No**. gcd(4, 6) = 2.
5. **4**. LCM of 4 and 2.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Structures.* Match each structure with what it adds to the one before.

| | List I | | List II |
|---|---|---|---|
| **A** | Semigroup | **I** | The order of two elements does not matter |
| **B** | Monoid | **II** | Has an identity |
| **C** | Group | **III** | Associative |
| **D** | Abelian group | **IV** | Every element has an inverse |

Options:

- (A) A-IV, B-II, C-III, D-I
- (B) A-II, B-IV, C-III, D-I
- (C) A-III, B-II, C-IV, D-I
- (D) A-IV, B-III, C-II, D-I

<details><summary>Show answer</summary>

**(C)** A-III, B-II, C-IV, D-I

Each line keeps all the properties of the lines above it.

</details>

**Q2.** *Lagrange.* A group has 24 elements. Which can **not** be the size of a subgroup?

- (A) 9
- (B) 12
- (C) 8
- (D) 6

<details><summary>Show answer</summary>

**(A)** 9

The size of a subgroup must divide 24.

</details>

**Q3.** *Order of an element.* What is the order of 3 in the group of the numbers 1 to 6 under multiplication mod 7?

- (A) 2
- (B) 7
- (C) 3
- (D) 6

<details><summary>Show answer</summary>

**(D)** 6

The powers are 3, 2, 6, 4, 5, 1. It takes six steps to reach 1, so 3 generates the group.

</details>

**Q4.** *Fields.* Read the assertion and the reason, then choose.

- **Assertion A:** The integers with + and × form a field.
- **Reason R:** In a field every non-zero element has a multiplicative inverse.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

2 has no inverse among the integers, so they form only an integral domain.

</details>

**Q5.** *Direct product.* Which group is cyclic?

- (A) Z₆ × Z₉
- (B) Z₄ × Z₉
- (C) Z₂ × Z₈
- (D) Z₄ × Z₆

<details><summary>Show answer</summary>

**(B)** Z_m × Z_n is cyclic exactly when gcd(m, n) = 1. Only 4 and 9 have no common factor above 1.

</details>

**Q6.** *Integral domain.* Which ring is an integral domain but not a field?

- (A) All 2 × 2 real matrices
- (B) Z₇
- (C) Z₆
- (D) The integers Z

<details><summary>Show answer</summary>

**(D)** In Z, ab = 0 forces a = 0 or b = 0, but 2 has no inverse. Z₆ has zero divisors (2·3 = 0), Z₇ is a field, and matrix multiplication is not commutative and has zero divisors.

</details>

**Q7.** *Automorphism.* How many automorphisms does a cyclic group of order 12 have?

- (A) 2
- (B) 4
- (C) 12
- (D) 6

<details><summary>Show answer</summary>

**(B)** An automorphism sends a generator to a generator, so the number is φ(12) = 4 (generators 1, 5, 7, 11).

</details>

**Q8.** *Quotient group.* H is the subgroup of Z₂₄ generated by 4. The order of the quotient group Z₂₄/H is

- (A) 20
- (B) 6
- (C) 4
- (D) 8

<details><summary>Show answer</summary>

**(C)** H = {0, 4, 8, 12, 16, 20} has 6 elements, and 24/6 = 4.

</details>

## Past papers

15 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 51, 63 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 51, 52, 53 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 53 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 40 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 86 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 4, 67, 82 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 41 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 72 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 29 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 66 |
