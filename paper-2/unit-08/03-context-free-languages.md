# Context-free languages

[Unit 8: Theory of Computation and Compilers](../08-theory-of-computation-compilers.md)

*Grammars and machines with a stack: ambiguity, normal forms, pushdown automata*

**Exam weight:** 42 questions in 16 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

Check brackets: put each "(" on a pile, take one away for each ")". If the pile is empty at the end, all is well. A machine with a pile is a pushdown automaton.

### Words you need first

| Word | Meaning |
|---|---|
| **Variable** | a symbol to be replaced |
| **Terminal** | a final symbol |
| **Production** | a replacement rule |
| **Parse tree** | the picture of the replacements |
| **Stack** | a pile |

### The whole picture

```mermaid
flowchart TD
S1[S] --> a1["("]
S1 --> S2[S]
S1 --> b1[")"]
S2 --> a2["("]
S2 --> S3[S]
S2 --> b2[")"]
S3 --> e[empty]
```

### Context-free grammar

Rules with one variable on the left, for example S → (S) ∣ ε.

**Advantages**

- Describes nested structures

**Disadvantages and limits**

- Cannot check that a name was declared before use

**Where it is used**

- Programming languages, XML, arithmetic expressions

### Pushdown automaton: the basics

A finite automaton with a stack.

```mermaid
flowchart LR
I[Input] --> C[States]
C <--> S[Stack: push, pop]
C --> A[Accept or reject]
```

**Advantages**

- Can count and match one pair

**Disadvantages and limits**

- Sees only the top of the stack; cannot do aⁿbⁿcⁿ

### Non-deterministic pushdown automaton

May guess. It is stronger than the deterministic one.

**Example:** Palindromes without a middle mark need a guess of the middle.

**Advantages**

- Accepts all context-free languages

**Disadvantages and limits**

- Cannot in general be made deterministic

### Parse tree and derivation

The tree shows which rule made which part. Leftmost and rightmost derivations give the same tree in another order.

**Where it is used**

- The compiler works on this tree

### Ambiguity: the basics

One string has two different parse trees.

**Example:** 1 − 2 − 3 with E → E − E ∣ number: (1 − 2) − 3 or 1 − (2 − 3).

**Disadvantages and limits**

- The compiler would not know the meaning

### Chomsky normal form

Rules only A → BC or A → a.

**Advantages**

- Parse trees become binary; needed for the CYK method

### Greibach normal form

Each rule begins with a terminal: A → aB...

**Advantages**

- Every step reads one letter

### PDA and grammar are equal

Every context-free grammar has a PDA and the reverse.

**Where it is used**

- Write a grammar for people, run an automaton in the machine

### Properties of context-free languages

Union, joining and star keep them context-free. Intersection and complement may not. Emptiness can be decided, ambiguity cannot.

**Where it is used**

- Quick decision whether a language can still be context-free

## Learn

### The basics

A **context-free grammar (CFG)** makes strings using rules. S → aSb | ε means: replace S with aSb, or with nothing.

**Worked example.** Make aabb: S → aSb → aaSbb → aabb. This grammar gives aⁿbⁿ, which no finite automaton can check.

**Parse tree:** a picture of how the string was built. **Leftmost derivation:** always replace the leftmost symbol.

**Ambiguous grammar:** some string has two different parse trees. E → E + E | E × E | a is ambiguous, because a + a × a can be read in two ways. Some languages have only ambiguous grammars; they are **inherently ambiguous**.

**Pushdown automaton (PDA):** a finite automaton with a **stack**. For aⁿbⁿ: push for each a, pop for each b, accept if the stack ends empty.

- **Non-deterministic PDAs** are stronger than **deterministic** ones. They accept all context-free languages, such as even palindromes wwᴿ. Deterministic ones cannot do that one.

**Normal forms:**

- **Chomsky (CNF):** every rule is A → BC or A → a. A string of length n takes 2n − 1 steps.
- **Greibach (GNF):** every rule starts with a terminal: A → aα. It takes n steps.

**CYK algorithm** checks whether a string belongs, using CNF, in O(n³).

**Closed under:** union, concatenation, star. **Not closed under:** intersection, complement. But a context-free language ∩ a regular one is context-free.

**Exam tip.** aⁿbⁿcⁿ and ww are **not** context-free. One stack cannot match three counts.

**Quick check.** A grammar in CNF makes a string of length 5. How many steps?

<details>
<summary>Show the answer</summary>

2 × 5 − 1 = 9.

</details>

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q34.

### Writing grammars, worked

| Language | Grammar |
|---|---|
| aⁿbⁿ, n ≥ 0 | S → aSb ∣ ε |
| aⁿbⁿ, n ≥ 1 | S → aSb ∣ ab |
| Even palindromes over a, b | S → aSa ∣ bSb ∣ ε |
| Balanced brackets | S → (S) ∣ SS ∣ ε |
| aⁿb²ⁿ | S → aSbb ∣ ε |
| Equal a's and b's | S → aSbS ∣ bSaS ∣ ε |

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q78; [December 2019](../../previous-papers/2019.md?id=december-2019) Q43, Q44; [November 2021](../../previous-papers/2021.md?id=november-2021) Q32; [September 2022](../../previous-papers/2022.md?id=september-2022) Q13; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q73.

### Height and steps of a derivation

If each rule puts at most K symbols on the right, a tree of height h has at most Kʰ leaves. So for a string w: h ≥ log_K |w|. If each step adds exactly K − 1 symbols, h ≤ (|w| − 1)/(K − 1).

**Worked example.** K = 2, |w| = 8: the height lies between 3 and 7.

**CNF:** a string of n letters needs exactly 2n − 1 steps: n − 1 to make pairs and n for letters.

**Recognising ambiguity:** find one string with two trees. S → SbS ∣ a gives two for ababa.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q22; [November 2017](../../previous-papers/november-2017-paper-2.md) Q34; [July 2018](../../previous-papers/july-2018-paper-2.md) Q35, Q36.

### Ambiguity and how to remove it

E → E + E ∣ E × E ∣ a gives two trees for a + a × a. Fix it by layers: the operator that binds tighter goes lower.

```text
E → E + T | T
T → T × F | F
F → (E) | a
```

Now × is always done before +. Left recursion makes + work from left to right.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q57; [September 2022](../../previous-papers/2022.md?id=september-2022) Q69.

### Cleaning a grammar

Do it in this order:

1. **Remove ε rules:** find variables that can vanish and add versions without them.
2. **Remove unit rules** A → B: copy B's rules into A.
3. **Remove useless symbols:** those that never give a string, then those never reached from S.

**Worked example.** S → AB ∣ a, A → b, B → B. B never ends, so remove it and S → AB. Then A is not reached. What is left: S → a.

### Cleaning a grammar in the safe order

**Order:** remove ε-rules → remove unit rules (A → B) → remove useless symbols.

**Useless symbols:** first drop those that never end in a word, then those that cannot be reached from S.

**Worked example.** S → AB ∣ a, A → a, B → bB. B never ends, so drop B and S → AB. Then A cannot be reached. Left: S → a.

**In Chomsky normal form,** a word of length n needs exactly 2n − 1 steps. A tree of height h has at most 2^(h − 1) leaves. Example: Height 4: 8 leaves.

**CNF** rules: A → BC or A → a. **GNF** rules: A → a followed by variables.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q49; [November 2021](../../previous-papers/2021.md?id=november-2021) Q38; [September 2022](../../previous-papers/2022.md?id=september-2022) Q12; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q81; [December 2024](../../previous-papers/2024.md?id=december-2024) Q66.

### Chomsky and Greibach forms, worked

```mermaid
flowchart TD
  N0["Remove ε rules"] --> N1
  N1["Remove unit rules"] --> N2
  N2["Remove useless symbols"] --> N3
  N3["Break long rules"] --> N4
  N4["CNF: A → BC or A → a"]
```

S → aSb ∣ ab into CNF:

1. A → a, B → b.
2. S → ASB ∣ AB.
3. Cut the long rule: S → AX ∣ AB, X → SB.

In **CNF** a parse tree for length n has 2n − 1 steps and height at least log₂ n + 1. In **GNF** S → aSB ∣ aB, B → b: each step gives one letter.

### Pushdown automaton, worked

For aⁿbⁿ (n ≥ 1), stack starts with Z.

| State | Read | Top | Do | Next |
|---|---|---|---|---|
| q0 | a | Z or a | Push a | q0 |
| q0 | b | a | Pop | q1 |
| q1 | b | a | Pop | q1 |
| q1 | ε | Z | Accept | q2 |

A PDA accepts by **final state** or by **empty stack**; for non-deterministic ones both are equally powerful.

**CFG to PDA:** push S; replace a variable on top by its rule; match letters on top with the input. So CFGs and PDAs describe the same languages.

**Asked in:** [November 2021](../../previous-papers/2021.md?id=november-2021) Q37; [September 2022](../../previous-papers/2022.md?id=september-2022) Q16.

### Linear and deterministic context-free languages

**Linear grammar:** at most one variable on the right side. S → aSb ∣ ab is linear.

Regular ⊂ linear ⊂ context-free.

**Deterministic CFLs** can be read by a DPDA, with no guessing. aⁿbⁿ is one. {aⁿbⁿ} ∪ {aⁿb²ⁿ} is **not**: the machine must guess whether to pop once or twice. "Equal numbers of a and b" is deterministic but **not linear**.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q23, Q61; [July 2018](../../previous-papers/july-2018-paper-2.md) Q34, Q38; [December 2019](../../previous-papers/2019.md?id=december-2019) Q47; [November 2020](../../previous-papers/2020.md?id=november-2020) Q29; [November 2021](../../previous-papers/2021.md?id=november-2021) Q34; [September 2022](../../previous-papers/2022.md?id=september-2022) Q92; [June 2023](../../previous-papers/2023.md?id=june-2023) Q40; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q49; [June 2026](../../previous-papers/2026.md?id=june-2026) Q117.

### Which counts can one stack check?

| Language | CFL? | Why |
|---|---|---|
| aⁱbʲcᵏ, i = j or j = k | Yes, not deterministic | Guess which pair to check |
| aⁱbʲcᵏ, i + j = k | Yes | Push a and b, pop with c |
| aⁱbʲcᵏdˡ, i = l and j = k | Yes | Nested pairs |
| aⁱbʲcᵏdˡ, i = k and j = l | No | Crossed pairs |
| aⁱbʲcᵏ, i = j = k | No | Three equal counts |

**Rule:** pairs that are **nested** or side by side are fine; pairs that **cross** are not.

**Membership** is decided by **CYK** in O(n³) time. Its table needs O(n²) boxes, each holding up to m variables: **O(n²m)** space.

**Deterministic CFLs** are closed under complement, not under union or intersection. **General CFLs** are not closed under complement.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q35, Q36; [December 2019](../../previous-papers/2019.md?id=december-2019) Q48; [November 2021](../../previous-papers/2021.md?id=november-2021) Q33; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q58; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q90; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q106, Q121; [June 2026](../../previous-papers/2026.md?id=june-2026) Q121.

### Properties and the pumping lemma

| Operation | CFL | Deterministic CFL |
|---|---|---|
| Union | Yes | No |
| Concatenation | Yes | No |
| Star | Yes | No |
| Intersection | No | No |
| Complement | No | Yes |
| With a regular language (∩) | Yes | Yes |

**Worked example.** aⁿbⁿcᵐ and aᵐbⁿcⁿ are context-free. Their intersection aⁿbⁿcⁿ is not.

**Pumping lemma for CFLs:** a long string is uvwxy, with |vwx| ≤ p and v, x not both empty, and uvⁱwxⁱy stays in the language for every i. In aᵖbᵖcᵖ, v and x can touch at most two kinds of letters, so pumping breaks the balance.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q27; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q29.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: From a grammar to its language

Write the few shortest strings first. The pattern then shows itself. Each answer was tested on all strings up to length 6.

**1.** Which language does this grammar make? S → aSb ∣ ab

<details><summary>Show the working</summary>

- Shortest strings: ab, aabb, aaabbb
- Each step adds one a in front and one b behind.
- **aⁿbⁿ, n ≥ 1**

</details>

**2.** Which language does this grammar make? S → aSb ∣ ε

<details><summary>Show the working</summary>

- Shortest strings: ε, ab, aabb, aaabbb
- The same, but the empty string is allowed.
- **aⁿbⁿ, n ≥ 0**

</details>

**3.** Which language does this grammar make? S → aS ∣ ε

<details><summary>Show the working</summary>

- Shortest strings: ε, a, aa, aaa, aaaa
- Any number of a’s.
- **a&#42;**

</details>

**4.** Which language does this grammar make? S → aS ∣ b

<details><summary>Show the working</summary>

- Shortest strings: b, ab, aab, aaab, aaaab
- Some a’s, then one b.
- **a&#42;b**

</details>

**5.** Which language does this grammar make? S → aSa ∣ bSb ∣ c

<details><summary>Show the working</summary>

- Shortest strings: c, aca, bcb, aacaa, abcba
- The right side is the mirror of the left, with c in the middle.
- **wcwᴿ**

</details>

**6.** Which language does this grammar make? S → aSa ∣ bSb ∣ ε

<details><summary>Show the working</summary>

- Shortest strings: ε, aa, bb, aaaa, abba
- Letters are added in pairs, one on each side.
- **palindromes of even length**

</details>

**7.** Which language does this grammar make? S → aSa ∣ bSb ∣ a ∣ b

<details><summary>Show the working</summary>

- Shortest strings: a, b, aaa, aba, bab
- One letter stays in the middle.
- **palindromes of odd length**

</details>

**8.** Which language does this grammar make? S → aSbb ∣ ε

<details><summary>Show the working</summary>

- Shortest strings: ε, abb, aabbbb
- Two b’s for each a.
- **aⁿb²ⁿ, n ≥ 0**

</details>

**9.** Which language does this grammar make? S → aaSb ∣ ε

<details><summary>Show the working</summary>

- Shortest strings: ε, aab, aaaabb
- Two a’s for each b.
- **a²ⁿbⁿ, n ≥ 0**

</details>

**10.** Which language does this grammar make? S → AB, A → aA ∣ a, B → bB ∣ b

<details><summary>Show the working</summary>

- Shortest strings: ab, aab, abb, aaab, aabb
- The two parts grow on their own.
- **aᵐbⁿ, m ≥ 1, n ≥ 1**

</details>

**11.** Which language does this grammar make? S → SS ∣ aSb ∣ ε

<details><summary>Show the working</summary>

- Shortest strings: ε, ab, aabb, abab, aaabbb
- Every a is closed by a later b.
- **balanced strings, with a as "(" and b as ")"**

</details>

**12.** Which language does this grammar make? S → aSb ∣ aS ∣ ε

<details><summary>Show the working</summary>

- Shortest strings: ε, a, aa, ab, aaa
- Extra a’s may be added.
- **aᵐbⁿ, m ≥ n ≥ 0**

</details>

**13.** Which language does this grammar make? S → aSb ∣ Sb ∣ ε

<details><summary>Show the working</summary>

- Shortest strings: ε, b, ab, bb, abb
- Extra b’s may be added.
- **aᵐbⁿ, 0 ≤ m ≤ n**

</details>

**14.** Which language does this grammar make? S → aSc ∣ B, B → bB ∣ ε

<details><summary>Show the working</summary>

- Shortest strings: ε, b, ac, bb, abc
- The a’s and c’s match, and the b’s are free.
- **aⁿbᵐcⁿ, n, m ≥ 0**

</details>

**15.** Which language does this grammar make? S → aSc ∣ T, T → bTc ∣ ε

<details><summary>Show the working</summary>

- Shortest strings: ε, ac, bc, aacc, abcc
- Each a and each b brings one c.
- **aⁿbᵐcⁿ⁺ᵐ, n, m ≥ 0**

</details>

**16.** Which language does this grammar make? S → AC, A → aAb ∣ ε, C → cC ∣ ε

<details><summary>Show the working</summary>

- Shortest strings: ε, c, ab, cc, abc
- The a’s and b’s match, and the c’s are free.
- **aⁿbⁿcᵐ, n, m ≥ 0**

</details>

**17.** Which language does this grammar make? S → aaS ∣ ε

<details><summary>Show the working</summary>

- Shortest strings: ε, aa, aaaa, aaaaaa
- Two a’s are added each time.
- **an even number of a’s**

</details>

**18.** Which language does this grammar make? S → aB, B → bS ∣ b

<details><summary>Show the working</summary>

- Shortest strings: ab, abab, ababab
- a and b take turns.
- **(ab)ⁿ, n ≥ 1**

</details>

**19.** Which language does this grammar make? S → aSbS ∣ bSaS ∣ ε

<details><summary>Show the working</summary>

- Shortest strings: ε, ab, ba, aabb, abab
- Every a is paired with a b.
- **equal numbers of a’s and b’s, in any order**

</details>

**20.** Which language does this grammar make? S → bS ∣ aA, A → aA ∣ bA ∣ ε

<details><summary>Show the working</summary>

- Shortest strings: a, aa, ab, ba, aaa
- After the first a, anything may follow.
- **strings with at least one a**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Grammar

**Start here.** Finite automata cannot check matching brackets, because they cannot count without limit. A *context-free grammar* can describe nesting: S → (S)S | ε.

A CFG has variables, terminals, a start symbol and rules with **one variable on the left**.

| Language | Grammar |
|---|---|
| aⁿbⁿ, n ≥ 0 | S → aSb \| ε |
| Palindromes over {a, b} | S → aSa \| bSb \| a \| b \| ε |
| Equal numbers of a and b | S → aSbS \| bSaS \| ε |
| aⁿbᵐ with n > m | S → aSb \| aS \| a |

**Derivation.** *Leftmost* replaces the left variable first; *rightmost* the right one. Each parse tree has exactly one leftmost and one rightmost derivation.

### Ambiguity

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

### Simplify, then normal forms

**Order:** remove ε-rules → unit rules → useless symbols.

| Form | Rules | A string of length n needs |
|---|---|---|
| **Chomsky (CNF)** | A → BC or A → a | **2n − 1** steps |
| **Greibach (GNF)** | A → aα, α = variables | **n** steps |

**Worked example.** S → aSb | ab in CNF: S → AX | AB, X → SB, A → a, B → b.

**CYK** tests membership with a CNF grammar in O(n³) time. A CNF parse tree of height h has at most 2^(h − 1) leaves.

### Pushdown automaton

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

### Pumping lemma for context-free languages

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

### Closure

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

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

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

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Ambiguous grammar.* Which grammar is ambiguous?

- (A) S → S + S ∣ a
- (B) S → aSa ∣ bSb ∣ c
- (C) S → aSb ∣ ε
- (D) S → aS ∣ b

<details><summary>Show answer</summary>

**(A)** S → S + S ∣ a

a + a + a has two parse trees. In the other grammars each word has only one.

</details>

**Q2.** *CNF steps.* A grammar is in Chomsky normal form. How many rule steps make a word of length 6?

- (A) 5
- (B) 12
- (C) 11
- (D) 6

<details><summary>Show answer</summary>

**(C)** 11

n − 1 = 5 steps make the variables and n = 6 steps make the letters: 2n − 1 = 11.

</details>

**Q3.** *Language of a grammar.* S → aSbb ∣ ε generates

- (A) {aⁿbⁿ ∣ n ≥ 0}
- (B) (abb)\*
- (C) {a²ⁿbⁿ ∣ n ≥ 0}
- (D) {aⁿb²ⁿ ∣ n ≥ 0}

<details><summary>Show answer</summary>

**(D)** {aⁿb²ⁿ ∣ n ≥ 0}

Every step puts one a on the left and two b's on the right.

</details>

**Q4.** *Which are context-free?.* Which languages are context-free?

- **A.** {aⁿbⁿcᵐ ∣ n, m ≥ 0}
- **B.** {aⁿbⁿcⁿ ∣ n ≥ 0}
- **C.** {aⁿbᵐcᵐ⁺ⁿ ∣ n, m ≥ 0}
- **D.** {ww ∣ w over {a, b}}

Options:

- (A) C only
- (B) A and C only
- (C) A and B only
- (D) A, B and C only

<details><summary>Show answer</summary>

**(B)** A and C only

One stack can check one pair, or nested pairs. It cannot check three equal counts or a plain copy.

</details>

**Q5.** *Closure.* The family of context-free languages is closed under

- **A.** Union
- **B.** Intersection
- **C.** Joining (concatenation)
- **D.** Complement

Options:

- (A) A and C only
- (B) C only
- (C) C and D only
- (D) A and D only

<details><summary>Show answer</summary>

**(A)** A and C only

The intersection of two CFLs can be {aⁿbⁿcⁿ}, which is not context-free. Because union is closed, complement cannot be.

</details>

**Q6.** *Cleaning a grammar.* Put the safe order of cleaning a grammar for CNF.

- **A.** Remove unit rules
- **B.** Remove ε-rules
- **C.** Remove useless symbols
- **D.** Break long right sides into pairs

Options:

- (A) B, C, D, A
- (B) B, D, C, A
- (C) B, A, C, D
- (D) B, A, D, C

<details><summary>Show answer</summary>

**(C)** B, A, C, D

Removing ε-rules can create unit rules, so it comes first.

</details>

**Q7.** *Automata and languages.* Match each machine with its language family.

| | List I | | List II |
|---|---|---|---|
| **A** | Finite automaton | **I** | Recursively enumerable |
| **B** | Pushdown automaton | **II** | Context-sensitive |
| **C** | Linear bounded automaton | **III** | Regular |
| **D** | Turing machine | **IV** | Context-free |

Options:

- (A) A-I, B-IV, C-III, D-II
- (B) A-III, B-IV, C-II, D-I
- (C) A-III, B-I, C-II, D-IV
- (D) A-III, B-I, C-IV, D-II

<details><summary>Show answer</summary>

**(B)** A-III, B-IV, C-II, D-I

More memory means a larger family: none, a stack, a tape as long as the input, an endless tape.

</details>

**Q8.** *Deterministic PDA.* Read the assertion and the reason, then choose.

- **Assertion A:** Deterministic and non-deterministic pushdown automata accept the same languages.
- **Reason R:** Even-length palindromes {wwᴿ} need a guess of where the middle is.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

No deterministic PDA accepts {wwᴿ}, but a non-deterministic one does. For finite automata, guessing adds no power.

</details>

## Past papers

34 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 117, 121 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 106, 121 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 66 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 49, 90 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 34, 40 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 58, 73, 81 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 29 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 12, 13, 16, 69, 92 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 32, 33, 34, 37, 38 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 27, 29, 57 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 43, 44, 47, 48, 49 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 78 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 35, 36 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q22: Height of a derivation tree with K symbols on each right side.
- Q23: aⁿbⁿ with n ≠ 100, and equal numbers of a, b, c.
- Q61: Statements on deterministic and linear languages.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q34: Three statements on grammars.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q34: Which grammars' languages can a PDA recognise?
- Q35: Productions needed to derive n terminals in Chomsky normal form.
- Q36: S → SbS | a, and S → aB | ab with B → b possible.
- Q38: 0ⁿ1ⁿ2ⁿ
