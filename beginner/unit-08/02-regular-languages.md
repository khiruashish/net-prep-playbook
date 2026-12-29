# Regular languages

[Back to Unit 8 lessons](../unit-08.md) · [Detailed notes for this unit](../../paper-2/08-theory-of-computation-compilers.md)

*Patterns a simple machine can check: DFA, NFA, regular expressions, pumping lemma, minimisation*

**In this lesson:** the basics; DFA, formally and by example; NFA to DFA, worked; Minimising a DFA, worked; Regular expressions; Regular grammars; Pumping lemma, worked; Lexical analysis as an application; Reading regular expressions from UNIX tools; When are two machines equivalent?; More rules for regular languages; Homomorphisms, substrings and final states.

**Exam weight:** 49 questions in 19 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q32; [September 2022](../../previous-papers/sessions/september-2022.md) Q15; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q59; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q32; [December 2024](../../previous-papers/sessions/december-2024.md) Q91, Q94; [June 2025](../../previous-papers/sessions/june-2025.md) Q50, Q75.

## NFA to DFA, worked

NFA for "ends in 01": p goes to p on 0 and 1, and also to q on 0; q goes to r on 1; r accepts.

| Set | on 0 | on 1 |
|---|---|---|
| {p} | {p, q} | {p} |
| {p, q} | {p, q} | {p, r} |
| {p, r} (accept) | {p, q} | {p} |

Three states: the same DFA as above. With ε moves, first add every state reachable by ε (**ε-closure**).

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q93.

## Minimising a DFA, worked

1. Split the states into accepting and not accepting.
2. If two states in a group go to different groups on some symbol, split them.
3. Repeat until nothing splits. Each group is one state.

**Myhill-Nerode:** the fewest states equals the number of classes of strings that behave differently later. If there are endlessly many classes, the language is not regular.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q75; [November 2021](../../previous-papers/sessions/november-2021.md) Q35; [June 2026](../../previous-papers/sessions/june-2026.md) Q119.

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q31; [November 2020](../../previous-papers/sessions/november-2020.md) Q28, Q79; [November 2021](../../previous-papers/sessions/november-2021.md) Q36; [September 2022](../../previous-papers/sessions/september-2022.md) Q14; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q60; [December 2023](../../previous-papers/sessions/december-2023.md) Q21; [December 2024](../../previous-papers/sessions/december-2024.md) Q95; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q99, Q105.

## Regular grammars

Rules have at most one variable, at one end. **Right linear:** S → aS ∣ b. **Left linear:** S → Sa ∣ b. Both give regular languages, but do not mix the two kinds in one grammar.

**Worked example.** S → aS ∣ b gives a\*b.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q45; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q20; [December 2024](../../previous-papers/sessions/december-2024.md) Q92.

## Pumping lemma, worked

**Claim:** L = {aⁿbⁿ} is not regular.

1. Suppose it is, with pumping length p.
2. Take w = aᵖbᵖ.
3. Split w = xyz with |xy| ≤ p and y not empty. So y holds only a's.
4. Repeat y: xy²z has more a's than b's, so it is not in L. A contradiction.

**Not regular:** aⁿbⁿ, equal numbers of a and b, palindromes, ww, aⁿ with n prime or n a square. **Regular:** aⁿbᵐ, any finite language, "length divisible by 3".

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q31; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q30; [December 2024](../../previous-papers/sessions/december-2024.md) Q19; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q103.

## Lexical analysis as an application

The scanner is a DFA. Identifier: letter(letter + digit)\*. It takes the **longest match**: >= is one token, not two. If two rules match the same length, the first rule wins, so keywords are listed before identifiers.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q104.

## Reading regular expressions from UNIX tools

| Sign | Means | Example |
|---|---|---|
| \* | Zero or more | ab\* : a, ab, abb |
| + | One or more | ab+ : ab, abb |
| ? | Zero or one | ab? : a, ab |
| [3-5] | One of 3, 4, 5 | |
| [^a] | Anything but a | |
| . | Any one character | |

**Worked example.** p+[3-5]\*[xyz] matches px, pp34y, p5z; not 34x (no p) and not p3 (no x, y or z).

**Careful:** in theory books, + between items means **or**.

**With ∅ and ε:** ∅\* = {ε}. ε\* = {ε}. L∅ = ∅. So ∅\* ∪ 1\* = **1\***, because 1\* already contains ε.

**Odd binary numbers** end in 1: (0+1)\*1.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q20; [December 2016](../../previous-papers/december-2016-paper-2.md) Q31; [November 2017](../../previous-papers/november-2017-paper-2.md) Q33.

## When are two machines equivalent?

Two finite machines are **equivalent** if they accept exactly the same strings (for machines with output: the same output for every input). The number of states need not match. **Test:** minimise both; they must be equal except for names.

**Regular languages** are closed under union, intersection, complement and difference. **They need not be closed under infinite union:** {ab} ∪ {aabb} ∪ {aaabbb} ∪ … is not regular.

**Worked example.** aⁿbⁿ with n ≤ 100 is finite, so it is regular.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q19, Q21; [July 2018](../../previous-papers/july-2018-paper-2.md) Q31, Q32.

## More rules for regular languages

| Rule | |
|---|---|
| L(r₁ + r₂) | L(r₁) ∪ L(r₂) |
| L(r₁ r₂) | L(r₁) L(r₂) |
| L(r\*) | (L(r))\* |

**Complement:** swap accepting and other states. This works for a complete **DFA**, not for an NFA.

**Reversal:** turn all arrows round, swap start and accepting states (gives an NFA). The reverse of a regular language is regular.

**NFA and DFA accept the same languages,** so nothing is accepted by an NFA only.

**Order of a pumping proof:** assume regular → choose a long string → consider every split xyz → pump and find a contradiction.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q34; [November 2020](../../previous-papers/sessions/november-2020.md) Q56; [June 2023](../../previous-papers/sessions/june-2023.md) Q25; [December 2023](../../previous-papers/sessions/december-2023.md) Q22; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q65; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q99, Q101, Q103, Q105.

## Homomorphisms, substrings and final states

**Homomorphism:** replace each letter by a fixed word. Example: h(a) = 01, h(b) = 2: h(aba) = 01201, and h of (a + b)\*a is (01 + 2)\*01. Regular and context-free languages stay in their family.

**Substrings** of a word with n different letters: n(n + 1)/2 non-empty ones. Example: n = 4: 10; with ε: 11.

**A DFA with n states** can have from 0 to n accepting states. It has exactly **one** start state.

**"The first half of the words of a regular language"** is again regular. So is "the first third".

**Moore and Mealy** machines can do the same work. Mealy needs n outputs for n letters, Moore n + 1.

**Order in regular expressions, low to high:** union, joining, star.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q33, Q34; [December 2019](../../previous-papers/sessions/december-2019.md) Q46; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q32, Q83; [December 2023](../../previous-papers/sessions/december-2023.md) Q31, Q55.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q31: Strings matching `p+[3-5]*[xyz]`.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q19: Which are not regular?
- Q20: `φ* ∪ {1}*φ*`
- Q21: Closure under union, complement and intersection.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q33: Which expression gives only odd binary numbers?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q31: When are two finite state machines equivalent?
- Q32: Four-state machine; what does it accept?

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/08-regular-languages.md), in the style of the exam.

---

[Previous: Theory of computation basics](../unit-08/01-theory-of-computation-basics.md) · [Next: Context-free languages](../unit-08/03-context-free-languages.md)
