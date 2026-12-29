# Regular languages

[Back to Unit 8 lessons](../unit-08.md) · [Detailed notes for this unit](../../paper-2/08-theory-of-computation-compilers.md)

*Patterns a simple machine can check: DFA, NFA, regular expressions, pumping lemma, minimisation*

**In this lesson:** the basics; DFA, formally and by example; NFA to DFA, worked; Minimising a DFA, worked; Regular expressions; Regular grammars; Pumping lemma, worked; Lexical analysis as an application.

## The basics

A **regular language** is one that a machine with no extra memory can check.

**DFA:** has states, one start, some accepting states, and exactly one move for each symbol. **NFA:** may have several moves or none, and may move on ε. Both are equally powerful. An NFA with n states can become a DFA with at most 2ⁿ states (**subset construction**).

**Worked example.** DFA for strings with an even number of 1s: two states, Even (start, accepting) and Odd. On 1, switch. On 0, stay. For 1010: Even → Odd → Odd → Even → Even. Accepted.

**Regular expressions** describe patterns: + means or, joining means "then", \* means zero or more. (0+1)\*01 is "all strings ending in 01".

**Fewest states, common results:**

- "n-th symbol from the end is 1": DFA 2ⁿ states, NFA n + 1.
- "Number divisible by n" in binary, n odd: n states.
- "Ends with a given word of length m": m + 1 states.

**Minimisation** joins states that no string can tell apart.

**Pumping lemma** proves that a language is **not** regular. A long enough string must have a middle part that can be repeated.

**Worked example.** aⁿbⁿ is not regular. The machine would have to remember how many a's it saw, without limit, but it has a fixed number of states.

**Closed under:** union, intersection, complement, concatenation, star and reversal.

**Moore machine:** output depends on the state. **Mealy machine:** output depends on the state and the input.

**Exam tip.** The pumping lemma can only show that a language is not regular, never that it is.

**Quick check.** How many states does the smallest DFA for "ends in 01" have?

<details>
<summary>Show the answer</summary>

3.

</details>

## DFA, formally and by example

A DFA has five parts (Q, Σ, δ, q₀, F): states, alphabet, moves, start, accepting states.

**Strings ending in 01:**

```mermaid
stateDiagram-v2
  direction LR
  [*] --> q0
  q0 --> q1: 0
  q0 --> q0: 1
  q1 --> q1: 0
  q1 --> q2: 1
  q2 --> q1: 0
  q2 --> q0: 1
  q2 --> [*]
```

q0 = nothing useful yet, q1 = just saw 0, q2 = just saw 01 (accept). For 1001: q0, q0, q1, q1, q2: accepted.

## NFA to DFA, worked

NFA for "ends in 01": p goes to p on 0 and 1, and also to q on 0; q goes to r on 1; r accepts.

| Set | on 0 | on 1 |
|---|---|---|
| {p} | {p, q} | {p} |
| {p, q} | {p, q} | {p, r} |
| {p, r} (accept) | {p, q} | {p} |

Three states: the same DFA as above. With ε moves, first add every state reachable by ε (**ε-closure**).

## Minimising a DFA, worked

1. Split the states into accepting and not accepting.
2. If two states in a group go to different groups on some symbol, split them.
3. Repeat until nothing splits. Each group is one state.

**Myhill-Nerode:** the fewest states equals the number of classes of strings that behave differently later. If there are endlessly many classes, the language is not regular.

## Regular expressions

| Expression | Means |
|---|---|
| (a+b)\* | All strings of a and b |
| (a+b)\*abb | Ends in abb |
| a(a+b)\*b | Starts with a, ends with b |
| b\*(ab\*ab\*)\* | An even number of a's |
| (0+1)(0+1) | Length exactly 2 |

**Laws:** r + r = r. (r\*)\* = r\*. ∅r = ∅. εr = r. (a + b)\* = (a\*b\*)\*.

**Arden's rule:** if R = Q + RP and P does not contain ε, then R = QP\*. It finds the expression of a DFA.

## Regular grammars

Rules have at most one variable, at one end. **Right linear:** S → aS ∣ b. **Left linear:** S → Sa ∣ b. Both give regular languages, but do not mix the two kinds in one grammar.

**Worked example.** S → aS ∣ b gives a\*b.

## Pumping lemma, worked

**Claim:** L = {aⁿbⁿ} is not regular.

1. Suppose it is, with pumping length p.
2. Take w = aᵖbᵖ.
3. Split w = xyz with |xy| ≤ p and y not empty. So y holds only a's.
4. Repeat y: xy²z has more a's than b's, so it is not in L. A contradiction.

**Not regular:** aⁿbⁿ, equal numbers of a and b, palindromes, ww, aⁿ with n prime or n a square. **Regular:** aⁿbᵐ, any finite language, "length divisible by 3".

## Lexical analysis as an application

The scanner is a DFA. Identifier: letter(letter + digit)\*. It takes the **longest match**: >= is one token, not two. If two rules match the same length, the first rule wins, so keywords are listed before identifiers.

---

[Previous: Theory of computation basics](../unit-08/01-theory-of-computation-basics.md) · [Next: Context-free languages](../unit-08/03-context-free-languages.md)
