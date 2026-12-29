# Unit 1: Discrete Structures and Optimization

[Paper 2](README.md)

## Topics

| Topic | Practice questions | Asked in past papers |
|---|---|---|
| [1. Mathematical logic](unit-01/01-mathematical-logic.md) | 8 | 43 |
| [2. Sets and relations](unit-01/02-sets-and-relations.md) | 8 | 30 |
| [3. Counting and induction](unit-01/03-counting-and-induction.md) | 8 | 30 |
| [4. Probability](unit-01/04-probability.md) | 4 | 11 |
| [5. Group theory](unit-01/05-group-theory.md) | 8 | 15 |
| [6. Graph theory](unit-01/06-graph-theory.md) | 6 | 27 |
| [7. Boolean algebra](unit-01/07-boolean-algebra.md) | 4 | 8 |
| [8. Optimization](unit-01/08-optimization.md) | 8 | 26 |

The last column counts questions in 19 papers, December 2016 to June 2026.

## Revision notes

The whole unit in short form. Use it after 1 day, 7 days and 30 days.

### Syllabus checklist

- [ ] Mathematical logic: propositional and predicate logic, equivalences, normal forms, quantifiers, inference
- [ ] Sets and relations: set operations, equivalence relations, partial orders
- [ ] Counting, induction, discrete probability: pigeonhole, permutations, combinations, inclusion-exclusion, Bayes
- [ ] Group theory: groups, subgroups, semigroups, cosets, Lagrange, homomorphism, isomorphism, rings, fields
- [ ] Graph theory: types, Euler and Hamilton paths, planar graphs, trees, cut sets, flows
- [ ] Boolean algebra
- [ ] Optimization: linear programming, integer programming, transportation, assignment, PERT-CPM
- [ ] Further topics named in the official syllabus

Compared with the official UGC NET syllabus PDF (code 87) on 26 December 2026.

### Concept notes

#### Propositional logic

A **proposition** is a statement that is either true or false.

| p | q | p ∧ q | p ∨ q | p ⊕ q | p → q | p ↔ q |
|---|---|---|---|---|---|---|
| T | T | T | T | F | T | T |
| T | F | F | T | T | **F** | F |
| F | T | F | T | T | T | F |
| F | F | F | F | F | T | T |

p → q is false only when p is true and q is false.

**Key equivalences**

- p → q ≡ ¬p ∨ q ≡ ¬q → ¬p (contrapositive)
- ¬(p → q) ≡ p ∧ ¬q
- De Morgan: ¬(p ∧ q) ≡ ¬p ∨ ¬q; ¬(p ∨ q) ≡ ¬p ∧ ¬q
- Absorption: p ∨ (p ∧ q) ≡ p

The *converse* q → p and the *inverse* ¬p → ¬q are equivalent to each other, not to the original.

**Tautology:** always true. **Contradiction:** always false. **Contingency:** neither. **Satisfiable:** true for at least one assignment.

**Normal forms:** DNF is an OR of ANDs; CNF is an AND of ORs. *Principal* DNF uses full minterms (rows that are true); principal CNF uses full maxterms (rows that are false).

{NAND} alone and {NOR} alone are functionally complete. So is {∧, ¬}. {∧, ∨} is not complete, because it can never produce negation.

#### Predicate logic

- ∀x P(x): for every x. ∃x P(x): for at least one x.
- ¬∀x P ≡ ∃x ¬P. ¬∃x P ≡ ∀x ¬P.
- "All cats are black": ∀x (Cat(x) **→** Black(x)). "Some cat is black": ∃x (Cat(x) **∧** Black(x)).
- ∃y ∀x P(x, y) implies ∀x ∃y P(x, y), but **not** the reverse. "One person is loved by all" is stronger than "everyone loves someone".
- ∀ distributes over ∧; ∃ distributes over ∨. In general ∀x(P ∨ Q) is not ∀xP ∨ ∀xQ.

**Prenex normal form:** all quantifiers at the front. **Skolemisation** removes ∃.

**Inference:** modus ponens, modus tollens, hypothetical syllogism, disjunctive syllogism, resolution: from (p ∨ q) and (¬p ∨ r) get (q ∨ r).

#### Sets and relations

A set of n elements has 2ⁿ subsets. A relation on A is a subset of A × A.

| Property | Meaning | Matrix |
|---|---|---|
| Reflexive | (a, a) for every a | Diagonal all 1 |
| Irreflexive | (a, a) for no a | Diagonal all 0 |
| Symmetric | (a, b) gives (b, a) | Symmetric matrix |
| Antisymmetric | (a, b) and (b, a) give a = b | No mirrored pair of 1s |
| Asymmetric | (a, b) forbids (b, a) | Antisymmetric and irreflexive |
| Transitive | (a, b), (b, c) give (a, c) | |

- **Equivalence relation:** reflexive, symmetric, transitive. It *partitions* the set into classes. The number of equivalence relations on n elements is the **Bell number**: 1, 2, 5, 15, 52.
- **Partial order:** reflexive, antisymmetric, transitive. Drawn as a **Hasse diagram** (no loops, no transitive edges). *Total order:* any two elements are comparable.
- **Lattice:** a poset in which every pair has a least upper bound (join) and a greatest lower bound (meet). *Maximal* means nothing is above; *greatest* means above everything (at most one).
- A **Boolean lattice** is distributive and complemented, with 2ⁿ elements if finite. The divisors of n under divisibility form a Boolean algebra only when n is **square-free**.

**Closures:** reflexive (add diagonal), symmetric (add R⁻¹), transitive (Warshall's algorithm, O(n³)).

**Functions** from m elements to n elements: total nᵐ. *One-to-one:* n!/(n − m)! for m ≤ n. *Onto:* by inclusion-exclusion. *Bijection:* n! when m = n.

#### Counting

- Product rule and sum rule.
- P(n, r) = n!/(n − r)!; C(n, r) = n!/(r!(n − r)!).
- Arrangements with repetition: n!/(p! q! …).
- **Stars and bars:** non-negative solutions of x₁ + … + x_k = n are C(n + k − 1, k − 1). Positive solutions: C(n − 1, k − 1).
- Circular arrangements: (n − 1)!.
- **Pigeonhole:** n objects in k boxes put at least ⌈n/k⌉ in some box.
- **Inclusion-exclusion:** |A ∪ B| = |A| + |B| − |A ∩ B|.
- **Derangements:** Dₙ = n! Σ(−1)ᵏ/k!. Values: D₁ = 0, D₂ = 1, D₃ = 2, D₄ = 9, D₅ = 44.

**Induction:** prove a base case, assume P(k), prove P(k + 1). *Strong* induction assumes all cases up to k.

#### Probability

- P(A ∪ B) = P(A) + P(B) − P(A ∩ B). P(A|B) = P(A ∩ B)/P(B).
- **Independent:** P(A ∩ B) = P(A)P(B). **Mutually exclusive:** P(A ∩ B) = 0. Events with positive probability cannot be both.
- **Bayes:** P(A|B) = P(B|A)P(A)/P(B).
- Expected value E(X) = Σ x p(x). It is linear even for dependent variables. Var(X) = E(X²) − E(X)².

| Distribution | Mean | Variance |
|---|---|---|
| Binomial (n, p) | np | np(1 − p) |
| Poisson (λ) | λ | λ |
| Geometric (trials to first success) | 1/p | (1 − p)/p² |

#### Group theory

| Structure | Closure | Associative | Identity | Inverse | Commutative |
|---|---|---|---|---|---|
| Semigroup | Yes | Yes | | | |
| Monoid | Yes | Yes | Yes | | |
| Group | Yes | Yes | Yes | Yes | |
| Abelian group | Yes | Yes | Yes | Yes | Yes |

- **Order of a group:** number of elements. **Order of an element a:** smallest positive k with aᵏ = e.
- **Lagrange:** the order of a subgroup divides the order of a finite group. The converse is not always true.
- A group of **prime order** is cyclic and abelian. Every cyclic group is abelian; an abelian group need not be cyclic (Klein four-group).
- A cyclic group of order n has **φ(n)** generators and exactly one subgroup for every divisor of n.
- **Cosets** of H partition G; there are |G|/|H| of them (the *index*). **Normal** subgroup: left and right cosets agree. All subgroups of an abelian group are normal.
- **Homomorphism:** f(ab) = f(a)f(b). **Isomorphism:** a bijective homomorphism. The *kernel* is normal.
- **Ring:** abelian group under +, semigroup under ×, with distributive laws. **Field:** commutative ring with unity in which every non-zero element has an inverse. Zₙ is a field exactly when n is **prime**. Finite fields have pᵏ elements.

#### Graph theory

- **Handshaking:** sum of degrees = 2|E|. So the number of odd-degree vertices is even.
- Kₙ has n(n − 1)/2 edges. K_{m,n} has mn. A simple graph on n labelled vertices: 2^(n(n−1)/2) possibilities.
- **Bipartite:** no odd cycle; 2-colourable.

| Euler (edges once) | Hamilton (vertices once) |
|---|---|
| Circuit: connected and all degrees even | No simple necessary and sufficient test |
| Path but no circuit: exactly 2 odd vertices | Dirac: n ≥ 3 and every degree ≥ n/2 is *sufficient* |
| Easy to test | NP-complete to decide |

- **Planar:** Euler's formula **V − E + F = 2** for a connected plane graph; with C components, V − E + F = 1 + C. For a simple graph with V ≥ 3: E ≤ 3V − 6; without triangles: E ≤ 2V − 4.
- **Kuratowski:** planar if and only if it has no subdivision of K₅ or K₃,₃.
- **Tree:** connected, no cycle, n − 1 edges. **Cayley:** Kₙ has n^(n−2) labelled spanning trees. A full m-ary tree with i internal nodes has mi + 1 vertices and (m − 1)i + 1 leaves.
- **Chromatic number:** Kₙ: n; even cycle: 2; odd cycle: 3; a tree with an edge: 2; planar: ≤ 4.
- Vertex connectivity ≤ edge connectivity ≤ minimum degree.
- **Max-flow min-cut:** the maximum flow equals the minimum cut capacity.

#### Boolean algebra

- x + x = x, x·x = x, x + x' = 1, x + xy = x, x + x'y = x + y.
- Consensus: xy + x'z + yz = xy + x'z.
- *Dual:* exchange + and ·, 0 and 1.
- n variables: 2ⁿ minterms and **2^(2ⁿ)** functions. Self-dual functions: 2^(2^(n−1)).
- **K-map:** group 1, 2, 4, 8 … cells, wrap edges, use don't cares only when they help. *Prime implicant:* cannot be enlarged. *Essential:* covers a 1 that no other prime implicant covers.

#### Linear programming

Maximise Z = cx subject to Ax ≤ b, x ≥ 0. The feasible region is **convex**, and if an optimum exists, one lies at a **corner**.

**Simplex:** begin at a basic feasible solution, move to a better neighbour, stop when no improvement is possible.

| Situation | Sign |
|---|---|
| Infeasible | An artificial variable stays positive at the end |
| Unbounded | Entering column has no positive entry |
| Alternative optima | A non-basic variable has zero net evaluation |
| Degenerate | A basic variable equals zero |

- ≤ adds a **slack**; ≥ subtracts a **surplus** and adds an artificial variable; = adds an artificial variable. Methods: Big-M, two-phase.

**Duality:** a max problem with m constraints and n variables has a min dual with n constraints and m variables. Dual of the dual is the primal. If both are feasible, optimal values are equal. If one is unbounded, the other is infeasible. An unrestricted primal variable corresponds to an *equality* in the dual.

**Integer programming:** branch and bound; Gomory cutting planes. The LP relaxation gives an upper bound for a maximisation problem.

#### Transportation and assignment

- Balanced if total supply = total demand; otherwise add a dummy.
- m sources and n destinations: a non-degenerate basic solution has **m + n − 1** allocations.
- Starting solution: north-west corner, least cost, **Vogel's approximation** (usually the best start). Optimality: **MODI** (u-v) or stepping stone.
- **Assignment** (n × n): special transportation problem. **Hungarian method:** subtract row minima, subtract column minima, cover zeros with the fewest lines; if there are n lines, assign.

#### PERT and CPM

| CPM | PERT |
|---|---|
| Activity-oriented, known times | Event-oriented, uncertain times |
| One time estimate | Three: optimistic a, most likely m, pessimistic b |
| Cost-time trade-off (crashing) | Probability of completion |

- Forward pass: earliest times (take the **max**). Backward pass: latest times (take the **min**).
- **Total float** = LS − ES. The critical path has zero float and is the **longest** path; it gives the shortest project time.
- **Free float** = delay that does not affect the next activity's earliest start.
- **Resource levelling:** smooth resource use, possibly extending the project; *smoothing* uses floats only.

#### Further topics named in the official syllabus

**Algebraic structures**

- **Integral domain:** commutative ring with unity and no zero divisors (ab = 0 forces a = 0 or b = 0). Example: the integers. Every field is an integral domain; every *finite* integral domain is a field.
- **Automorphism:** an isomorphism from a structure to itself. Example: x → −x on (Z, +).
- **Direct product** G × H: pairs with component-wise operation; order |G|·|H|. Z_m × Z_n is cyclic if and only if gcd(m, n) = 1.
- **Quotient group** G/N: cosets of a *normal* subgroup N; order |G|/|N|. First isomorphism theorem: G/ker f ≅ image of f.
- **Applications:** error-correcting (group) codes, cryptography, symmetry and counting (Burnside).

**Graphs and trees**

- **Multigraph:** parallel edges allowed. **Weighted graph:** edges have costs; shortest paths by Dijkstra (see Unit 7).
- **Rooted tree:** one vertex is the root, giving parent, child, level. **Prefix code:** no codeword is the beginning of another; it corresponds to leaves of a binary tree. Huffman's algorithm gives an optimal one.
- **Cut-set:** a *minimal* set of edges whose removal disconnects the graph. Every cut-set shares at least one edge with every spanning tree, and an even number of edges with every circuit. A **bridge** is a single-edge cut-set; a **cut vertex** disconnects the graph when removed.

**Dual simplex:** used when the solution is *optimal-looking but infeasible* (some right side is negative). First choose the **leaving** row (most negative right side), then the entering column by the ratio test. Ordinary simplex keeps feasibility and moves to optimality; dual simplex keeps optimality and moves to feasibility.

**Sensitivity analysis:** how far can a cost or a right side change before the optimal basis changes? The **shadow price** of a constraint is the change in Z for one more unit of its resource. A constraint that is not tight has shadow price 0 (*complementary slackness*).

*Example.* In solved example 7 (Max 3x + 5y), the optimum (2, 6) leaves x ≤ 4 slack, so its shadow price is **0**. Dual prices for 2y ≤ 12 and 3x + 2y ≤ 18 are **3/2** and **1**. Check: 12 × 1.5 + 18 × 1 = 36.

**Network diagrams:** *activity on arrow* may need **dummy** activities (zero time) to show dependence; *activity on node* does not. Number events so that every arrow goes from a smaller to a larger number.

**Project cost:** direct cost rises when activities are shortened; indirect cost falls. The minimum of their sum is the **optimum duration**. Crash the *critical* activity with the lowest cost slope first, then check whether a new path has become critical.

### Comparison to remember

| Equivalence relation | Partial order |
|---|---|
| Symmetric | Antisymmetric |
| Gives classes | Gives a hierarchy |

### Formulas

| Quantity | Formula |
|---|---|
| Relations on n elements | 2^(n²) |
| Reflexive | 2^(n² − n) |
| Symmetric | 2^(n(n+1)/2) |
| Antisymmetric | 2ⁿ · 3^(n(n−1)/2) |
| Reflexive and symmetric | 2^(n(n−1)/2) |
| Onto functions m to n | Σ (−1)ᵏ C(n, k)(n − k)ᵐ |
| Catalan number | C(2n, n)/(n + 1): 1, 1, 2, 5, 14, 42 |
| PERT expected time | (a + 4m + b)/6 |
| PERT variance | ((b − a)/6)² |
| Crash cost slope | (crash cost − normal cost)/(normal time − crash time) |

Linear recurrence aₙ = c₁aₙ₋₁ + c₂aₙ₋₂: solve r² = c₁r + c₂. Distinct roots: Ar₁ⁿ + Br₂ⁿ. Repeated root: (A + Bn)rⁿ.

### Solved examples

**1. Stars and bars.** x + y + z = 10, all ≥ 0: C(12, 2) = **66**. All ≥ 1: C(9, 2) = **36**.

**2. Onto functions** from 4 elements to 3: 3⁴ − 3·2⁴ + 3·1 = 81 − 48 + 3 = **36**.

**3. Inclusion-exclusion.** Integers 1 to 100 divisible by 2 or 5: 50 + 20 − 10 = **60**.

**4. Bayes.** 1% have a disease; the test detects 90% and gives 5% false positives. P(D|+) = 0.009/(0.009 + 0.0495) = **0.154**. A positive result still means only about 15%.

**5. Planar graph.** Connected, 10 vertices, 15 edges: F = 2 − 10 + 15 = **7**.

**6. Recurrence.** aₙ = 5aₙ₋₁ − 6aₙ₋₂, a₀ = 1, a₁ = 4. Roots 2, 3. A + B = 1, 2A + 3B = 4, so B = 2, A = −1. aₙ = **2·3ⁿ − 2ⁿ**. Check: a₂ = 18 − 4 = 14 = 5·4 − 6·1.

**7. LPP.** Max Z = 3x + 5y; x ≤ 4, 2y ≤ 12, 3x + 2y ≤ 18, x, y ≥ 0. Corners: (0,0) 0; (4,0) 12; (4,3) 27; (2,6) **36**; (0,6) 30. Optimum **36 at (2, 6)**.

**8. PERT.** a = 2, m = 5, b = 14: (2 + 20 + 14)/6 = **6**; variance (12/6)² = **4**.

**9. Critical path.** A(3) start; B(4) after A; C(2) after A; D(5) after B; E(6) after C; F(2) after D, E.
A-B-D-F = 14; A-C-E-F = 13. Critical path **A-B-D-F, 14**. Total float of C and E is **1**.

**10. Assignment.** Costs, rows as workers: [9 2 7], [6 4 3], [5 8 1]. Try 2 + 6 + 1 = **9**, which is minimum (alternatives: 9+4+1 = 14, 2+3+5 = 10, 7+4+5 = 16, 9+3+8 = 20, 7+6+8 = 21).

### Common traps

- Antisymmetric is not "not symmetric". A relation may be both (for example equality) or neither.
- ∀ goes with →, ∃ goes with ∧.
- E ≤ 3V − 6 is necessary, not sufficient, for planarity.
- The empty relation on a non-empty set is symmetric and transitive but not reflexive.
- The critical path is the longest path, not the shortest.
- Exclusive events are not independent (if both have positive probability).

### Memory aids

- Equivalence = **RST**. Partial order = **RAT**.
- Forward pass **max**, backward pass **min**.

### Quick revision

- p → q is false only for T → F.
- Bell: 1, 2, 5, 15, 52. Catalan: 1, 1, 2, 5, 14, 42. Derangements: 0, 1, 2, 9, 44.
- Euler circuit: all degrees even.
- Prime-order groups are cyclic; φ(n) generators.
- Tree: n − 1 edges; nⁿ⁻² labelled trees.
- LP optimum at a corner; m + n − 1 allocations.
- PERT: (a + 4m + b)/6.

## Unit test

25 original questions on the whole unit. Give yourself 30 minutes. They are not previous-year questions.

**Q1.** The proposition p → q is logically equivalent to

- (A) q → p
- (B) p ∨ ¬q
- (C) ¬p → ¬q
- (D) ¬p ∨ q

**Q2.** The number of relations on a 3-element set that are reflexive is

- (A) 256
- (B) 512
- (C) 8
- (D) 64

**Q3.** Which formula correctly states "Every student has passed some course"?

- (A) ∃x (S(x) → ∀y (C(y) ∧ P(x, y)))
- (B) ∃y ∀x (S(x) ∧ C(y) ∧ P(x, y))
- (C) ∀x (S(x) → ∃y (C(y) ∧ P(x, y)))
- (D) ∀x (S(x) ∧ ∃y (C(y) ∧ P(x, y)))

**Q4.** How many non-negative integer solutions does x + y + z + w = 8 have?

- (A) 165
- (B) 35
- (C) 56
- (D) 330

**Q5.** The number of equivalence relations on a set of 4 elements is

- (A) 14
- (B) 15
- (C) 16
- (D) 24

**Q6.** In how many ways can 5 letters be placed in 5 addressed envelopes so that none is correct?

- (A) 44
- (B) 120
- (C) 45
- (D) 53

**Q7.** A connected planar graph has 12 vertices and 20 edges. The number of regions is

- (A) 12
- (B) 8
- (C) 10
- (D) 9

**Q8.** A connected graph has an Euler path but no Euler circuit when the number of odd-degree vertices is

- (A) 4
- (B) 1
- (C) 0
- (D) 2

**Q9.** The number of generators of a cyclic group of order 20 is

- (A) 10
- (B) 20
- (C) 6
- (D) 8

**Q10.** G is a group of order 35. Which can NOT be the order of a subgroup?

- (A) 1
- (B) 5
- (C) 15
- (D) 7

**Q11.** **Assertion (A):** Every group of prime order is abelian.<br>
**Reason (R):** Every group of prime order is cyclic, and every cyclic group is abelian.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

**Q12.** **Assertion (A):** A relation that is not symmetric must be antisymmetric.<br>
**Reason (R):** Antisymmetry means that (a, b) and (b, a) in R together imply a = b.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

**Q13.** Which set of divisors, ordered by divisibility, is a Boolean algebra?

- (A) Divisors of 18
- (B) Divisors of 30
- (C) Divisors of 12
- (D) Divisors of 16

**Q14.** The number of Boolean functions of 3 variables is

- (A) 64
- (B) 16
- (C) 256
- (D) 8

**Q15.** A basic non-degenerate solution of a transportation problem with 4 sources and 5 destinations has

- (A) 7 allocations
- (B) 9 allocations
- (C) 20 allocations
- (D) 8 allocations

**Q16.** For an activity, optimistic, most likely and pessimistic times are 3, 6 and 15 days. The expected time and variance are

- (A) 6 and 12
- (B) 7 and 4
- (C) 7 and 2
- (D) 8 and 4

**Q17.** If a primal linear program is unbounded, its dual is

- (A) Unbounded
- (B) Optimal with the same value
- (C) Infeasible
- (D) Degenerate but optimal

**Q18.** Match the condition with the graph.<br>
I. All degrees even and connected, II. No odd cycle, III. Connected with n-1 edges, IV. Contains a subdivision of K₅<br>
a. Tree, b. Non-planar, c. Eulerian, d. Bipartite

- (A) I-d, II-c, III-a, IV-b
- (B) I-c, II-a, III-d, IV-b
- (C) I-c, II-d, III-a, IV-b
- (D) I-c, II-d, III-b, IV-a

**Q19.** Two fair dice are thrown. Given that the sum is 8, the probability that one die shows 3 is

- (A) 2/5
- (B) 1/18
- (C) 2/11
- (D) 1/3

**Q20.** The minimum number of students needed to be sure that at least 4 were born in the same month is

- (A) 48
- (B) 37
- (C) 36
- (D) 13

**Q21.** The number of onto functions from a set of 5 elements to a set of 2 elements is

- (A) 30
- (B) 25
- (C) 32
- (D) 10

**Q22.** The solution of aₙ = 4aₙ₋₁ - 4aₙ₋₂ with a₀ = 1, a₁ = 4 is

- (A) 2ⁿ + n
- (B) 4ⁿ
- (C) (1 + n)2ⁿ
- (D) (1 + 2n)2ⁿ

**Q23.** In a CPM network, an activity has earliest start 6, latest start 9 and duration 4. Its total float is

- (A) 7
- (B) 3
- (C) 0
- (D) 4

**Q24.** The chromatic number of a cycle with 7 vertices is

- (A) 7
- (B) 2
- (C) 4
- (D) 3

**Q25.** Which statements are correct?<br>
I. (Z₇, +, ×) is a field.<br>
II. (Z₆, +, ×) is a field.<br>
III. Every field is an integral domain.

- (A) I, II and III
- (B) II and III only
- (C) I and II only
- (D) I and III only

### Answer key

<details>
<summary>Show answers</summary>

1. **(D)** Both are false only for p true, q false. q → p is the converse and ¬p → ¬q the inverse.
2. **(D)** 2^(9-3) = 64. The value 512 counts all relations.
3. **(C)** The universal quantifier uses an implication. The form with ∀ and ∧ claims that everything is a student.
4. **(A)** C(11, 3) = 165. C(7, 3) = 35 counts positive solutions.
5. **(B)** It is the Bell number B₄ = 15. The value 14 is a Catalan number.
6. **(A)** D₅ = 44. All arrangements number 120.
7. **(C)** F = 2 - 12 + 20 = 10, including the outer region.
8. **(D)** With 0 there is a circuit. One is impossible because the number of odd vertices is even.
9. **(D)** φ(20) = 20×(1/2)×(4/5) = 8. The value 6 is the number of subgroups (divisors of 20).
10. **(C)** By Lagrange, the order must divide 35. 15 does not.
11. **(A)** By Lagrange, any non-identity element generates the group, so it is cyclic and therefore abelian.
12. **(D)** {(1,2),(2,1),(2,3)} is neither symmetric nor antisymmetric, so A is false. R is the definition.
13. **(B)** 30 = 2×3×5 is square-free. The others contain a repeated prime, so some elements have no complement.
14. **(C)** 2^(2³) = 256. The value 8 is the number of minterms.
15. **(D)** m+n-1 = 8. The value 20 is the number of cells.
16. **(B)** (3+24+15)/6 = 7 and (12/6)² = 4. The value 2 is the standard deviation, and 8 is the simple mean.
17. **(C)** By weak duality any feasible dual solution would bound the primal, so none can exist.
18. **(C)** These are the standard characterisations of the four classes.
19. **(A)** Sum 8: (2,6),(3,5),(4,4),(5,3),(6,2). Two of five contain a 3.
20. **(B)** 12×3 + 1 = 37. With 36, each month could have exactly three.
21. **(A)** 2⁵ - 2 = 30, since the two constant functions are not onto.
22. **(C)** The repeated root is 2, so aₙ = (A+Bn)2ⁿ with A = 1 and 2(1+B) = 4, B = 1. Check: a₂ = 12 = 16 - 4.
23. **(B)** Total float = LS - ES = 3. The activity is therefore not critical.
24. **(D)** Odd cycles need three colours. Two suffice only for even cycles.
25. **(D)** In Z₆, 2×3 = 0, so it has zero divisors. Zₙ is a field only for prime n.

</details>
