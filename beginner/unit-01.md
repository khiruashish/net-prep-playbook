# Unit 1 from zero: Discrete Structures and Optimization

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/01-discrete-structures-optimization.md)

## Mathematical logic

*Rules for deciding if a statement is true: propositions, quantifiers (“for all”, “there exists”), normal forms, inference*

A **proposition** is a sentence that is either true or false. "Delhi is in India" is one. "Close the door" is not. Logic joins propositions with small words and tells us when the whole is true.

- **NOT p (¬p):** the opposite of p.
- **p AND q (p ∧ q):** true only when both are true.
- **p OR q (p ∨ q):** true when at least one is true.
- **p → q (if p then q):** false in only one case: p is true but q is false. Think of a promise: "If it rains, I will bring an umbrella" is broken only if it rains and you bring none.
- **p ↔ q:** true when both match.

A **tautology** is always true (p ∨ ¬p). A **contradiction** is always false (p ∧ ¬p). A **predicate** has a blank to fill, like "x is even". **∀x** means "for every x" and **∃x** means "there is at least one x".

**Normal forms** are standard shapes. **CNF** is ORs joined by AND. **DNF** is ANDs joined by OR.

**Rules of inference:** Modus ponens: from p and p → q, get q. Modus tollens: from ¬q and p → q, get ¬p.

**Worked example.** Rewrite "not everyone passed". ¬∀x Pass(x) becomes ∃x ¬Pass(x): at least one person did not pass. When NOT moves inside, ∀ becomes ∃, and ∃ becomes ∀.

**Exam tip.** p → q equals ¬p ∨ q. It also equals its contrapositive ¬q → ¬p, but not its converse q → p.

**Quick check.** If p is false, is p → q true or false?

<details>
<summary>Show the answer</summary>

True. The promise was never tested, so it was never broken.

</details>

## Sets and relations

*Groups of things and links between them: equivalence relations, partial order, lattices*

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

## Counting and induction

*Counting without listing: permutations, combinations, pigeonhole, inclusion-exclusion, mathematical induction*

Counting means finding "how many ways" without writing them all down.

- **Product rule:** 3 shirts and 4 trousers give 3 × 4 = 12 outfits.
- **Sum rule:** 3 buses or 2 trains to a city give 3 + 2 = 5 choices.
- **Permutation:** order matters. nPr = n! / (n−r)!. Choosing a captain and a vice-captain is a permutation.
- **Combination:** order does not matter. nCr = n! / (r!(n−r)!). Choosing two friends for a movie is a combination.

The sign n! ("n factorial") means n × (n−1) × … × 1. So 4! = 24.

**Pigeonhole principle:** 13 people must include two born in the same month, because there are only 12 months.

**Inclusion-exclusion:** |A ∪ B| = |A| + |B| − |A ∩ B|. We subtract the overlap because it was counted twice.

**Mathematical induction** proves a rule for all numbers, like falling dominoes. First show it works for 1. Then show that if it works for k, it also works for k + 1.

**Worked example.** In a class, 20 like cricket, 15 like football and 5 like both. How many like at least one? 20 + 15 − 5 = 30.

**Worked example.** Arrange the letters of LEVEL. There are 5 letters, with L twice and E twice: 5! / (2! × 2!) = 120 / 4 = 30.

**Exam tip.** Ways to share n identical items among r people: C(n+r−1, r−1).

**Quick check.** How many handshakes happen if 6 people each shake hands once with everyone?

<details>
<summary>Show the answer</summary>

6C2 = 15.

</details>

## Probability

*How likely something is, and Bayes’ theorem for updating a guess after new facts*

**Probability** measures how likely something is, from 0 (impossible) to 1 (certain). When all outcomes are equally likely, it is favourable outcomes ÷ total outcomes.

- Rolling an even number on a die: 3 of 6, so 1/2.
- **Either event:** P(A ∪ B) = P(A) + P(B) − P(A ∩ B).
- **Independent events** do not affect each other: P(A ∩ B) = P(A) × P(B). Two coin tosses are independent.
- **Conditional probability** P(A | B) means "the chance of A, given that B has happened". It is P(A ∩ B) / P(B).

**Bayes' theorem** turns the question around: P(A | B) = P(B | A) × P(A) / P(B). We use it to find a likely cause after seeing a result.

**Worked example.** Machine X makes 60% of bulbs and 2% of its bulbs are bad. Machine Y makes 40% and 5% are bad. A bulb is bad. What is the chance it came from Y? Bad from X: 0.6 × 0.02 = 0.012. Bad from Y: 0.4 × 0.05 = 0.020. Total bad: 0.032. Answer: 0.020 / 0.032 = 0.625.

**Expected value** is the long-run average: multiply each value by its probability and add. For one die it is 3.5.

**Exam tip.** In a Bayes question, first write the "bad" part from every source. The answer is one part divided by the total of all the parts.

**Quick check.** Two coins are tossed. What is the chance of at least one head?

<details>
<summary>Show the answer</summary>

1 − P(no head) = 1 − 1/4 = 3/4.

</details>

## Group theory

*Sets with one operation that follow fixed rules: groups, subgroups, cosets, homomorphism, rings, fields*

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

## Graph theory

*Dots joined by lines, like cities and roads: trees, Euler and Hamilton paths, shortest path, colouring, cut sets*

A **graph** is dots (**vertices**) joined by lines (**edges**), like cities and roads. The **degree** of a dot is how many lines touch it.

- **Handshaking rule:** the sum of all degrees = 2 × edges, because every line has two ends.
- **Complete graph Kₙ:** every dot joins every other, with n(n−1)/2 edges.
- **Bipartite graph:** dots split into two teams, and lines only go between teams.
- **Tree:** connected with no loops. A tree with n dots has n − 1 edges.

**Euler path** uses every **edge** once, like drawing a shape without lifting the pen. An Euler circuit exists if the graph is connected and every degree is even. With exactly two odd dots there is a path but no circuit. **Hamilton path** visits every **vertex** once.

**Planar graph:** can be drawn with no crossing lines. Euler's formula for a connected one: V − E + F = 2, where F counts the regions, including the outside.

**Colouring:** neighbours need different colours. The fewest colours is the **chromatic number**. Kₙ needs n, a tree with an edge needs 2, and any planar graph needs at most 4.

A **cut set** is a smallest group of edges whose removal splits the graph.

**Worked example.** A connected planar graph has 6 vertices and 9 edges. Regions: F = 2 − 6 + 9 = 5.

**Exam tip.** K₅ and K₃,₃ are the two basic non-planar graphs. A simple planar graph has E ≤ 3V − 6.

**Quick check.** Can a graph have exactly three vertices of odd degree?

<details>
<summary>Show the answer</summary>

No. The degrees must add up to an even number, so the count of odd vertices is always even.

</details>

## Boolean algebra

*Algebra with 0 and 1, and simplifying functions*

Boolean algebra has its own full lesson with laws and circuits in **[Unit 2, lesson 1](unit-02.md)**. This is the part that belongs to discrete mathematics.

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

## Optimization

*Finding the best plan within limits: linear programming, simplex, transportation, assignment, PERT-CPM*

**Optimization** means finding the best plan within limits: the most profit or the least cost.

**Linear programming (LPP)** has three parts: decision variables (how many tables and chairs?), an objective (maximise profit), and constraints (limited wood and time). With two variables you can draw it. The allowed area is the **feasible region**, and if a best answer exists, it is found at a corner.

**Worked example.** Maximise 3x + 2y with x + y ≤ 4, x ≤ 2, and x, y ≥ 0. Corners: (0,0) gives 0, (2,0) gives 6, (2,2) gives 10, (0,4) gives 8. Best: x = 2, y = 2, profit 10.

- **Simplex method:** walks from corner to better corner, for problems with many variables. A **slack variable** stands for the unused amount of a limit.
- **Duality:** every maximum problem has a matching minimum problem with the same best value.
- **Transportation problem:** send goods from factories to shops at least cost. Starting plans: north-west corner, least cost, Vogel's method. A basic plan uses m + n − 1 cells.
- **Assignment problem:** give n workers n jobs at least cost, using the **Hungarian method**.

**PERT and CPM** plan projects. The **critical path** is the longest chain of tasks. It sets the shortest finish time, and any delay on it delays the project. PERT expected time = (optimistic + 4 × likely + pessimistic) / 6.

**Worked example.** Optimistic 2, likely 5, pessimistic 8 days: (2 + 20 + 8) / 6 = 5 days.

**Exam tip.** PERT is for uncertain times (three guesses). CPM is for known times. PERT variance is ((pessimistic − optimistic) / 6)².

**Quick check.** Does a task on the critical path have spare time?

<details>
<summary>Show the answer</summary>

No. Its slack is zero.

</details>

[Next unit](unit-02.md)
