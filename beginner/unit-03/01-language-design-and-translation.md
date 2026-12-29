# Language design and translation

[Back to Unit 3 lessons](../unit-03.md) · [Detailed notes for this unit](../../paper-2/03-programming-languages-graphics.md)

*How languages are designed and turned into machine steps: models, binding, virtual computers*

**In this lesson:** the basics; Language models and programming environments; Binding times; Syntax: BNF and EBNF; Stages in translation; Formal translation models.

**Exam weight:** 2 questions in 2 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

A **program** is a set of instructions. People write it in a **high-level language** such as C or Java. The machine understands only 0s and 1s, so it must be translated.

- A **compiler** translates the whole program first, then you run it. Like translating a full book.
- An **interpreter** translates and runs line by line. Like a live translator.

**Language styles (paradigms):**

- **Imperative / procedural:** give steps in order (C).
- **Object-oriented:** objects with data and actions (C++, Java).
- **Functional:** build answers from functions (Lisp, Haskell).
- **Logic:** state facts and rules, then ask questions (Prolog).

**Syntax** is the grammar of the language. **Semantics** is the meaning. "The chair ate Monday" has correct syntax and no sensible meaning.

**Binding** means fixing a property, such as a variable's type or address. **Static binding** happens before running. **Dynamic binding** happens while running.

A **virtual computer** is a machine imagined in software. Java programs run on the Java Virtual Machine, so the same program runs on many systems.

Good languages are clear, consistent, easy to read, reliable, portable and cheap to use.

**Worked example.** Find the binding times for "int x = 5" as a local variable in C: the type int is bound at compile time. The memory address of a local x is bound at run time, when the function starts.

**Exam tip.** Early binding is usually faster. Late binding is more flexible.

**Quick check.** Which shows errors one line at a time as it runs?

<details>
<summary>Show the answer</summary>

An interpreter.

</details>

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q5.

## Language models and programming environments

A **programming environment** is the set of tools you work with: editor, compiler, debugger, library. An **IDE** puts them together, such as Eclipse or VS Code.

**A good language has:** clarity, **orthogonality** (features combine freely without special exceptions), support for abstraction, easy checking, portability and low cost of use.

## Binding times

A **binding** joins a name to a property. Its time matters.

| Time | Example |
|---|---|
| Language design | + means addition |
| Language implementation | How many bytes an int has |
| Compile | x is an int |
| Link | Which code printf refers to |
| Load | Address of a global variable |
| Run | Value of x; address of a local variable |

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q9.

## Syntax: BNF and EBNF

Grammar is written in **BNF** (Backus-Naur form). ::= means "is made of".

```text
<digit>  ::= 0 | 1 | 2 | ... | 9
<number> ::= <digit> | <digit> <number>
```

**EBNF** adds { } for repeat and [ ] for optional: number = digit { digit }. **Syntax diagrams** show the same with arrows.

**Regular grammars** describe words (tokens). **Context-free grammars** describe sentences (statements).

## Stages in translation

```mermaid
flowchart LR
  S[Source code] --> L[Lexical: words] --> P[Syntax: structure] --> M[Semantic: meaning] --> O[Optimise] --> C[Generate code] --> K[Link and load]
```

The first three are the **analysis** (front end). The rest are the **synthesis** (back end). See [lexical and syntax analysis](../unit-08/06-lexical-and-syntax-analysis.md).

## Formal translation models

Theory gives each stage a machine: a **finite automaton** for words, a **pushdown automaton** for grammar, and **attribute grammars** for meaning.

**Three ways to define meaning (semantics):**

- **Operational:** show what a simple machine would do.
- **Denotational:** treat the program as a mathematical function.
- **Axiomatic:** use logic. {P} S {Q} means: if P is true before S, then Q is true after it (**Hoare logic**).

**Worked example.** {x = 5} x := x + 1 {x = 6}. This is true, so the statement is correct for this purpose.

---

[Previous: Multiprocessors](../unit-02/12-multiprocessors.md) · [Next: Data types and control](../unit-03/02-data-types-and-control.md)
