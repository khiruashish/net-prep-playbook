# Context-free languages

[Back to Unit 8](../08-theory-of-computation-compilers.md)

**Syllabus covered:** pushdown automaton; NPDA; context-free grammar; Chomsky and Greibach normal forms; ambiguity; parse trees; equivalence of PDA and CFG; properties of context-free languages.

## Grammar

**Start here.** Finite automata cannot check matching brackets, because they cannot count without limit. A *context-free grammar* can describe nesting: S → (S)S | ε.

A CFG has variables, terminals, a start symbol and rules with **one variable on the left**.

| Language | Grammar |
|---|---|
| aⁿbⁿ, n ≥ 0 | S → aSb \| ε |
| Palindromes over {a, b} | S → aSa \| bSb \| a \| b \| ε |
| Equal numbers of a and b | S → aSbS \| bSaS \| ε |
| aⁿbᵐ with n > m | S → aSb \| aS \| a |

**Derivation.** *Leftmost* replaces the left variable first; *rightmost* the right one. Each parse tree has exactly one leftmost and one rightmost derivation.

## Ambiguity

**Start here.** "I saw the man with the telescope": who has the telescope? A grammar is *ambiguous* if one string has **two parse trees**.

E → E + E | E × E | id is ambiguous. For id + id × id:

```mermaid
flowchart TD
  subgraph T1["Tree 1: + at the top (correct)"]
    A((+)) --> B[id]
    A --> C((×))
    C --> D[id]
    C --> E[id]
  end
  subgraph T2["Tree 2: × at the top"]
    F((×)) --> G((+))
    F --> H[id]
    G --> I[id]
    G --> J[id]
  end
```

**Cure:** one level for each precedence, and left recursion for left-associative operators:

E → E + T | T, T → T × F | F, F → (E) | id

- *Inherently ambiguous* language: **every** grammar for it is ambiguous, for example {aⁿbⁿcᵐ} ∪ {aⁿbᵐcᵐ}.
- "Is this grammar ambiguous?" is **undecidable**. A deterministic language always has an unambiguous grammar.

## Simplify, then normal forms

**Order:** remove ε-rules → unit rules → useless symbols.

| Form | Rules | A string of length n needs |
|---|---|---|
| **Chomsky (CNF)** | A → BC or A → a | **2n − 1** steps |
| **Greibach (GNF)** | A → aα, α = variables | **n** steps |

**Worked example.** S → aSb | ab in CNF: S → AX | AB, X → SB, A → a, B → b.

**CYK** tests membership with a CNF grammar in O(n³) time. A CNF parse tree of height h has at most 2^(h − 1) leaves.

## Pushdown automaton

**Start here.** Take a finite automaton and give it a stack of plates. It can now count, but it sees only the top plate.

A move reads an input symbol (or ε) and the top of the stack, then changes state and replaces the top.

**aⁿbⁿ:** push an A for each a; pop one for each b; accept if the stack is back to the bottom sign.

```mermaid
stateDiagram-v2
  direction LR
  [*] --> p
  p --> p: a, push A
  p --> q: b, pop A
  q --> q: b, pop A
  q --> f: ε, only Z left
  f --> [*]
```

Accepting by *final state* and by *empty stack* are equal in power for nondeterministic PDAs.

| | DPDA | NPDA |
|---|---|---|
| Choices | None | Allowed |
| Power | **Less** | **More** |
| Example | w c wᴿ | w wᴿ, which must guess the middle |

**Trap.** For finite automata nondeterminism adds no power. For pushdown automata it **does**.

**PDA = CFG:** each CFG becomes a PDA (put the start symbol on the stack; replace variables by rules; match terminals), and each PDA becomes a CFG.

*Two stacks* have the power of a Turing machine.

## Pumping lemma for context-free languages

> w = uvxyz with ∣vxy∣ ≤ p, ∣vy∣ ≥ 1, and uvⁱxyⁱz in L for all i ≥ 0

*Two* pieces are pumped together. aⁿbⁿcⁿ is not context-free: v and y can touch at most two kinds of letters, so the third falls behind.

| Context-free | Not context-free |
|---|---|
| aⁿbⁿ, wwᴿ | aⁿbⁿcⁿ, **ww** |
| aⁱbʲcᵏ with i = j **or** j = k | i = j **and** j = k |
| aⁿbᵐcᵐdⁿ | aⁿbᵐcⁿdᵐ |
| aⁿb²ⁿ | aⁿ with n a square |

**Quick test:** can one stack do it? Nested pairs yes, crossing pairs no.

Over a **one-letter** alphabet each context-free language is regular.

## Closure

| Operation | Regular | Deterministic CFL | CFL |
|---|---|---|---|
| Union | Yes | No | **Yes** |
| Intersection | Yes | No | **No** |
| Complement | Yes | **Yes** | **No** |
| Concatenation, star | Yes | No | Yes |
| Intersection with a regular language | Yes | Yes | **Yes** |

**Why no intersection?** {aⁿbⁿcᵐ} ∩ {aᵐbⁿcⁿ} = {aⁿbⁿcⁿ}.

| Question about a CFG | Decidable? |
|---|---|
| Membership, emptiness, finiteness | Yes |
| Ambiguity, equality, L = Σ*, empty intersection | **No** |

## Check yourself

1. How many steps derive a string of length 6 with a CNF grammar?
2. Is {aⁿbⁿ} ∩ {strings of even length} context-free?
3. Is {aⁿb²ⁿcⁿ} context-free?
4. Which has more power: DPDA or NPDA?

<details>
<summary>Show answers</summary>

1. **11**.
2. **Yes**: a CFL with a regular language.
3. **No**.
4. **NPDA**.

</details>
