# Code generation and optimization

[Back to Unit 8 lessons](../unit-08.md) · [Detailed notes for this unit](../../paper-2/08-theory-of-computation-compilers.md)

*Writing machine code, then making it faster: basic blocks, loops, data flow*

**In this lesson:** the basics; Basic blocks and flow graph, worked; Local optimisation, worked; Loop optimisation; Peephole optimisation; Global data-flow analysis; Register allocation, worked; Instruction scheduling; Kinds of peephole optimisation; Trees and optimisation, short facts.

**Exam weight:** 10 questions in 6 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

**Code generation** turns intermediate code into machine instructions. It must choose the instructions, choose the **registers** (few and precious) and choose the order.

**Basic block:** lines that always run together, entered only at the top and left only at the bottom.

**Leaders** begin blocks: the first line, any target of a jump, and any line right after a jump.

**Flow graph:** blocks joined by arrows showing where control can go.

**Register allocation** can be seen as **graph colouring**: values needed at the same time are neighbours and need different registers. If there are too few, some values go to memory (**spilling**).

**Optimization** makes code faster or smaller without changing its result:

- **Constant folding:** 3 × 4 becomes 12.
- **Constant and copy propagation:** use the known value.
- **Common subexpression elimination:** work out b × c once.
- **Dead code elimination:** remove what is never used.
- **Strength reduction:** x × 2 becomes x + x.
- **Loop work:** **code motion** (move fixed work out of the loop), **induction variable** removal, **unrolling**.
- **Peephole:** look at a few lines at a time.

**Worked example.** for i = 1 to 100: x = y × z + i. y × z never changes, so do t = y × z before the loop. 100 multiplications become 1.

**Local** works in one block, **global** in one function. **Data-flow analysis** finds facts: **live variables** (backward), **reaching definitions** (forward), **available expressions** (forward).

**Exam tip.** A variable is **live** if its present value may be used later. This decides whether it needs a register.

**Quick check.** x = 5 is written but x is never used again. Which optimization removes it?

<details>
<summary>Show the answer</summary>

Dead code elimination.

</details>

## Basic blocks and flow graph, worked

```text
1  i = 1
2  t = i * 4
3  s = s + a[t]
4  i = i + 1
5  if i <= 10 goto 2
6  print s
```

**Leaders:** 1 (first line), 2 (target of a jump), 6 (after a jump). **Blocks:** {1}, {2–5}, {6}.

```mermaid
flowchart TD
  B1["B1: line 1"] --> B2["B2: lines 2 to 5"] --> B3["B3: line 6"]
  B2 --> B2
```

The arrow from B2 to itself is the loop.

**Dominator:** d dominates n if every way to n passes d. A **natural loop** comes from a back edge n → d where d dominates n.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q39; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q59; [June 2025](../../previous-papers/sessions/june-2025.md) Q91, Q93, Q94, Q95.

## Local optimisation, worked

| Before | After | Name |
|---|---|---|
| x = 2 \* 3 | x = 6 | Constant folding |
| y = x; z = y + 1 | z = x + 1 | Copy propagation |
| a = b + c; d = b + c | d = a | Common subexpression |
| x = x + 0; y = y \* 1 | removed | Algebraic identity |
| t = 5, never used | removed | Dead code |

Common subexpressions are safe only if b, c and a were not changed in between.

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q92.

## Loop optimisation

- **Code motion:** move work that never changes out of the loop.
- **Strength reduction:** t = i \* 4 becomes t = t + 4.
- **Induction variable elimination:** if t always equals 4i, keep only one of them.
- **Unrolling:** do two rounds in one, with fewer jumps.
- **Fusion:** join two loops over the same range.

Most running time is spent in inner loops, so these gain the most.

## Peephole optimisation

Look through a small window at a few machine instructions.

- MOV R0, a followed by MOV a, R0: the second is not needed.
- A jump to a jump: go straight to the end.
- Code after an unconditional jump with no label: remove it.
- ADD R, #1 becomes INC R.

## Global data-flow analysis

| Analysis | Asks | Direction | Joins by |
|---|---|---|---|
| Reaching definitions | Which settings of x may arrive here? | Forward | Union |
| Available expressions | Is a + b surely already worked out? | Forward | Intersection |
| Live variables | Will x be used later? | Backward | Union |
| Very busy expressions | Will a + b surely be needed? | Backward | Intersection |

**Pattern (forward):** OUT = GEN ∪ (IN − KILL).

**Worked example.** Live variables in t = a + b; c = t; return c. Before the first line: {a, b}. After it: {t}. After the second: {c}.

## Register allocation, worked

Values a and b are live together, and b and c are live together, but not a and c. Graph: a–b–c. Two colours are enough: a and c share R1, and b has R2.

With k registers: remove a value with fewer than k neighbours, continue, then colour in reverse. If every value has k or more, one may have to be **spilled** to memory.

**Sethi-Ullman number:** registers needed for an expression without storing. Leaves: 1 for a left leaf, 0 for a right leaf (in the usual version). If both sides need equal n, then n + 1; otherwise the larger. (a + b) \* (c + d) needs 2.

## Instruction scheduling

Change the order so that the CPU does not wait, without changing the result.

```text
Before                After
LOAD R1, a            LOAD R1, a
ADD  R2, R1, 1        LOAD R3, b
LOAD R3, b            ADD  R2, R1, 1
ADD  R4, R3, 1        ADD  R4, R3, 1
```

After the change, each ADD has had time to get its loaded value. **List scheduling** draws the dependencies and picks ready instructions by priority. It must respect RAW, WAR and WAW.

## Kinds of peephole optimisation

In the order often listed in books:

1. **Redundant instructions:** a load right after a store of the same value.
2. **Flow of control:** jumps to jumps.
3. **Algebraic simplification:** x + 0, x × 1.
4. **Machine idioms:** use special instructions, such as auto-increment for i = i + 1.

**Machine-independent** optimisation works on intermediate code (common subexpressions, loops). **Machine-dependent** works on registers and special instructions.

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q31.

## Trees and optimisation, short facts

A **syntax tree** helps with type checking, optimisation and code generation. **Constant folding** works out fixed sums while compiling. The **order of phases** is lexical, syntax, semantic, intermediate code, optimisation, code generation.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q73; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q51.

---

[Previous: Run-time system and intermediate code](../unit-08/08-run-time-system-and-intermediate-code.md) · [Next: Data communication](../unit-09/01-data-communication.md)
