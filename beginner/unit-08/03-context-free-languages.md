# Context-free languages

[Back to Unit 8 lessons](../unit-08.md) · [Detailed notes for this unit](../../paper-2/08-theory-of-computation-compilers.md)

*Grammars and machines with a stack: ambiguity, normal forms, pushdown automata*

**In this lesson:** the basics; Writing grammars, worked; Ambiguity and how to remove it; Cleaning a grammar; Chomsky and Greibach forms, worked; Pushdown automaton, worked; Properties and the pumping lemma; Linear and deterministic context-free languages; Height and steps of a derivation; Which counts can one stack check?; Cleaning a grammar in the safe order.

**Exam weight:** 42 questions in 16 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q34.

## Writing grammars, worked

| Language | Grammar |
|---|---|
| aⁿbⁿ, n ≥ 0 | S → aSb ∣ ε |
| aⁿbⁿ, n ≥ 1 | S → aSb ∣ ab |
| Even palindromes over a, b | S → aSa ∣ bSb ∣ ε |
| Balanced brackets | S → (S) ∣ SS ∣ ε |
| aⁿb²ⁿ | S → aSbb ∣ ε |
| Equal a's and b's | S → aSbS ∣ bSaS ∣ ε |

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q78; [December 2019](../../previous-papers/sessions/december-2019.md) Q43, Q44; [November 2021](../../previous-papers/sessions/november-2021.md) Q32; [September 2022](../../previous-papers/sessions/september-2022.md) Q13; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q73.

## Ambiguity and how to remove it

E → E + E ∣ E × E ∣ a gives two trees for a + a × a. Fix it by layers: the operator that binds tighter goes lower.

```text
E → E + T | T
T → T × F | F
F → (E) | a
```

Now × is always done before +. Left recursion makes + work from left to right.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q57; [September 2022](../../previous-papers/sessions/september-2022.md) Q69.

## Cleaning a grammar

Do it in this order:

1. **Remove ε rules:** find variables that can vanish and add versions without them.
2. **Remove unit rules** A → B: copy B's rules into A.
3. **Remove useless symbols:** those that never give a string, then those never reached from S.

**Worked example.** S → AB ∣ a, A → b, B → B. B never ends, so remove it and S → AB. Then A is not reached. What is left: S → a.

## Chomsky and Greibach forms, worked

S → aSb ∣ ab into CNF:

1. A → a, B → b.
2. S → ASB ∣ AB.
3. Cut the long rule: S → AX ∣ AB, X → SB.

In **CNF** a parse tree for length n has 2n − 1 steps and height at least log₂ n + 1. In **GNF** S → aSB ∣ aB, B → b: each step gives one letter.

## Pushdown automaton, worked

For aⁿbⁿ (n ≥ 1), stack starts with Z.

| State | Read | Top | Do | Next |
|---|---|---|---|---|
| q0 | a | Z or a | Push a | q0 |
| q0 | b | a | Pop | q1 |
| q1 | b | a | Pop | q1 |
| q1 | ε | Z | Accept | q2 |

A PDA accepts by **final state** or by **empty stack**; for non-deterministic ones both are equally powerful.

**CFG to PDA:** push S; replace a variable on top by its rule; match letters on top with the input. So CFGs and PDAs describe the same languages.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q37; [September 2022](../../previous-papers/sessions/september-2022.md) Q16.

## Properties and the pumping lemma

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

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q27; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q29.

## Linear and deterministic context-free languages

**Linear grammar:** at most one variable on the right side. S → aSb ∣ ab is linear.

Regular ⊂ linear ⊂ context-free.

**Deterministic CFLs** can be read by a DPDA, with no guessing. aⁿbⁿ is one. {aⁿbⁿ} ∪ {aⁿb²ⁿ} is **not**: the machine must guess whether to pop once or twice. "Equal numbers of a and b" is deterministic but **not linear**.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q23, Q61; [July 2018](../../previous-papers/july-2018-paper-2.md) Q34, Q38; [December 2019](../../previous-papers/sessions/december-2019.md) Q47; [November 2020](../../previous-papers/sessions/november-2020.md) Q29; [November 2021](../../previous-papers/sessions/november-2021.md) Q34; [September 2022](../../previous-papers/sessions/september-2022.md) Q92; [June 2023](../../previous-papers/sessions/june-2023.md) Q40; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q49; [June 2026](../../previous-papers/sessions/june-2026.md) Q117.

## Height and steps of a derivation

If each rule puts at most K symbols on the right, a tree of height h has at most Kʰ leaves. So for a string w: h ≥ log_K |w|. If each step adds exactly K − 1 symbols, h ≤ (|w| − 1)/(K − 1).

**Worked example.** K = 2, |w| = 8: the height lies between 3 and 7.

**CNF:** a string of n letters needs exactly 2n − 1 steps: n − 1 to make pairs and n for letters.

**Recognising ambiguity:** find one string with two trees. S → SbS ∣ a gives two for ababa.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q22; [November 2017](../../previous-papers/november-2017-paper-2.md) Q34; [July 2018](../../previous-papers/july-2018-paper-2.md) Q35, Q36.

## Which counts can one stack check?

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q35, Q36; [December 2019](../../previous-papers/sessions/december-2019.md) Q48; [November 2021](../../previous-papers/sessions/november-2021.md) Q33; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q58; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q90; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q106, Q121; [June 2026](../../previous-papers/sessions/june-2026.md) Q121.

## Cleaning a grammar in the safe order

**Order:** remove ε-rules → remove unit rules (A → B) → remove useless symbols.

**Useless symbols:** first drop those that never end in a word, then those that cannot be reached from S.

**Worked example.** S → AB ∣ a, A → a, B → bB. B never ends, so drop B and S → AB. Then A cannot be reached. Left: S → a.

**In Chomsky normal form,** a word of length n needs exactly 2n − 1 steps. A tree of height h has at most 2^(h − 1) leaves. Example: Height 4: 8 leaves.

**CNF** rules: A → BC or A → a. **GNF** rules: A → a followed by variables.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q49; [November 2021](../../previous-papers/sessions/november-2021.md) Q38; [September 2022](../../previous-papers/sessions/september-2022.md) Q12; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q81; [December 2024](../../previous-papers/sessions/december-2024.md) Q66.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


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

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/08-context-free-languages.md), in the style of the exam.

---

[Previous: Regular languages](../unit-08/02-regular-languages.md) · [Next: Turing machines](../unit-08/04-turing-machines.md)
