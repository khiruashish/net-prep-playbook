# Turing machines

[Back to Unit 8 lessons](../unit-08.md) · [Detailed notes for this unit](../../paper-2/08-theory-of-computation-compilers.md)

*The simplest model of a full computer, and context-sensitive languages*

**In this lesson:** the basics; A Turing machine at work; Variations of the Turing machine; Models of computation and the Church-Turing thesis; Recursive and recursively enumerable, compared; Grammars and the Chomsky hierarchy; The universal Turing machine.

## The basics

A **Turing machine (TM)** is the simplest model of a full computer. It has an endless **tape** of cells, a **head** that reads, writes and moves left or right, and a set of states. Imagine a person with a very long paper strip, a pencil, an eraser and a small rule book.

Each rule says: in this state, seeing this symbol → write this, move this way, go to that state.

**Worked example.** Check aⁿbⁿ: mark the first a as X, go right to the first b and mark it Y, come back, repeat. If all are marked together, accept.

**Results:** the machine may **accept**, **reject**, or **run forever**.

- **Recursive (decidable) language:** some TM always stops with yes or no.
- **Recursively enumerable (RE):** some TM says yes for members, but may run forever for the others.

**Church-Turing thesis:** anything that can be worked out by a step-by-step method can be done by a Turing machine.

**Same power as the basic TM:** many tapes, many heads, non-deterministic, two-way endless tape. They may be faster, but cannot solve more. A PDA with **two stacks** is also equal to a TM.

**Universal Turing machine:** reads the description of another machine and copies its behaviour. This is the idea behind stored programs.

**Context-sensitive languages** are accepted by a **linear bounded automaton**: a TM that may use only the space of its input. aⁿbⁿcⁿ is one. In its grammar rules, the right side is never shorter than the left.

**Exam tip.** If a language and its complement are both RE, then the language is recursive.

**Quick check.** Is every recursive language also RE?

<details>
<summary>Show the answer</summary>

Yes. The reverse is not true.

</details>

## A Turing machine at work

Add 1 to a binary number: go to the right end, then change 1s to 0 while moving left; when you meet 0 or a blank, write 1 and stop.

**Worked example.** 1011: last 1 → 0, next 1 → 0, then 0 → 1. Result 1100. (11 + 1 = 12.)

| State | Read | Write | Move | Next |
|---|---|---|---|---|
| right | 0 or 1 | same | R | right |
| right | blank | blank | L | carry |
| carry | 1 | 0 | L | carry |
| carry | 0 or blank | 1 | stay | done |

## Variations of the Turing machine

Many tapes, many heads, a two-way endless tape, a two-dimensional tape, a "stay" move, non-determinism: all have **the same power**. They differ only in speed. A many-tape machine with t steps can be copied on one tape in about t² steps. Copying a non-deterministic one may take exponential time.

**Weaker:** read-only head (only regular languages), tape limited to the input (**LBA**).

## Models of computation and the Church-Turing thesis

Lambda calculus, recursive functions, Post systems, two-stack machines, counter machines with two counters, and your laptop with endless memory can all compute the same things. This is why we believe the **Church-Turing thesis**. It is a thesis and not a theorem, because "step-by-step method" is not a mathematical term.

## Recursive and recursively enumerable, compared

| | Recursive | RE |
|---|---|---|
| Machine on "yes" | Stops | Stops |
| Machine on "no" | Stops | May run for ever |
| Complement | Recursive | RE only if the language is recursive |
| Union, intersection | Closed | Closed |
| Also called | Decidable | Semi-decidable |

**Useful facts:** if L and its complement are both RE, both are recursive: run the two machines side by side. An **enumerator** is a machine that prints all strings of an RE language.

## Grammars and the Chomsky hierarchy

| Type | Rules | Machine | Example |
|---|---|---|---|
| 0 Unrestricted | Any α → β | Turing machine | Halting language |
| 1 Context-sensitive | Right side not shorter | LBA | aⁿbⁿcⁿ |
| 2 Context-free | One variable on the left | PDA | aⁿbⁿ |
| 3 Regular | Variable at one end | DFA | a\*b\* |

Every type is properly inside the one above it (leaving aside the empty string for type 1).

## The universal Turing machine

Write a machine's table as a string of 0s and 1s and put it on the tape with the input. A **universal** machine reads both and acts as that machine. So one machine can run all programs, as your phone does.

---

[Previous: Context-free languages](../unit-08/03-context-free-languages.md) · [Next: Unsolvable problems](../unit-08/05-unsolvable-problems.md)
