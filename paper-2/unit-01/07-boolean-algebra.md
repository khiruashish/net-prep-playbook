# Boolean algebra

[Unit 1: Discrete Structures and Optimization](../01-discrete-structures-optimization.md)

*Algebra with 0 and 1, and simplifying functions*

**Exam weight:** 8 questions in 7 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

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

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q13.

### The laws in one place, with names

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

**Asked in:** [November 2021](../../previous-papers/2021.md?id=november-2021) Q28; [December 2024](../../previous-papers/2024.md?id=december-2024) Q79.

### Building a function from a truth table

Suppose a lamp must light when at least two of three switches are on.

```mermaid
flowchart TD
  N0["Truth table"] --> N1
  N1["Mark the rows with output 1"] --> N2
  N2["Write one minterm for each"] --> N3
  N3["OR them"] --> N4
  N4["Simplify"]
```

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

**Asked in:** [June 2025](../../previous-papers/2025.md?id=june-2025) Q9.

### Simplifying by algebra, step by step

**Worked example.** F = A′B′C + A′BC + AB. First two terms: A′C(B′ + B) = A′C. So F = A′C + AB.

**Worked example.** F = (A + B)(A + B′). Use A + BC = (A + B)(A + C) backwards: A + BB′ = A + 0 = **A**.

**Worked example.** F = AB + A′C + BC. By consensus, BC is extra: if B = C = 1, then either A = 1 makes AB true or A = 0 makes A′C true. So F = AB + A′C.

### Complement, dual and self-dual

**Complement:** swap · and +, swap 0 and 1, and flip every letter. The complement of AB + C′ is (A′ + B′)C.

**Dual:** the same, but do not flip letters. The dual of AB + C′ is (A + B)C′.

A function is **self-dual** if it equals its dual. The "at least two of three" function is self-dual. There are 2^(2ⁿ⁻¹) self-dual functions of n letters: 16 for n = 3.

### Functionally complete sets

A set of gates is **functionally complete** if it can build every Boolean function. {AND, OR, NOT}, {AND, NOT}, {OR, NOT}, {NAND} and {NOR} are complete. {AND, OR} is not, because it can never turn all-1 inputs into 0.

### Which lattices are Boolean algebras?

![Hasse diagram of the subsets of {a, b, c}: the Boolean algebra with 8 elements](../../assets/diagrams/hasse-boolean-8.svg)

*2³ = 8 elements. {a} and {b, c} are complements.*

- A finite Boolean algebra has 2ⁿ elements. So none has 5 or 6 elements.
- Every element has exactly **one** complement.
- It is distributive and complemented, and also relatively complemented.
- **Distributive → modular,** but not the other way.

**Modular lattice rule:** if a ≤ c, then a ∨ (b ∧ c) = (a ∨ b) ∧ c.

Two Boolean algebras with the same number of atoms have the same shape.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q5, Q6; [September 2022](../../previous-papers/2022.md?id=september-2022) Q93; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q42.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### The idea

**Start here.** Boolean algebra has only two values, 0 and 1. The operations are + (OR), · (AND) and ′ (NOT). It is logic written like arithmetic, but 1 + 1 = 1.

| Law | OR form | AND form |
|---|---|---|
| Identity | A + 0 = A | A·1 = A |
| Null | A + 1 = 1 | A·0 = 0 |
| Idempotent | A + A = A | A·A = A |
| Complement | A + A′ = 1 | A·A′ = 0 |
| Absorption | A + AB = A | A(A + B) = A |
| Useful form | A + A′B = A + B | A(A′ + B) = AB |
| De Morgan | (A + B)′ = A′B′ | (AB)′ = A′ + B′ |
| Consensus | AB + A′C + BC = AB + A′C | (A + B)(A′ + C)(B + C) = (A + B)(A′ + C) |

**Duality:** swap + with · and 0 with 1 in a true law, and you get another true law. The variables stay as they are. The *complement* is different: it changes the variables too.

### Boolean functions

n variables give 2ⁿ rows and **2^(2ⁿ)** functions. For 3 variables there are 256. The number of *self-dual* functions is 2^(2ⁿ⁻¹).

**Four ways to show one function**

```mermaid
flowchart LR
  E[Expression] --- T[Truth table]
  T --- M["Σ minterms or Π maxterms"]
  M --- K[Karnaugh map]
  K --- E
```

**Worked example.** F = AB + C.

| A B C | F | A B C | F |
|---|---|---|---|
| 000 | 0 | 100 | 0 |
| 001 | 1 | 101 | 1 |
| 010 | 0 | 110 | 1 |
| 011 | 1 | 111 | 1 |

- Sum of minterms: F = **Σ(1, 3, 5, 6, 7)**.
- Product of maxterms: F = **Π(0, 2, 4)**, the rows that are missing from Σ.
- F′ = Σ(0, 2, 4).

In a **minterm** a variable that is 0 is complemented: m₅ = AB′C. In a **maxterm** a variable that is 1 is complemented: M₂ = A + B′ + C.

### Simplification by algebra

F = A′B + AB + AB′ = B(A′ + A) + AB′ = B + AB′ = **A + B**.

### Karnaugh maps

**Start here.** A K-map is a truth table folded so that neighbours differ in one variable. Two neighbouring 1s remove one variable.

**The order is 00, 01, 11, 10** (Gray code), not 00, 01, 10, 11.

**Worked example.** F(A, B, C, D) = Σ(0, 2, 5, 7, 8, 10, 13, 15)

| AB \ CD | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| **00** | **1** | 0 | 0 | **1** |
| **01** | 0 | **1** | **1** | 0 |
| **11** | 0 | **1** | **1** | 0 |
| **10** | **1** | 0 | 0 | **1** |

- The middle four: B = 1 and D = 1, so **BD**.
- The four **corners** are also neighbours, because the map wraps round: B = 0 and D = 0, so **B′D′**.
- F = BD + B′D′, which is B XNOR D.

**Rules**

1. Group sizes are powers of 2: 1, 2, 4, 8.
2. Make each group as large as possible. Groups may overlap and wrap round.
3. Cover every 1 with the fewest groups.
4. A **don't care** (X) may join a group if it helps. It need not be covered.

| Group size in a 4-variable map | Letters left |
|---|---|
| 1 | 4 |
| 2 | 3 |
| 4 | 2 |
| 8 | 1 |

**Don't-care example.** F(A, B, C) = Σ(1, 3, 5) with X at 7. Using X as 1 gives simply **F = C**.

**For product of sums,** group the 0s to get F′, then complement it.

### Prime implicants

- **Implicant:** any valid group. **Prime implicant (PI):** a group that cannot grow.
- **Essential PI:** covers a 1 that no other PI covers. It must be in every minimal answer.

**Worked example.** F(A, B, C) = Σ(1, 3, 6, 7). The PIs are A′C (1, 3), BC (3, 7) and AB (6, 7). Minterm 1 needs A′C and minterm 6 needs AB. Together they cover all, so BC is not needed. **F = A′C + AB**. This is the consensus law again.

**Expert note.** The **Quine-McCluskey** method does this in tables. It suits programs and more than about 5 variables. Exact minimisation still grows very fast, so tools use heuristics such as Espresso.

### Universal gates

NAND alone, or NOR alone, can build any function.

| Function | NAND gates | NOR gates |
|---|---|---|
| NOT | 1 | 1 |
| AND | 2 | 3 |
| OR | 3 | 2 |
| XOR | 4 | 5 |
| XNOR | 5 | 4 |

An AND-OR circuit becomes NAND-NAND with no other change. An OR-AND circuit becomes NOR-NOR.

### The algebra as a structure

A Boolean algebra is a complemented distributive lattice. A finite one always has **2ⁿ** elements. The divisors of 30 form one with 8 elements. The divisors of 12 (6 elements) do not.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. Simplify (A + B)(A + C).
2. Write F(A, B, C) = Π(1, 4, 6) as a sum of minterms.
3. Write the dual of A + A′B = A + B.
4. How many Boolean functions of 2 variables are there?

<details>
<summary>Show answers</summary>

1. **A + BC**.
2. **Σ(0, 2, 3, 5, 7)**.
3. **A(A′ + B) = AB**.
4. **16**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Dual.* What is the dual of x · (y + 1)?

- (A) x + (y · 0)
- (B) x′ + (y′ · 0)
- (C) x + (y + 1)
- (D) x · (y · 0)

<details><summary>Show answer</summary>

**(A)** x + (y · 0)

Change · and +, and change 0 and 1. The letters stay as they are.

</details>

**Q2.** *Number of functions.* How many Boolean functions of 2 variables are there?

- (A) 256
- (B) 16
- (C) 4
- (D) 8

<details><summary>Show answer</summary>

**(B)** 16

There are 4 rows, each with 0 or 1: 2⁴.

</details>

**Q3.** *Canonical form.* In the full sum of products, how many minterms has f(x, y, z) = x + y′z?

- (A) 5
- (B) 6
- (C) 4
- (D) 2

<details><summary>Show answer</summary>

**(A)** 5

x covers 4 rows. y′z adds 001, because 101 is already covered.

</details>

**Q4.** *Complete sets.* Which sets are functionally complete on their own?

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

## Past papers

8 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 9 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 79 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 42 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 93 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 28 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 13 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 5, 6 |
