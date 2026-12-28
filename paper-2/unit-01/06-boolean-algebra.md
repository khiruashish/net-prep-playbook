# Boolean algebra

[Back to Unit 1](../01-discrete-structures-optimization.md)

**Syllabus covered:** Boolean functions and their representation; simplification of Boolean functions.

## The idea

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

## Boolean functions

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

## Simplification by algebra

F = A′B + AB + AB′ = B(A′ + A) + AB′ = B + AB′ = **A + B**.

## Karnaugh maps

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

## Prime implicants

- **Implicant:** any valid group. **Prime implicant (PI):** a group that cannot grow.
- **Essential PI:** covers a 1 that no other PI covers. It must be in every minimal answer.

**Worked example.** F(A, B, C) = Σ(1, 3, 6, 7). The PIs are A′C (1, 3), BC (3, 7) and AB (6, 7). Minterm 1 needs A′C and minterm 6 needs AB. Together they cover all, so BC is not needed. **F = A′C + AB**. This is the consensus law again.

**Expert note.** The **Quine-McCluskey** method does this in tables. It suits programs and more than about 5 variables. Exact minimisation still grows very fast, so tools use heuristics such as Espresso.

## Universal gates

NAND alone, or NOR alone, can build any function.

| Function | NAND gates | NOR gates |
|---|---|---|
| NOT | 1 | 1 |
| AND | 2 | 3 |
| OR | 3 | 2 |
| XOR | 4 | 5 |
| XNOR | 5 | 4 |

An AND-OR circuit becomes NAND-NAND with no other change. An OR-AND circuit becomes NOR-NOR.

## The algebra as a structure

A Boolean algebra is a complemented distributive lattice. A finite one always has **2ⁿ** elements. The divisors of 30 form one with 8 elements. The divisors of 12 (6 elements) do not.

## Check yourself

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
