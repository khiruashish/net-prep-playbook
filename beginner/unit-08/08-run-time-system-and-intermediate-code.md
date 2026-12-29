# Run-time system and intermediate code

[Back to Unit 8 lessons](../unit-08.md) · [Detailed notes for this unit](../../paper-2/08-theory-of-computation-compilers.md)

*Storage while running, activation records, three-address code*

**In this lesson:** the basics; Storage organisation; Activation tree and activation records; Parameter passing mechanisms; Symbol table; Heap management and garbage collection; Translating assignments and arrays; Translating conditions, loops and calls; Quadruples, triples and DAG, worked.

**Exam weight:** 11 questions in 6 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

**Run-time memory** of a program has four areas: **code**, **static** (global data), **stack** (function calls, grows and shrinks) and **heap** (memory asked for while running).

**Activation record:** one block on the stack for each function call. It holds the arguments, return address, return value, local variables, saved registers, **control link** (who called me) and **access link** (where to find outer variables).

**Allocation:** **static** (fixed, no recursion), **stack** (allows recursion), **heap** (any order of freeing).

**Worked example.** fact(3) calls fact(2), which calls fact(1). Three records are on the stack at the deepest point. They leave in reverse order.

**Intermediate code** is halfway between your code and machine code. It lets one front part serve many machines, and is easy to improve.

**Three-address code:** at most one operator on the right side.

**Worked example.** a = b × c + b × c becomes: t1 = b × c, t2 = b × c, t3 = t1 + t2, a = t3.

**Ways to store it:**

- **Quadruples:** (operator, arg1, arg2, result). Easy to move around.
- **Triples:** (operator, arg1, arg2). The result is known by its line number. Hard to move.
- **Indirect triples:** a list of pointers to triples. Easy to move.

**DAG:** a graph in which repeated parts appear once. In the example, b × c is made only once.

**Static single assignment (SSA):** every variable gets its value only once.

**Backpatching:** leave a jump target empty and fill it in later. It allows one-pass translation.

**Exam tip.** Dangling reference: using memory that has already been freed. Garbage: memory nobody can reach but not yet freed.

**Quick check.** Which area holds memory from malloc?

<details>
<summary>Show the answer</summary>

The heap.

</details>

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q30, Q54.

## Storage organisation

```text
High addresses   Stack   (grows down)
                   ↓
                 free space
                   ↑
                 Heap    (grows up)
                 Static data
Low addresses    Code
```

Stack and heap grow towards each other to share the free space.

## Activation tree and activation records

```text
main calls quick; quick calls part, then quick, then quick
```

An **activation tree** shows who called whom. At any moment the stack holds the path from the root to the running call.

| Part of the record | Holds |
|---|---|
| Actual parameters | Values from the caller |
| Return value | The answer |
| Control link | The caller's record |
| Access link | The record of the enclosing function |
| Machine status | Return address, registers |
| Locals and temporaries | Its own data |

**Display:** an array of pointers, one for each nesting level. It is quicker than following access links.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q67; [December 2024](../../previous-papers/sessions/december-2024.md) Q36; [June 2026](../../previous-papers/sessions/june-2026.md) Q99.

## Parameter passing mechanisms

| Way | Sends | Changes seen by the caller |
|---|---|---|
| Value | A copy | No |
| Reference | The address | Yes, at once |
| Copy-restore | A copy, copied back at the end | Yes, at the end |
| Name | The expression itself | Yes; worked out each time |

## Symbol table

It stores each name with its type, scope, address and size.

| Built with | Insert | Look up |
|---|---|---|
| List | O(1) | O(n) |
| Search tree | O(log n) | O(log n) |
| Hash table | O(1) average | O(1) average |

For nested blocks, keep a stack of tables: look in the innermost first.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q71; [November 2020](../../previous-papers/sessions/november-2020.md) Q41; [December 2023](../../previous-papers/sessions/december-2023.md) Q23.

## Heap management and garbage collection

- **Reference counting:** count who points to a block; free it at 0. It fails for blocks that point to each other in a ring.
- **Mark and sweep:** mark everything reachable, sweep away the rest.
- **Copying:** move live blocks to a new half; no gaps remain.
- **Generational:** young blocks die soon, so check them more often.

## Translating assignments and arrays

**Worked example.** x = (a + b) \* (c − d): t1 = a + b; t2 = c − d; t3 = t1 \* t2; x = t3.

**Worked example.** x = A[i], with 4-byte items: t1 = i \* 4; t2 = A[t1]; x = t2.

**Declarations** give no code. They fill the symbol table: int a; float b; gives a offset 0, b offset 4.

## Translating conditions, loops and calls

```text
while (a < b) x = x + 1

L1: if a < b goto L2
    goto L3
L2: t1 = x + 1
    x = t1
    goto L1
L3:
```

**Short circuit:** for a && b, if a is false jump away and never test b. **Backpatching** keeps truelist, falselist and nextlist of jumps whose targets are filled later.

**Procedure call** f(x, y): param x; param y; t = call f, 2.

## Quadruples, triples and DAG, worked

a = b \* −c + b \* −c

| | Quadruple | Triple |
|---|---|---|
| 0 | (minus, c, , t1) | (minus, c, ) |
| 1 | (\*, b, t1, t2) | (\*, b, (0)) |
| 2 | (minus, c, , t3) | (minus, c, ) |
| 3 | (\*, b, t3, t4) | (\*, b, (2)) |
| 4 | (+, t2, t4, t5) | (+, (1), (3)) |
| 5 | (=, t5, , a) | (=, a, (4)) |

A **DAG** notices that b \* −c is repeated and keeps one copy: only minus, \*, + remain.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q72; [November 2020](../../previous-papers/sessions/november-2020.md) Q30; [December 2024](../../previous-papers/sessions/december-2024.md) Q43.

---

[Previous: Semantic analysis](../unit-08/07-semantic-analysis.md) · [Next: Code generation and optimization](../unit-08/09-code-generation-and-optimization.md)
