# Turing machines and undecidability

[Back to Unit 8](../08-theory-of-computation-compilers.md)

**Syllabus covered:** standard Turing machine and variations; universal machine; Church-Turing thesis; recursive and recursively enumerable languages; context-sensitive languages; unrestricted grammars; Chomsky hierarchy; construction of machines; halting problem; Post correspondence problem; unsolvable problems for CFLs; complexity; tractable and intractable problems.

## Turing machine

**Start here.** Imagine a clerk with an endless paper strip. He looks at one square, may change it, moves one step left or right, and remembers which rule he is using. This simple clerk can do everything that any computer can.

δ(q, X) = (p, Y, L or R): in state q reading X, write Y, move, go to state p.

**Three results:** accept, reject, or run for ever.

### Machine for aⁿbⁿ

Mark one a, go right and mark one b, come back, repeat.

| State | a | b | X | Y | Blank |
|---|---|---|---|---|---|
| q₀ | X, R, q₁ | – | – | Y, R, q₃ | – |
| q₁ | a, R, q₁ | Y, L, q₂ | – | Y, R, q₁ | – |
| q₂ | a, L, q₂ | – | X, R, q₀ | Y, L, q₂ | – |
| q₃ | – | – | – | Y, R, q₃ | **accept** |

On aabb the tape becomes: Xabb → XaYb → XXYb → **XXYY**, accept. It takes O(n²) steps.

**Variations with equal power:** many tapes, two-way tape, many heads, nondeterminism, stay move, two stacks, a queue. They change only the *speed*: k tapes cost at most a square; nondeterminism seems to cost an exponential.

**Less power:** a machine that cannot write = DFA. A tape limited to the input = *linear bounded automaton*.

**Universal machine:** reads the *description* of a machine M and an input w, and imitates M. It is the idea of the stored program, as the JVM reads bytecode.

**Church-Turing thesis:** whatever can be computed by any clear step-by-step method can be computed by a Turing machine. It is a *thesis*, not a theorem, because "clear method" has no formal definition.

## Two kinds of languages

| | Recursive (decidable) | Recursively enumerable (RE) |
|---|---|---|
| For w in L | Halts and accepts | Halts and accepts |
| For w not in L | Halts and rejects | Rejects **or runs for ever** |

> L is recursive **if and only if** both L and its complement are RE.

| Closed under | Recursive | RE |
|---|---|---|
| Union, intersection | Yes | Yes |
| Complement | **Yes** | **No** |

If L is RE but not recursive, its complement is **not** RE.

## Chomsky hierarchy

| Type | Language | Grammar | Machine |
|---|---|---|---|
| 0 | RE | Unrestricted | Turing machine |
| 1 | Context-sensitive | αAβ → αγβ, never shorter | Linear bounded automaton |
| 2 | Context-free | A → γ | NPDA |
| 3 | Regular | A → aB, A → a | Finite automaton |

```mermaid
flowchart LR
  R[Regular] --> D[Deterministic CFL] --> C[CFL] --> S[Context-sensitive] --> E[Recursive] --> RE[RE] --> A[All languages]
```

Each is a *proper* part of the next. Examples: aⁿbⁿcⁿ is context-sensitive; the halting problem is RE but not recursive.

## The halting problem

**Start here.** Could a program H look at any program and input and say, always correctly, "it stops" or "it runs for ever"? No.

**Proof.** Suppose H exists. Write:

```text
D(program p):
    if H(p, p) says "stops": loop for ever
    else: stop
```

Run D(D). If H says that it stops, it loops. If H says that it loops, it stops. H is wrong in either case, so H cannot exist. It is Russell's paradox again.

Halting is **RE**: just run the program, and say yes if it stops.

## Reductions

If you could solve B, you could solve A. But A is unsolvable, so B is too. This is **A ≤ B**.

- A ≤ B and A undecidable → B undecidable.
- A ≤ B and B decidable → A decidable.

**Rice's theorem:** every *non-trivial* property of the **language** of a Turing machine is undecidable. "Does it accept ε?" "Is its language finite?" are undecidable. "Has it more than 5 states?" is about the *machine*, so it is decidable.

### Post correspondence problem

Dominoes have a top and a bottom string. Can you lay a row (repeats allowed) so that the top reads like the bottom?

| Domino | 1 | 2 | 3 |
|---|---|---|---|
| Top | a | ab | bba |
| Bottom | baa | aa | bb |

The row 3, 2, 3, 1 gives top **bba·ab·bba·a** and bottom **bb·aa·bb·baa**: both are bbaabbbaa. So it has a solution. In general the question is **undecidable** (with a one-letter alphabet it is decidable).

## Decidability table

| Question | Regular | CFL | Context-sensitive | Recursive | RE |
|---|---|---|---|---|---|
| w in L? | Yes | Yes | Yes | Yes | **No** |
| L empty? | Yes | Yes | No | No | No |
| L finite? | Yes | Yes | No | No | No |
| L = Σ*? | Yes | No | No | No | No |
| L₁ = L₂? | Yes | **No** | No | No | No |

(Yes = decidable. For *deterministic* CFLs equality is decidable.)

## Complexity

Decidable problems still differ in cost. Time and space are measured on a Turing machine.

- **Tractable:** polynomial time (P). **Intractable:** no polynomial method exists, or none is known.
- P ⊆ NP ⊆ PSPACE ⊆ EXPTIME, and P ≠ EXPTIME is proved.
- **Savitch:** NPSPACE = PSPACE.

P, NP and reductions are explained in [Unit 7](../unit-07/07-lower-bounds-and-complexity.md).

**Expert note.** *Busy beaver:* the greatest number of steps of a halting n-state machine grows faster than any computable function. If it were computable, halting could be decided.

## Check yourself

1. L and its complement are both RE. What is L?
2. Which machine accepts context-sensitive languages?
3. Is "does program P have a line that is never executed?" decidable?
4. A ≤ B, and A is decidable. What do we know about B?

<details>
<summary>Show answers</summary>

1. **Recursive**.
2. **Linear bounded automaton**.
3. **No**, in general.
4. **Nothing**.

</details>
