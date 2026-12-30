# Run-time system and intermediate code

[Unit 8: Theory of Computation and Compilers](../08-theory-of-computation-compilers.md)

*Storage while running, activation records, three-address code*

**Exam weight:** 11 questions in 6 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

When you call a friend during cooking, you put a mark in the recipe, talk, and return to the mark. A running program keeps such marks for every function call.

### Words you need first

| Word | Meaning |
|---|---|
| **Activation record** | the note for one call |
| **Stack** | grows with calls |
| **Heap** | memory taken freely |
| **Three-address code** | simple steps with at most one operator |
| **Backpatching** | filling in a jump later |

### The whole picture

```mermaid
flowchart TD
N0["Code"]
N1["Static data"]
N2["Heap, grows towards the stack"]
N3["Free space"]
N4["Stack, grows towards the heap"]
N0 --> N1
N1 --> N2
N2 --> N3
N3 --> N4
```

### Storage organisation: the basics

Code and static data have fixed places; the stack serves calls; the heap serves data of unknown life.

**Advantages**

- **Stack:** automatic and fast
- **Heap:** flexible

**Disadvantages and limits**

- **Heap:** gaps, forgotten memory

### Activation tree

Shows who called whom. The calls alive now form one path from the root.

```mermaid
flowchart TD
M[main] --> A["fact(3)"] --> B["fact(2)"] --> C["fact(1)"]
```

**Where it is used**

- Understanding recursion

### Activation record

Parameters, return address, saved registers, local variables, temporary values.

**Disadvantages and limits**

- Too many records (endless recursion) cause a stack overflow

### Stack allocation

A record is pushed at the call and popped at the return.

**Advantages**

- Makes recursion possible

**Disadvantages and limits**

- Local data is lost after the return

### Parameter passing

By value: a copy. By reference: the address. By copy-restore: copy in, copy back. By name: the text is used.

**Advantages**

- **Value:** the original is safe
- **Reference:** no copying of large data

**Disadvantages and limits**

- **Value:** copying takes time
- **Reference:** the original may be changed by mistake

### Symbol table: the basics

A dictionary of all names with type, scope and place.

**Where it is used**

- Used by all phases; usually a hash table

### Intermediate representations

A form between source and machine: syntax tree, DAG, postfix, three-address code.

**Main points**

- **Quadruple:** operator, two arguments, result
- **Triple:** without result name
- **Indirect triple:** with a list of pointers

**Advantages**

- One optimiser for many languages and machines

**Disadvantages and limits**

- One more step

### Translating declarations and assignments

Declarations give each name a type and a place. Assignments become small steps.

```mermaid
flowchart TD
N0["a = b + c × d"]
N1["t1 = c × d"]
N2["t2 = b + t1"]
N3["a = t2"]
N0 --> N1
N1 --> N2
N2 --> N3
```

**Example:** a = b + c × d: t1 = c × d; t2 = b + t1; a = t2.

**Advantages**

- Small steps are easy to improve and to turn into machine code

### Translating control flow, Boolean expressions and calls

if and while become jumps. "a and b" need not look at b if a is false. For a call: put the parameters, call, take the result.

**Advantages**

- Short-circuit evaluation saves work

**Disadvantages and limits**

- Side effects in the skipped part do not happen

## Learn

### The basics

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

**Asked in:** [December 2023](../../previous-papers/2023.md?id=december-2023) Q30, Q54.

### Storage organisation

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

### Activation tree and activation records

![Run-time stack when main has called quick and quick has called part; one record is opened up](../../assets/diagrams/activation-stack.svg)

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

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q67; [December 2024](../../previous-papers/2024.md?id=december-2024) Q36; [June 2026](../../previous-papers/2026.md?id=june-2026) Q99.

### Parameter passing mechanisms

| Way | Sends | Changes seen by the caller |
|---|---|---|
| Value | A copy | No |
| Reference | The address | Yes, at once |
| Copy-restore | A copy, copied back at the end | Yes, at the end |
| Name | The expression itself | Yes; worked out each time |

### Symbol table

It stores each name with its type, scope, address and size.

```mermaid
flowchart TD
  N0["Name found"] --> N1
  N1["Look in the symbol table"] --> N2
  N2["New? Add name, type, scope, address"] --> N3
  N3["Used again? Read them"]
```

| Built with | Insert | Look up |
|---|---|---|
| List | O(1) | O(n) |
| Search tree | O(log n) | O(log n) |
| Hash table | O(1) average | O(1) average |

For nested blocks, keep a stack of tables: look in the innermost first.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q71; [November 2020](../../previous-papers/2020.md?id=november-2020) Q41; [December 2023](../../previous-papers/2023.md?id=december-2023) Q23.

### Heap management and garbage collection

```mermaid
flowchart LR
  R["Garbage collection"] --> N0["Mark and sweep: mark the used, free the rest"]
  R --> N1["Reference counting: free at 0"]
  R --> N2["Copying: move the used to a new area"]
```

- **Reference counting:** count who points to a block; free it at 0. It fails for blocks that point to each other in a ring.
- **Mark and sweep:** mark everything reachable, sweep away the rest.
- **Copying:** move live blocks to a new half; no gaps remain.
- **Generational:** young blocks die soon, so check them more often.

### Translating assignments and arrays

**Worked example.** x = (a + b) \* (c − d): t1 = a + b; t2 = c − d; t3 = t1 \* t2; x = t3.

**Worked example.** x = A[i], with 4-byte items: t1 = i \* 4; t2 = A[t1]; x = t2.

**Declarations** give no code. They fill the symbol table: int a; float b; gives a offset 0, b offset 4.

### Translating conditions, loops and calls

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

### Quadruples, triples and DAG, worked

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

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q72; [November 2020](../../previous-papers/2020.md?id=november-2020) Q30; [December 2024](../../previous-papers/2024.md?id=december-2024) Q43.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Three-address code

Each line does only one operation and puts it in a new temporary: t1, t2 and so on.

**1.** Write three-address code for x = a + b × c.

<details><summary>Show the working</summary>

- t1 = b × c
- t2 = a + t1
- x = t2
- **2 temporaries**, and no part is repeated

</details>

**2.** Write three-address code for x = (a + b) × c.

<details><summary>Show the working</summary>

- t1 = a + b
- t2 = t1 × c
- x = t2
- **2 temporaries**, and no part is repeated

</details>

**3.** Write three-address code for x = a × b + c × d.

<details><summary>Show the working</summary>

- t1 = a × b
- t2 = c × d
- t3 = t1 + t2
- x = t3
- **3 temporaries**, and no part is repeated

</details>

**4.** Write three-address code for x = (a + b) × (c − d).

<details><summary>Show the working</summary>

- t1 = a + b
- t2 = c − d
- t3 = t1 × t2
- x = t3
- **3 temporaries**, and no part is repeated

</details>

**5.** Write three-address code for x = a − b − c.

<details><summary>Show the working</summary>

- t1 = a − b
- t2 = t1 − c
- x = t2
- **2 temporaries**, and no part is repeated

</details>

**6.** Write three-address code for x = a + b × c − d.

<details><summary>Show the working</summary>

- t1 = b × c
- t2 = a + t1
- t3 = t2 − d
- x = t3
- **3 temporaries**, and no part is repeated

</details>

**7.** Write three-address code for x = a × (b + c) × d.

<details><summary>Show the working</summary>

- t1 = b + c
- t2 = a × t1
- t3 = t2 × d
- x = t3
- **3 temporaries**, and no part is repeated

</details>

**8.** Write three-address code for x = (a − b) ÷ (c + d).

<details><summary>Show the working</summary>

- t1 = a − b
- t2 = c + d
- t3 = t1 ÷ t2
- x = t3
- **3 temporaries**, and no part is repeated

</details>

**9.** Write three-address code for x = a × b × c.

<details><summary>Show the working</summary>

- t1 = a × b
- t2 = t1 × c
- x = t2
- **2 temporaries**, and no part is repeated

</details>

**10.** Write three-address code for x = a ÷ b + c.

<details><summary>Show the working</summary>

- t1 = a ÷ b
- t2 = t1 + c
- x = t2
- **2 temporaries**, and no part is repeated

</details>

**11.** Write three-address code for x = (a + b + c) × d.

<details><summary>Show the working</summary>

- t1 = a + b
- t2 = t1 + c
- t3 = t2 × d
- x = t3
- **3 temporaries**, and no part is repeated

</details>

**12.** Write three-address code for x = a − (b − c).

<details><summary>Show the working</summary>

- t1 = b − c
- t2 = a − t1
- x = t2
- **2 temporaries**, and no part is repeated

</details>

**13.** Write three-address code for x = a × b − c ÷ d.

<details><summary>Show the working</summary>

- t1 = a × b
- t2 = c ÷ d
- t3 = t1 − t2
- x = t3
- **3 temporaries**, and no part is repeated

</details>

**14.** Write three-address code for x = ((a + b) × c) − d.

<details><summary>Show the working</summary>

- t1 = a + b
- t2 = t1 × c
- t3 = t2 − d
- x = t3
- **3 temporaries**, and no part is repeated

</details>

**15.** Write three-address code for x = a + (b × (c + d)).

<details><summary>Show the working</summary>

- t1 = c + d
- t2 = b × t1
- t3 = a + t2
- x = t3
- **3 temporaries**, and no part is repeated

</details>

**16.** Write three-address code for x = (a + b) × (a + b).

<details><summary>Show the working</summary>

- t1 = a + b
- t2 = a + b
- t3 = t1 × t2
- x = t3
- **3 temporaries**. A DAG shares equal parts, so only 2 operations are needed.

</details>

**17.** Write three-address code for x = a × a + b × b.

<details><summary>Show the working</summary>

- t1 = a × a
- t2 = b × b
- t3 = t1 + t2
- x = t3
- **3 temporaries**, and no part is repeated

</details>

**18.** Write three-address code for x = (a − b) × (a + b).

<details><summary>Show the working</summary>

- t1 = a − b
- t2 = a + b
- t3 = t1 × t2
- x = t3
- **3 temporaries**, and no part is repeated

</details>

**19.** Write three-address code for x = a + a × (b − c) + (b − c) × d.

<details><summary>Show the working</summary>

- t1 = b − c
- t2 = a × t1
- t3 = a + t2
- t4 = b − c
- t5 = t4 × d
- t6 = t3 + t5
- x = t6
- **6 temporaries**. A DAG shares equal parts, so only 5 operations are needed.

</details>

**20.** Write three-address code for x = b × b − 4 × a × c.

<details><summary>Show the working</summary>

- t1 = b × b
- t2 = 4 × a
- t3 = t2 × c
- t4 = t1 − t3
- x = t4
- **4 temporaries**, and no part is repeated

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Run-time storage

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

**Parameter passing** is explained in [Unit 3](../unit-03/01-language-design-and-translation.md).

**Symbol table:** name, type, scope, address. Usually a **hash table**; for nested blocks, a stack of tables.

### Intermediate code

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

#### Control flow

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

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. How many temporaries does a × b + c × d need in simple three-address code?
2. Which link in the activation record serves static scope?

<details>
<summary>Show answers</summary>

1. **3**: two products and the sum.
2. The **access link**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Memory areas.* Match each area with its content.

| | List I | | List II |
|---|---|---|---|
| **A** | Code | **I** | Instructions |
| **B** | Static | **II** | Activation records |
| **C** | Stack | **III** | Global variables |
| **D** | Heap | **IV** | Memory asked for while running |

Options:

- (A) A-I, B-IV, C-II, D-III
- (B) A-I, B-III, C-II, D-IV
- (C) A-IV, B-III, C-I, D-II
- (D) A-III, B-I, C-II, D-IV

<details><summary>Show answer</summary>

**(B)** A-I, B-III, C-II, D-IV

Stack and heap usually grow towards each other.

</details>

**Q2.** *Quadruple.* Which quadruples belong to a = b + c × d?

- (A) (×, c, d, t1), (+, b, t1, t2), (=, t2, –, a)
- (B) (=, a, b, t1), (+, t1, c, t2), (×, t2, d, a)
- (C) (×, c, d, a), (+, a, b, a), (=, a, –, a)
- (D) (+, b, c, t1), (×, t1, d, t2), (=, t2, –, a)

<details><summary>Show answer</summary>

**(A)** (×, c, d, t1), (+, b, t1, t2), (=, t2, –, a)

Multiplication comes first. Its result gets the name t1.

</details>

**Q3.** *Activation record.* Which is **not** in an activation record?

- (A) The local variables
- (B) The return address
- (C) The code of the function
- (D) The parameters

<details><summary>Show answer</summary>

**(C)** The code of the function

The code exists only once, however often the function is called.

</details>

**Q4.** *DAG.* How many inner nodes (operations) has the DAG of (a + b) × (a + b)?

- (A) 3
- (B) 4
- (C) 1
- (D) 2

<details><summary>Show answer</summary>

**(D)** 2

The repeated part a + b is drawn only once: one + and one ×.

</details>

**Q5.** *Backpatching.* Backpatching is used mainly to

- (A) Find the live variables in a block
- (B) Allocate registers by graph colouring
- (C) Fill in jump targets that were unknown when the jump was generated
- (D) Remove left recursion from a grammar

<details><summary>Show answer</summary>

**(C)** Lists of incomplete jumps are kept and completed later, so code can be made in one pass.

</details>

**Q6.** *Array addressing.* An array A[5..20] of 4-byte elements has base address 1000. In the form i × 4 + c, the compile-time constant c is

- (A) 980
- (B) 1020
- (C) 995
- (D) 1000

<details><summary>Show answer</summary>

**(A)** c = base − low × width = 1000 − 5 × 4 = 980. Check: A[5] is at 20 + 980 = 1000.

</details>

**Q7.** *Activation tree.* At any moment, the activation records on the run-time stack correspond to

- (A) A path from the root of the activation tree
- (B) All the leaves of the activation tree
- (C) All the children of the root
- (D) The whole activation tree

<details><summary>Show answer</summary>

**(A)** They are the calls that have begun and not finished: the current call and its ancestors.

</details>

## Past papers

11 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 99 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 36, 43 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 23, 30, 54 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 67 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 30, 41 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 71, 72 |
