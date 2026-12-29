# System software

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*Helper programs: assemblers, macro processors, compilers, interpreters, linkers, loaders, debuggers*

**In this lesson:** the basics; Machine, assembly and high-level languages; From source to running program; Compiler and interpreter compared; Linking and relocation, worked; Macros in detail; Loaders and debuggers; Lex, YACC and what the linker does; Matching the system programs; Load-and-go assembler.

**Exam weight:** 6 questions in 5 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

**System software** runs the computer and helps other programs. **Application software** does jobs for you, such as a browser.

From your code to a running program:

- **Preprocessor:** handles lines such as #include.
- **Compiler:** turns C code into assembly or object code.
- **Assembler:** turns assembly into object code.
- **Linker:** joins your code with library code into one file.
- **Loader:** puts the program into memory and starts it.

A **two-pass assembler** makes two trips. **Pass 1** gives addresses and builds the **symbol table**. **Pass 2** produces the machine code. This solves the **forward reference**: using a label before it is defined.

A **macro** is a short name for a group of lines. The **macro processor** pastes the full lines wherever the name appears.

**Worked example.** Macro or function? A macro used 10 times is copied 10 times: larger program, no call delay. A function has one copy: smaller program, a small delay for each call.

**Loader jobs:** **allocation** (find space), **linking**, **relocation** (adjust the addresses) and **loading**. An **absolute loader** uses fixed addresses. A **relocating loader** can place the program anywhere. **Dynamic linking** joins library code only at run time, so programs share one copy (DLL files).

An **interpreter** runs code directly. A **debugger** pauses a program so that you can look inside, using **breakpoints**.

**Exam tip.** Table names: MOT (machine opcodes), POT (pseudo-opcodes), ST (symbols), LT (literals), MNT and MDT (macro names and definitions).

**Quick check.** Which program joins several object files into one?

<details>
<summary>Show the answer</summary>

The linker.

</details>

## Machine, assembly and high-level languages

| | Machine | Assembly | High-level |
|---|---|---|---|
| Looks like | 1011 0001 | ADD R1, R2 | total = a + b |
| Needs | Nothing | Assembler | Compiler or interpreter |
| Portable | No | No | Yes |
| Speed of writing | Very slow | Slow | Fast |

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q9.

## From source to running program

```mermaid
flowchart LR
  A[prog.c] -->|Preprocessor| B[prog.i] -->|Compiler| C[prog.s] -->|Assembler| D[prog.o] -->|Linker + libraries| E[prog.exe] -->|Loader| F[Running in memory]
```

## Compiler and interpreter compared

| | Compiler | Interpreter |
|---|---|---|
| Translates | Whole program | One statement at a time |
| Running speed | Faster | Slower |
| Errors | Shown together | Stops at the first |
| Makes a separate file | Yes | No |
| Examples | C, C++ | Python shell, BASIC |

A **just-in-time (JIT)** compiler translates the busy parts while running, as in Java. A **cross compiler** runs on one machine and makes code for another. A compiler written in its own language is built by **bootstrapping**.

## Linking and relocation, worked

File A is placed at address 0 and calls function f, which is in file B. The linker puts B after A, at address 200. If f is at place 30 in B, its final address is 230, and the call in A is corrected to 230.

- **External reference:** a name used here and defined elsewhere.
- **Relocation:** adjusting addresses because the program was moved.
- **Static linking:** library code is copied in. Large file, no surprises.
- **Dynamic linking:** joined while loading or running. Small file, shared copy (.dll, .so).

## Macros in detail

```text
MACRO
INCR  &X
      LDA &X
      ADD ONE
      STA &X
MEND
INCR  TOTAL      / becomes three lines with TOTAL
```

&X is a **parameter**. **Conditional macros** (AIF, AGO) keep or skip lines. **Nested macros** use one macro inside another. Expansion happens before assembly, so it adds no delay when running.

## Loaders and debuggers

| Loader | Point |
|---|---|
| Compile-and-go | Runs at once; nothing saved |
| Absolute | Fixed addresses given by the programmer |
| Relocating | Can go anywhere |
| Direct linking | Joins several parts; the most general |
| Dynamic | Loads a part only when needed |

A **debugger** lets you stop at a breakpoint, run one step, look at variables and see which function called which (**stack trace**).

## Lex, YACC and what the linker does

**Lex** takes regular expressions and makes a scanner. **YACC** takes a grammar and makes an LALR parser.

**Linker:** joins object files, resolves external names, relocates. **Loader:** brings the program into memory. **Not** a linker's job: allocating memory at run time.

**Good programming habits (modular programming):** small modules, one entry and one exit, clear interfaces, little shared data, meaningful names. **Structured programming** uses only sequence, choice and loop: the **Böhm-Jacopini** theorem says these are enough.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q33, Q35.

## Matching the system programs

| Program | In one line |
|---|---|
| Macro processor | Expands short names into code |
| Assembler | Assembly → object code |
| Compiler | High-level → object or machine code |
| Loader | Gives memory, relocates, starts |
| Linker | Joins object files |
| Cross compiler | Runs on machine A, makes code for machine B |

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q90; [June 2026](../../previous-papers/sessions/june-2026.md) Q96.

## Load-and-go assembler

It writes the machine code **straight into memory** and starts it. No object file is made, so it is quick for small student programs, but the program must be assembled again every time.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q97.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q33: Which tool specifies lexical and syntax analysis?
- Q35: Functions of a linker.

---

[Previous: Big data and NoSQL](../unit-04/09-big-data-and-nosql.md) · [Next: Operating system basics](../unit-05/02-operating-system-basics.md)
