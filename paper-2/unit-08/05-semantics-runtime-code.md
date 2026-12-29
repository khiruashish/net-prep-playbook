# Semantic analysis, run time and code

[Back to Unit 8](../08-theory-of-computation-compilers.md)

**Syllabus covered:** attribute grammar; syntax directed definitions; inherited and synthesised attributes; dependency graph; evaluation order; S- and L-attributed definitions; type checking; storage organisation; activation tree and record; parameter passing; symbol table; intermediate representations; translation; control-flow and data-flow analysis; local, global, loop and peephole optimisation; instruction scheduling.

## Meaning on the tree

**Start here.** "The table eats blue" has perfect grammar but no sense. In the same way `int x = "hello" * 3;` passes the parser. Semantic analysis finds it.

A **syntax directed definition** gives every grammar symbol some *attributes* and each rule some formulas.

| | Synthesised | Inherited |
|---|---|---|
| Comes from | The **children** | The **parent or siblings** |
| Flows | Up | Down or across |
| Example | Value of an expression | Type in `int a, b` |

**Worked example.** E → E₁ + T { E.val = E₁.val + T.val } on 3 + 4 × 5:

```mermaid
flowchart BT
  D3["3"] --> E1["E.val = 3"]
  D4["4"] --> F1["F.val = 4"]
  D5["5"] --> F2["F.val = 5"]
  F1 --> T["T.val = 20"]
  F2 --> T
  E1 --> E["E.val = 23"]
  T --> E
```

**Dependency graph:** arrows show which value is needed first. Any *topological order* works. With a cycle there is no order.

| | S-attributed | L-attributed |
|---|---|---|
| Attributes | Only synthesised | Also inherited, but only from the parent or **left** siblings |
| Fits | Bottom-up (LR) | One pass from left to right |

Every S-attributed definition is L-attributed.

**Type checking:** *static* before the run, *dynamic* during it. `int + float` gets a conversion node.

## Run-time storage

| Area | Holds |
|---|---|
| Code | Instructions |
| Static | Globals |
| Heap | Objects of any lifetime |
| Stack | One **activation record** per active call |

**Activation record:** return value, parameters, control link (to the *caller*), access link (to the enclosing block, for static scope), saved registers, locals, temporaries.

**Activation tree:** the calls drawn as a tree. The stack holds the path from the root to the running call. For fib(3), with fib(1) and fib(0) as leaves, there are **5** calls and at most **3** records of fib at once.

| Allocation | Recursion | Values survive the call |
|---|---|---|
| Static | No | Yes |
| Stack | Yes | No |
| Heap | Yes | Yes |

**Parameter passing** is explained in [Unit 3](../unit-03/01-language-design-and-types.md).

**Symbol table:** name, type, scope, address. Usually a **hash table**; for nested blocks, a stack of tables.

## Intermediate code

**Start here.** With m languages and n machines you would need m × n compilers. A shared middle form needs only m + n parts.

a = b × −c + b × −c

| Three-address code | |
|---|---|
| t1 = −c | |
| t2 = b × t1 | |
| t3 = −c | |
| t4 = b × t3 | |
| t5 = t2 + t4 | |
| a = t5 | |

| Form | Point |
|---|---|
| Quadruple | (operator, argument 1, argument 2, **result**): easy to move |
| Triple | No result name; refers to line numbers |
| Indirect triple | A list of pointers to triples |
| Postfix | b c − × b c − × + |
| Syntax tree, **DAG** | The DAG shares equal parts: only one b × −c |
| **SSA** | Each variable is assigned once; φ joins values |

### Control flow

`while (a < b) if (c < d) x = y + z;`

```text
L1: if a < b goto L2
    goto L4
L2: if c < d goto L3
    goto L1
L3: t1 = y + z
    x = t1
    goto L1
L4:
```

**Backpatching:** jumps whose goal is not yet known are left open and filled in later, so one pass is enough. **Short circuit:** in `a || b`, if a is true jump at once.

**Array:** the address of A[i][j] is changed into base + (i × columns + j) × width. **Calls:** `param x`, then `call f, n`.

## Optimisation

**Basic block:** code with one entrance at the top and one exit at the end. **Leaders** (first lines): the first statement, each jump target, and each statement after a jump. The blocks and the jumps form the **control-flow graph**. The code above has leaders at L1, `goto L4`, L2, `goto L1`, L3 and L4.

| Method | Before | After |
|---|---|---|
| Constant folding | x = 3 × 4 | x = 12 |
| Constant propagation | x = 12; y = x + 1 | y = 13 |
| Copy propagation | x = y; z = x | z = y |
| Common subexpression | a = b + c; d = b + c | d = a |
| Dead code | x = 5, never used | Removed |
| **Strength reduction** | i × 4 in a loop | add 4 each round |
| **Code motion** | `while (i < n − 2)` | t = n − 2 before the loop |
| Induction variables | i and 4i both count | Keep one |
| Loop unrolling | 100 rounds of 1 | 25 rounds of 4 |
| Loop fusion | Two loops with equal range | One loop |

| Level | Works on |
|---|---|
| Local | One block (DAG) |
| Global | A whole function (data flow) |
| Loop | Inner loops, where most time goes |
| **Peephole** | A small window of the final code: removes needless loads, jumps to jumps |

### Data-flow analysis

| Analysis | Asks | Direction | Joins by |
|---|---|---|---|
| Reaching definitions | Which assignments may reach here? | Forward | Union |
| Available expressions | Which are surely computed already? | Forward | Intersection |
| **Live variables** | Will this value be used later? | **Backward** | Union |

> Live: IN = USE ∪ (OUT − DEF)

*Example.* Block: a = b + c; d = a. Out live = {d}. USE = {b, c}, DEF = {a, d}. IN = **{b, c}**.

## Code generation

**Issues:** choice of instructions, registers, order.

- **Register allocation:** variables that are live together need different registers. This is *graph colouring*. If there are too few, some values *spill* to memory.
- **Sethi-Ullman number** (least registers without stores): a left leaf 1, a right leaf 0 in the version for two-address machines; for a node with children l and r: max(l, r) if different, l + 1 if equal. If *every* leaf needs a register (load-store machine), all leaves are 1.
- **Example.** (a + b) × (c + d) with all leaves 1: each sum needs 2, equal, so **3** registers.
- **Instruction scheduling:** put useful work between a load and its use to avoid pipeline stalls, without breaking dependencies.

**Expert note.** Best register allocation is NP-complete in general, but on SSA form the interference graph is *chordal*, and can be coloured in polynomial time. Java's JIT compiles a method first simply, and again with strong optimisation once it is "hot".

## Check yourself

1. Is the type passed down in `int a, b` synthesised or inherited?
2. Which data-flow analysis runs backwards?
3. How many temporaries does a × b + c × d need in simple three-address code?
4. Which link in the activation record serves static scope?

<details>
<summary>Show answers</summary>

1. **Inherited**.
2. **Live variables**.
3. **3**: two products and the sum.
4. The **access link**.

</details>
