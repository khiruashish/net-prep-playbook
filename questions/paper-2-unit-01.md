# Paper 2, Unit 1 questions: Discrete Structures and Optimization

[All question pages](README.md)

54 original practice questions, topic by topic in syllabus order. They are not previous-year questions. Then take the [25-question unit test](../paper-2/01-discrete-structures-optimization.md?id=unit-test).

## 1. Mathematical logic

[Read this topic](../paper-2/unit-01/01-mathematical-logic.md) before you try questions 1 to 8.

**Q1.** *Contrapositive.* What is the contrapositive of "If it rains, the match stops"?

- (A) If the match stops, it rains
- (B) It rains and the match does not stop
- (C) If it does not rain, the match does not stop
- (D) If the match does not stop, it does not rain

<details><summary>Show answer</summary>

**(D)** If the match does not stop, it does not rain

Turn p → q round and put "not" on both sides: ¬q → ¬p. It always has the same truth value as the sentence itself.

</details>

**Q2.** *Models.* How many of the 16 rows make (p ∨ q) ∧ (r ∨ s) true?

- (A) 7
- (B) 9
- (C) 8
- (D) 12

<details><summary>Show answer</summary>

**(B)** 9

Each bracket is true in 3 of 4 cases: 3 × 3 = 9.

</details>

**Q3.** *Simplify.* ¬(p → q) ∨ (p ∧ q) is equivalent to

- (A) p
- (B) p ∨ q
- (C) q
- (D) p → q

<details><summary>Show answer</summary>

**(A)** p

¬(p → q) is p ∧ ¬q. Together with p ∧ q this gives p ∧ (¬q ∨ q) = p.

</details>

**Q4.** *Quantifiers.* The letters stand for whole numbers (positive, negative or zero). Which are true?

- **A.** ∀x ∃y (y = x + 3)
- **B.** ∃y ∀x (y > x)
- **C.** ∃x ∀y (xy = x)
- **D.** ∀x (x² > x)

Options:

- (A) A only
- (B) A, B and C only
- (C) A and B only
- (D) A and C only

<details><summary>Show answer</summary>

**(D)** A and C only

No number is larger than all others, so the second is false. In the third, x = 0 works. In the fourth, x = 0 and x = 1 fail.

</details>

**Q5.** *Everyday sentences.* B(x) means "x is a bird" and F(x) means "x can fly". Match.

| | List I | | List II |
|---|---|---|---|
| **A** | All birds can fly | **I** | ∀x (B(x) → ¬F(x)) |
| **B** | Some birds can fly | **II** | ∃x (B(x) ∧ ¬F(x)) |
| **C** | No bird can fly | **III** | ∃x (B(x) ∧ F(x)) |
| **D** | Some birds cannot fly | **IV** | ∀x (B(x) → F(x)) |

Options:

- (A) A-III, B-IV, C-I, D-II
- (B) A-IV, B-I, C-III, D-II
- (C) A-IV, B-III, C-I, D-II
- (D) A-IV, B-II, C-I, D-III

<details><summary>Show answer</summary>

**(C)** A-IV, B-III, C-I, D-II

"All" goes with →. "Some" goes with ∧.

</details>

**Q6.** *Rules of inference.* Match each name with its pattern.

| | List I | | List II |
|---|---|---|---|
| **A** | Modus ponens | **I** | ¬q, p → q, so ¬p |
| **B** | Modus tollens | **II** | p → q, q → r, so p → r |
| **C** | Disjunctive syllogism | **III** | p, p → q, so q |
| **D** | Hypothetical syllogism | **IV** | p ∨ q, ¬p, so q |

Options:

- (A) A-II, B-III, C-IV, D-I
- (B) A-II, B-I, C-IV, D-III
- (C) A-III, B-I, C-IV, D-II
- (D) A-I, B-IV, C-III, D-II

<details><summary>Show answer</summary>

**(C)** A-III, B-I, C-IV, D-II

Modus ponens goes forward through the arrow. Modus tollens goes backwards with "not".

</details>

**Q7.** *Tautologies.* Which formulas are always true?

- **A.** p → (p ∨ q)
- **B.** (p ∨ q) → p
- **C.** (p ∧ q) → p
- **D.** p ∨ ¬p

Options:

- (A) D only
- (B) A only
- (C) C and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(D)** A, C and D only

The second fails when p is false and q is true.

</details>

**Q8.** *Wrong converse.* Read the assertion and the reason, then choose.

- **Assertion A:** From "p → q" and "q" we can conclude p.
- **Reason R:** p → q is true whenever p is false.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

With p false and q true, both given statements hold, but p does not. This wrong step is called affirming the conclusion.

</details>

## 2. Sets and relations

[Read this topic](../paper-2/unit-01/02-sets-and-relations.md) before you try questions 9 to 16.

**Q9.** *Equivalence relations.* How many equivalence relations are there on a set of 4 items?

- (A) 12
- (B) 15
- (C) 24
- (D) 16

<details><summary>Show answer</summary>

**(B)** 15

Each one is a way to cut the set into groups. The Bell numbers are 1, 2, 5, 15.

</details>

**Q10.** *Reflexive and symmetric.* How many relations on 4 items are both reflexive and symmetric?

- (A) 64
- (B) 16
- (C) 1024
- (D) 4096

<details><summary>Show answer</summary>

**(A)** 64

The 4 pairs (x, x) must be there. The other 6 unordered pairs are free: 2⁶ = 64.

</details>

**Q11.** *Divisor order.* In the set {2, 3, 4, 6, 12} ordered by "divides", which items are minimal?

- (A) 12
- (B) 2 and 3
- (C) 1
- (D) 2 only

<details><summary>Show answer</summary>

**(B)** 2 and 3

Nothing else in the set divides 2 or 3. There are two minimal items, so there is no least item. 12 is the greatest.

</details>

**Q12.** *Functions.* A has 3 items and B has 5. How many one-to-one functions go from A to B?

- (A) 10
- (B) 243
- (C) 60
- (D) 125

<details><summary>Show answer</summary>

**(C)** 60

5 × 4 × 3 = 60.

</details>

**Q13.** *Relation "divides".* On the positive whole numbers, "a divides b" is

- **A.** Reflexive
- **B.** Symmetric
- **C.** Antisymmetric
- **D.** Transitive

Options:

- (A) C only
- (B) A, B and C only
- (C) A and C only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(D)** A, C and D only

2 divides 6, but 6 does not divide 2. The other three make it a partial order.

</details>

**Q14.** *Relations on people.* Match each relation with its property.

| | List I | | List II |
|---|---|---|---|
| **A** | Has the same birthday as | **I** | Equivalence relation |
| **B** | Is taller than | **II** | Transitive, never reflexive |
| **C** | Is married to | **III** | Reflexive and transitive |
| **D** | Is at least as old as | **IV** | Symmetric, not transitive |

Options:

- (A) A-I, B-II, C-IV, D-III
- (B) A-I, B-IV, C-III, D-II
- (C) A-III, B-II, C-I, D-IV
- (D) A-I, B-IV, C-II, D-III

<details><summary>Show answer</summary>

**(A)** A-I, B-II, C-IV, D-III

"Same as" relations are usually equivalence relations.

</details>

**Q15.** *Sets.* A = {1, {2}, 3}. Which are true?

- **A.** {2} ∈ A
- **B.** 2 ∈ A
- **C.** {1, 3} ⊆ A
- **D.** {2} ⊆ A

Options:

- (A) A and C only
- (B) A only
- (C) C and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(A)** A and C only

{2} is one item of A. For {2} ⊆ A, the number 2 itself would have to be an item.

</details>

**Q16.** *Transitive closure.* Read the assertion and the reason, then choose.

- **Assertion A:** The transitive closure of {(1, 2), (2, 3)} contains (1, 3).
- **Reason R:** It is the smallest transitive relation that contains the given one.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

(1, 2) and (2, 3) force (1, 3), and nothing else is added.

</details>

## 3. Counting and induction

[Read this topic](../paper-2/unit-01/03-counting-and-induction.md) before you try questions 17 to 24.

**Q17.** *Pigeonhole.* How many people must be in a room so that at least 4 were born in the same month?

- (A) 13
- (B) 48
- (C) 37
- (D) 36

<details><summary>Show answer</summary>

**(C)** 37

With 36 people every month could have exactly 3. One more gives a fourth: 12 × 3 + 1 = 37.

</details>

**Q18.** *Inclusion-exclusion.* How many numbers from 1 to 300 divide by 4 or by 6?

- (A) 75
- (B) 125
- (C) 112
- (D) 100

<details><summary>Show answer</summary>

**(D)** 100

75 + 50 − 25 (those that divide by 12) = 100.

</details>

**Q19.** *Stars and bars.* In how many ways can 9 equal pens go to 4 children?

- (A) 495
- (B) 220
- (C) 126
- (D) 84

<details><summary>Show answer</summary>

**(B)** 220

C(9 + 3, 3) = C(12, 3) = 220.

</details>

**Q20.** *Letters.* How many different arrangements has the word LEVEL?

- (A) 20
- (B) 60
- (C) 30
- (D) 120

<details><summary>Show answer</summary>

**(C)** 30

5!/(2! × 2!) = 120/4 = 30, because L and E each occur twice.

</details>

**Q21.** *Bit strings.* How many 7-bit words begin with 11 or end with 0?

- (A) 64
- (B) 80
- (C) 96
- (D) 112

<details><summary>Show answer</summary>

**(B)** 80

32 + 64 − 16 = 80.

</details>

**Q22.** *Onto functions.* In how many ways can 5 different tasks go to 2 people if each person gets at least one?

- (A) 10
- (B) 25
- (C) 32
- (D) 30

<details><summary>Show answer</summary>

**(D)** 30

2⁵ − 2 = 30. The two cases where one person gets everything are removed.

</details>

**Q23.** *Proof by induction.* Put the steps of a proof by induction in order.

- **A.** Show that P(1) is true
- **B.** Show that P(k + 1) is then true
- **C.** State what P(n) says
- **D.** Assume that P(k) is true

Options:

- (A) C, A, D, B
- (B) C, D, B, A
- (C) C, B, D, A
- (D) D, C, A, B

<details><summary>Show answer</summary>

**(A)** C, A, D, B

P(1) starts the chain. The step from k to k + 1 keeps it going.

</details>

**Q24.** *Combinations.* Read the assertion and the reason, then choose.

- **Assertion A:** C(20, 17) = C(20, 3).
- **Reason R:** C(n, r) = C(n, r + 1) for all n and r.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

Choosing 17 things to take is the same as choosing 3 to leave: C(n, r) = C(n, n − r). R fails for C(4, 1) = 4 and C(4, 2) = 6.

</details>

## 4. Probability

[Read this topic](../paper-2/unit-01/04-probability.md) before you try questions 25 to 28.

**Q25.** *Sample space.* Two dice are thrown. What is the chance that the sum is 9?

- (A) 5/36
- (B) 1/6
- (C) 1/9
- (D) 1/12

<details><summary>Show answer</summary>

**(C)** 1/9

(3,6), (4,5), (5,4), (6,3): 4 of 36.

</details>

**Q26.** *Events.* Which statements are true?

- **A.** If A and B exclude each other, P(A ∪ B) = P(A) + P(B)
- **B.** Events that exclude each other are always independent
- **C.** P(not A) = 1 − P(A)
- **D.** If A and B are independent, P(A ∩ B) = P(A) × P(B)

Options:

- (A) A and C only
- (B) C and D only
- (C) A only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(D)** A, C and D only

If one excludes the other, knowing A tells you a lot about B: they are dependent.

</details>

**Q27.** *Bayes.* 30% of e-mails are spam. A word occurs in 40% of the spam and in 10% of the other mails. A mail has this word. What is the chance that it is spam?

- (A) 12/19
- (B) 2/5
- (C) 4/5
- (D) 3/10

<details><summary>Show answer</summary>

**(A)** 12/19

0.12/(0.12 + 0.07) = 12/19 ≈ 0.63.

</details>

**Q28.** *Expected value.* A game pays ₹60 with the chance 1/4 and nothing otherwise. A ticket costs ₹20. What is the average result for each game?

- (A) A gain of ₹5
- (B) A loss of ₹5
- (C) Zero
- (D) A gain of ₹40

<details><summary>Show answer</summary>

**(B)** A loss of ₹5

60/4 − 20 = 15 − 20 = −5.

</details>

## 5. Group theory

[Read this topic](../paper-2/unit-01/05-group-theory.md) before you try questions 29 to 36.

**Q29.** *Structures.* Match each structure with what it adds to the one before.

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

**Q30.** *Lagrange.* A group has 24 elements. Which can **not** be the size of a subgroup?

- (A) 9
- (B) 12
- (C) 8
- (D) 6

<details><summary>Show answer</summary>

**(A)** 9

The size of a subgroup must divide 24.

</details>

**Q31.** *Order of an element.* What is the order of 3 in the group of the numbers 1 to 6 under multiplication mod 7?

- (A) 2
- (B) 7
- (C) 3
- (D) 6

<details><summary>Show answer</summary>

**(D)** 6

The powers are 3, 2, 6, 4, 5, 1. It takes six steps to reach 1, so 3 generates the group.

</details>

**Q32.** *Fields.* Read the assertion and the reason, then choose.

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

**Q33.** *Direct product.* Which group is cyclic?

- (A) Z₆ × Z₉
- (B) Z₄ × Z₉
- (C) Z₂ × Z₈
- (D) Z₄ × Z₆

<details><summary>Show answer</summary>

**(B)** Z_m × Z_n is cyclic exactly when gcd(m, n) = 1. Only 4 and 9 have no common factor above 1.

</details>

**Q34.** *Integral domain.* Which ring is an integral domain but not a field?

- (A) All 2 × 2 real matrices
- (B) Z₇
- (C) Z₆
- (D) The integers Z

<details><summary>Show answer</summary>

**(D)** In Z, ab = 0 forces a = 0 or b = 0, but 2 has no inverse. Z₆ has zero divisors (2·3 = 0), Z₇ is a field, and matrix multiplication is not commutative and has zero divisors.

</details>

**Q35.** *Automorphism.* How many automorphisms does a cyclic group of order 12 have?

- (A) 2
- (B) 4
- (C) 12
- (D) 6

<details><summary>Show answer</summary>

**(B)** An automorphism sends a generator to a generator, so the number is φ(12) = 4 (generators 1, 5, 7, 11).

</details>

**Q36.** *Quotient group.* H is the subgroup of Z₂₄ generated by 4. The order of the quotient group Z₂₄/H is

- (A) 20
- (B) 6
- (C) 4
- (D) 8

<details><summary>Show answer</summary>

**(C)** H = {0, 4, 8, 12, 16, 20} has 6 elements, and 24/6 = 4.

</details>

## 6. Graph theory

[Read this topic](../paper-2/unit-01/06-graph-theory.md) before you try questions 37 to 42.

**Q37.** *Handshaking.* A simple graph has the degrees 4, 3, 3, 2, 2, 2. How many edges has it?

- (A) 6
- (B) 8
- (C) 16
- (D) 9

<details><summary>Show answer</summary>

**(B)** 8

The sum 16 counts each edge twice.

</details>

**Q38.** *Euler and Hamilton.* Which statements are true for connected graphs?

- **A.** All degrees even: there is an Euler circuit
- **B.** Exactly two odd degrees: there is an Euler path
- **C.** A Hamilton circuit uses every edge once
- **D.** K₅ has both an Euler and a Hamilton circuit

Options:

- (A) B only
- (B) A, B and D only
- (C) A, C and D only
- (D) A only

<details><summary>Show answer</summary>

**(B)** A, B and D only

Hamilton visits every **vertex** once. Euler uses every **edge** once.

</details>

**Q39.** *Planar limit.* What is the largest number of edges of a simple planar graph with 7 vertices?

- (A) 12
- (B) 21
- (C) 14
- (D) 15

<details><summary>Show answer</summary>

**(D)** 15

3V − 6 = 15.

</details>

**Q40.** *Bipartite.* Which graph is bipartite?

- (A) A cycle with 5 vertices
- (B) K₄
- (C) A cycle with 8 vertices
- (D) K₃

<details><summary>Show answer</summary>

**(C)** A cycle with 8 vertices

A graph is bipartite exactly when it has no cycle of odd length.

</details>

**Q41.** *Prefix code.* Which set of codewords is a prefix code?

- (A) {1, 10, 00}
- (B) {0, 01, 11}
- (C) {0, 10, 110, 111}
- (D) {00, 0, 11}

<details><summary>Show answer</summary>

**(C)** No codeword may begin another. In the other sets, 0 begins 01, 1 begins 10 and 0 begins 00.

</details>

**Q42.** *Cut-set.* In a connected graph, the number of edges common to a cut-set and a circuit is always

- (A) Odd
- (B) At least two
- (C) Exactly one
- (D) Even

<details><summary>Show answer</summary>

**(D)** A circuit that crosses from one side to the other must come back, so it crosses an even number of times. The number may be zero.

</details>

## 7. Boolean algebra

[Read this topic](../paper-2/unit-01/07-boolean-algebra.md) before you try questions 43 to 46.

**Q43.** *Dual.* What is the dual of x · (y + 1)?

- (A) x + (y · 0)
- (B) x′ + (y′ · 0)
- (C) x + (y + 1)
- (D) x · (y · 0)

<details><summary>Show answer</summary>

**(A)** x + (y · 0)

Change · and +, and change 0 and 1. The letters stay as they are.

</details>

**Q44.** *Number of functions.* How many Boolean functions of 2 variables are there?

- (A) 256
- (B) 16
- (C) 4
- (D) 8

<details><summary>Show answer</summary>

**(B)** 16

There are 4 rows, each with 0 or 1: 2⁴.

</details>

**Q45.** *Canonical form.* In the full sum of products, how many minterms has f(x, y, z) = x + y′z?

- (A) 5
- (B) 6
- (C) 4
- (D) 2

<details><summary>Show answer</summary>

**(A)** 5

x covers 4 rows. y′z adds 001, because 101 is already covered.

</details>

**Q46.** *Complete sets.* Which sets are functionally complete on their own?

- **A.** {NAND}
- **B.** {NOR}
- **C.** {AND, NOT}
- **D.** {AND, OR}

Options:

- (A) B and C only
- (B) All of them
- (C) A, B and C only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(C)** A, B and C only

Without some kind of NOT, the constant 0 on all inputs can never give 1.

</details>

## 8. Optimization

[Read this topic](../paper-2/unit-01/08-optimization.md) before you try questions 47 to 54.

**Q47.** *Graph method.* Maximise 5x + 4y with x + y ≤ 6, 2x + y ≤ 8 and x, y ≥ 0. What is the largest value?

- (A) 20
- (B) 30
- (C) 24
- (D) 26

<details><summary>Show answer</summary>

**(D)** 26

Corners: (0, 6) 24, (4, 0) 20, (2, 4) 26.

</details>

**Q48.** *PERT time.* The optimistic, likely and pessimistic times are 4, 7 and 16 days. What is the expected time?

- (A) 9 days
- (B) 10 days
- (C) 8 days
- (D) 7 days

<details><summary>Show answer</summary>

**(C)** 8 days

(4 + 4 × 7 + 16)/6 = 48/6 = 8.

</details>

**Q49.** *Methods.* Match each problem with its usual method.

| | List I | | List II |
|---|---|---|---|
| **A** | Assignment | **I** | Simplex method |
| **B** | First solution of a transportation problem | **II** | Vogel's method |
| **C** | Whole-number solution | **III** | Hungarian method |
| **D** | Linear problem with many variables | **IV** | Branch and bound |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-IV, B-II, C-I, D-III
- (C) A-III, B-I, C-IV, D-II
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(D)** A-III, B-II, C-IV, D-I

The MODI method then improves the first transportation solution.

</details>

**Q50.** *Critical path.* A (3 days) comes first. B (5) and C (2) follow A. D (4) follows B and C. How long does the project take, and what is the slack of C?

- (A) 12 days, 3 days
- (B) 12 days, 2 days
- (C) 9 days, 3 days
- (D) 14 days, 0 days

<details><summary>Show answer</summary>

**(A)** 12 days, 3 days

A–B–D takes 3 + 5 + 4 = 12. C needs 2 days in a gap of 5.

</details>

**Q51.** *Dual simplex.* In the dual simplex method, which choice is made first at each step?

- (A) The entering variable, from the largest right side
- (B) An artificial variable to be removed
- (C) The leaving variable, from the most negative right side
- (D) The entering variable, from the smallest ratio of right sides

<details><summary>Show answer</summary>

**(C)** Dual simplex starts from an infeasible table that already meets the optimality test. The leaving row is chosen first and the entering column by a ratio test.

</details>

**Q52.** *Sensitivity analysis.* At the optimum of a linear program, a resource constraint has slack 7. Its shadow price is

- (A) 1/7
- (B) 1
- (C) 0
- (D) 7

<details><summary>Show answer</summary>

**(C)** One more unit of a resource that is not fully used adds nothing to the objective. This is complementary slackness.

</details>

**Q53.** *Crashing a project.* A project has one critical path. Two of its activities can be shortened: P at ₹300 a day and Q at ₹200 a day (Q by up to 3 days). Indirect cost is ₹250 a day. No other path becomes critical. If the project is shortened by 2 days at the least cost, total cost

- (A) Falls by ₹100
- (B) Falls by ₹500
- (C) Rises by ₹100
- (D) Rises by ₹400

<details><summary>Show answer</summary>

**(A)** Shorten the cheaper activity Q: extra direct cost 2 × 200 = ₹400. Indirect cost saved 2 × 250 = ₹500. Net saving ₹100.

</details>

**Q54.** *Resource levelling.* Resource levelling in a project network mainly works by

- (A) Shifting non-critical activities within their float
- (B) Shortening every critical activity
- (C) Raising the number of workers each day
- (D) Removing dummy activities

<details><summary>Show answer</summary>

**(A)** Moving activities that have float smooths the daily demand without changing the project time.

</details>
