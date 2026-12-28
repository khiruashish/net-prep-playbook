# Group theory

[Back to Unit 1](../01-discrete-structures-optimization.md)

**Syllabus covered:** groups; subgroups; semigroups; products and quotients of algebraic structures; isomorphism; homomorphism; automorphism; rings; integral domains; fields; applications.

## The ladder of structures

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

## Groups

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

## Subgroups and Lagrange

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

## Cyclic groups

All elements are powers of one *generator*.

| Fact about a cyclic group of order n | n = 12 |
|---|---|
| Number of generators is φ(n) | φ(12) = 4: 1, 5, 7, 11 |
| Exactly one subgroup for each divisor | 6 subgroups |
| Order of k in Zₙ is n/gcd(n, k) | order of 8 is 12/4 = 3 |

Every cyclic group is abelian. The converse is false: Z₂ × Z₂ is abelian but not cyclic.

## Permutation groups

Sₙ holds all n! arrangements of n items.

- **Cycle notation:** (1 3 2) sends 1 → 3 → 2 → 1.
- **Order** = LCM of the lengths of the disjoint cycles. (1 2 3)(4 5) has order **6**.
- **Even or odd:** a cycle of length k is k − 1 swaps. The even permutations form Aₙ, with n!/2 elements for n ≥ 2.

## Normal subgroups, quotients and products

- H is **normal** if aH = Ha for every a. All subgroups of an abelian group are normal, and so is every subgroup of index 2.
- **Quotient G/H:** treat each coset as one element. Its order is ∣G∣/∣H∣. Z₆/{0, 3} has three elements and behaves like Z₃.
- **Direct product G × H:** pairs, worked place by place. **Zₘ × Zₙ is cyclic if and only if gcd(m, n) = 1.** So Z₂ × Z₃ ≅ Z₆, but Z₂ × Z₂ is not Z₄.

## Maps between groups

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

## Rings, integral domains and fields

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

## Applications

- **RSA and Diffie-Hellman** use groups modulo n or p. RSA rests on a^φ(n) ≡ 1 (mod n).
- **AES** works in the field GF(2⁸).
- **Error-correcting codes:** the code words of a linear code form a subgroup, and cosets are used for decoding. A minimum distance d detects d − 1 errors and corrects ⌊(d − 1)/2⌋.

**Worked example.** The code {000, 111} has d = 3. It detects 2 errors and corrects **1**.

## Check yourself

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
