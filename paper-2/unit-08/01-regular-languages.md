# Formal languages and regular languages

[Back to Unit 8](../08-theory-of-computation-compilers.md)

**Syllabus covered:** formal language; non-computational problems; diagonal argument; Russell's paradox; DFA; NDFA; equivalence; regular languages, grammars and expressions; properties; pumping lemma; non-regular languages; lexical analysis.

## Why this theory?

**Start here.** It asks two questions. What can a computer do *at all*? And how simple a machine is enough for a given job?

- **Alphabet** Σ: a finite set of symbols, as {0, 1}.
- **String:** a finite sequence. ε is the empty string.
- **Σ\*:** all strings, always infinite (for a non-empty Σ) but countable.
- **Language:** any set of strings. ∅ (no string) and {ε} (one string) are different.

**Counting.** A string of length n has n + 1 prefixes, and at most n(n + 1)/2 + 1 substrings, counting ε.

## Some problems have no program

**Diagonal argument.** Programs are strings, so they can be listed: countable. Languages cannot. Suppose there were a list L₁, L₂, …. Build a new language that contains string i exactly when Lᵢ does **not**. It differs from every one on the list.

| | w₁ | w₂ | w₃ |
|---|---|---|---|
| L₁ | **1** | 0 | 1 |
| L₂ | 0 | **0** | 1 |
| L₃ | 1 | 1 | **1** |
| New | **0** | **1** | **0** |

So there are more languages than programs: *some languages have no program*.

**Russell's paradox.** Let R be the set of all sets that are not members of themselves. Is R in R? Either answer contradicts itself. The barber who shaves exactly those who do not shave themselves is the same puzzle. This self-reference is also behind the halting problem.

## Deterministic finite automaton

**Start here.** A turnstile is locked or unlocked. A coin or a push changes its state. It remembers nothing else. That is a finite automaton: *states and arrows, no other memory*.

A DFA is (Q, Σ, δ, q₀, F). From each state there is **exactly one** arrow for each symbol.

**Example:** strings over {0, 1} that end in 01.

```mermaid
stateDiagram-v2
  direction LR
  [*] --> A
  A --> B: 0
  A --> A: 1
  B --> B: 0
  B --> C: 1
  C --> B: 0
  C --> A: 1
  C --> [*]
```

C is the accepting state (the arrow to the end mark).

**Least number of states**

| Language | States |
|---|---|
| Length divisible by n | n |
| Binary number divisible by n (n odd) | n |
| Contains a fixed string of length n | n + 1 |
| Ends with a fixed string of length n | n + 1 |
| Length exactly n | n + 2 (with a dead state) |
| Length at most n | n + 2 |
| Length at least n | n + 1 |
| n-th symbol from the **right** is 1 | **2ⁿ** (NFA: n + 1) |
| Number of a's divisible by m and b's by n | mn |

## Nondeterministic automaton

**Start here.** An NFA may have no arrow, one or several for a symbol, and may move on ε. It accepts if **some** path ends in an accepting state.

**NFA and DFA have the same power.** The *subset construction* makes each DFA state a set of NFA states. An NFA with n states gives a DFA with **at most 2ⁿ**.

**Worked example.** The NFA for "ends in 01": q₀ loops on 0 and 1; q₀ –0→ q₁; q₁ –1→ q₂.

| DFA state | 0 | 1 |
|---|---|---|
| {q₀} | {q₀, q₁} | {q₀} |
| {q₀, q₁} | {q₀, q₁} | {q₀, q₂} |
| **{q₀, q₂}** | {q₀, q₁} | {q₀} |

These are exactly A, B and C above.

**Minimise a DFA:** remove unreachable states. Separate accepting from the rest. Split a group whenever two members go to *different groups* on some symbol. Repeat. The least DFA is **unique** (apart from names). **Myhill-Nerode:** its states = the number of classes of strings that no ending can tell apart.

**Mealy and Moore** machines give output. For input of length n, Mealy gives n outputs and Moore n + 1.

## Regular expressions

| Expression | Language |
|---|---|
| a + b | a or b |
| ab | a then b |
| a* | Zero or more |
| (0 + 1)*01 | Ends in 01 |
| (0 + 1)*11(0 + 1)* | Contains 11 |
| 0*(10*10*)* | Even number of 1s |

**Laws.** ∅* = ε. (a\*)\* = a\*. (a + b)\* = (a\*b\*)\* = (a\* + b\*)\*. But (a + b)\* ≠ a\* + b\*.

**Arden's rule:** R = Q + RP has the one solution **R = QP\*** if P does not contain ε.

**Three equal descriptions**

```mermaid
flowchart LR
  R[Regular expression] <--> N[NFA] <--> D[DFA] <--> G["Regular grammar: A → aB or a"]
```

Right-linear *or* left-linear grammars are regular. A **mixture** of both may not be.

## Closure and decisions

Regular languages are **closed** under union, intersection, complement, difference, concatenation, star, reversal, homomorphism. **Not** under infinite union, and a *subset* of a regular language need not be regular.

- Every **finite** language is regular.
- **Decidable:** membership, emptiness, finiteness, equivalence.
- Complement: exchange accepting and other states of a **DFA** (not of an NFA).

## Pumping lemma

**Start here.** A DFA with p states that reads p symbols must visit some state twice. That loop can run any number of times.

> If L is regular there is a p such that each w in L with ∣w∣ ≥ p can be cut as w = xyz with ∣xy∣ ≤ p, ∣y∣ ≥ 1 and xyⁱz in L for all i ≥ 0.

**Worked example: aⁿbⁿ is not regular.** Suppose it is, with p. Take aᵖbᵖ. Since ∣xy∣ ≤ p, y has only a's. Then xy²z has more a's than b's: contradiction.

| Regular | Not regular |
|---|---|
| aⁿbᵐ | aⁿbⁿ |
| Equal numbers of 01 and 10 | Equal numbers of 0s and 1s |
| (aa)ⁿ | aⁿ with n prime, or n a square |
| w x wᴿ over {a, b} with w, x of length ≥ 1 | w wᴿ, ww |

(In the last regular case, choose ∣w∣ = 1: it only says that the first and last letters are equal.)

**Trap.** The lemma can only show that a language is **not** regular. Some non-regular languages also satisfy it.

## Lexical analysis

The first phase of a compiler is a DFA at work. It cuts text into **tokens**.

| Word | Meaning | Example |
|---|---|---|
| Lexeme | The actual text | count |
| Token | Its class | identifier |
| Pattern | The rule | letter(letter + digit)* |

`int x = 10;` has **5** tokens. The lexer removes blanks and comments, puts names in the symbol table, and takes the **longest match**. *Lex* makes one from regular expressions.

## Check yourself

1. How many states has the least DFA for "the third symbol from the right is 1"?
2. Count the tokens in `if (a <= b) a++;`
3. Is the language {aⁿ : n is divisible by 3 or 5} regular?
4. How many strings are in the language of (a + ε)(b + ε)?

<details>
<summary>Show answers</summary>

1. **8**.
2. **9**: if ( a <= b ) a ++ ;
3. **Yes**, a union of two regular languages.
4. **4**: ε, a, b, ab.

</details>
