# Lexical and syntax analysis

[Back to Unit 8 lessons](../unit-08.md) · [Detailed notes for this unit](../../paper-2/08-theory-of-computation-compilers.md)

*A compiler reads words, then grammar: tokens, top-down LL, bottom-up LR parsing*

**In this lesson:** the basics; Associativity and precedence; Grammar transformations, worked; FIRST and FOLLOW, worked; Building and using an LL(1) table; Bottom-up: shift and reduce, worked; LR items and conflicts; Operator precedence and error recovery; What each compiler part produces; FIRST, FOLLOW and table counting, worked; Finding handles; Start and end of LL and LR parsing.

**Exam weight:** 28 questions in 15 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

A **compiler** works in stages, like reading a sentence: letters into words, words into grammar, grammar into meaning.

**Stages:** lexical → syntax → semantic → intermediate code → optimization → code generation. The **symbol table** and **error handler** help all of them.

**Lexical analysis (scanner)** groups letters into **tokens** and removes spaces and comments. It uses regular expressions and DFAs. The tool is **Lex**.

**Worked example.** count = a + 5; has 6 tokens: count, =, a, +, 5 and ;

**Syntax analysis (parser)** checks the grammar and builds a parse tree. It uses context-free grammars. The tool is **YACC**.

**Top-down** starts from S and goes down. **LL(1)** reads left to right with one symbol of look-ahead.

- Remove **left recursion:** A → Aα | β becomes A → βA′, A′ → αA′ | ε.
- Do **left factoring** when two rules begin alike.
- **FIRST(A):** symbols that can begin A. **FOLLOW(A):** symbols that can come right after A.

**Worked example.** S → aB, B → b | ε. FIRST(B) = {b, ε}. FOLLOW(B) = FOLLOW(S) = {$}. The table has no clash, so it is LL(1).

**Bottom-up** starts from the string and goes up, by **shift** (read on) and **reduce** (replace by the left side).

**Power:** LR(0) &lt; SLR(1) &lt; LALR(1) &lt; CLR(1). YACC uses **LALR**. LALR and SLR have the same number of states; CLR can have many more.

**Exam tip.** Every LL(1) grammar is LR(1). No ambiguous grammar is LL or LR.

**Quick check.** Which stage reports a missing semicolon?

<details>
<summary>Show the answer</summary>

Syntax analysis.

</details>

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q39; [November 2021](../../previous-papers/sessions/november-2021.md) Q40; [December 2023](../../previous-papers/sessions/december-2023.md) Q81.

## Associativity and precedence

**Precedence:** × before +. **Associativity:** the order for equal operators. 9 − 5 − 2 = 2 from left to right, but 6 if done from the right. Most are **left** associative; power and = are **right** associative: 2^3^2 = 2^9 = 512.

In a grammar, **left recursion gives left associativity** and right recursion gives right.

## Grammar transformations, worked

**Left recursion:** E → E + T ∣ T becomes

```text
E  → T E'
E' → + T E' | ε
```

**Left factoring:** S → if C then S else S ∣ if C then S becomes

```text
S  → if C then S X
X  → else S | ε
```

A top-down parser would loop for ever on left recursion, and could not choose between two rules that begin alike.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q40; [June 2026](../../previous-papers/sessions/june-2026.md) Q149.

## FIRST and FOLLOW, worked

```text
E → T E'    E' → + T E' | ε
T → F T'    T' → * F T' | ε
F → ( E ) | id
```

| | FIRST | FOLLOW |
|---|---|---|
| E | ( id | $ ) |
| E′ | + ε | $ ) |
| T | ( id | + $ ) |
| T′ | \* ε | + $ ) |
| F | ( id | \* + $ ) |

**FOLLOW rules:** put $ after the start symbol. In A → αBβ, FOLLOW(B) gets FIRST(β) without ε. If β can vanish, it also gets FOLLOW(A).

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q18; [June 2026](../../previous-papers/sessions/june-2026.md) Q146, Q147.

## Building and using an LL(1) table

For A → α: put it under every symbol in FIRST(α). If α can vanish, put it under every symbol in FOLLOW(A). Two rules in one box means the grammar is not LL(1).

**Recursive descent:** write one function for each variable. **Predictive** means it never has to go back.

```text
function F: if next is '(' : match '('; E(); match ')'
            else match id
```

## Bottom-up: shift and reduce, worked

Grammar: E → E + T ∣ T, T → id. Input id + id.

| Stack | Input | Action |
|---|---|---|
| | id + id $ | Shift |
| id | + id $ | Reduce T → id |
| T | + id $ | Reduce E → T |
| E | + id $ | Shift |
| E + | id $ | Shift |
| E + id | $ | Reduce T → id |
| E + T | $ | Reduce E → E + T |
| E | $ | Accept |

A **handle** is the part ready to be reduced. This is a rightmost derivation in reverse.

## LR items and conflicts

An **item** has a dot that shows how far we have read: E → E · + T. A set of items is one parser state.

- **Shift-reduce conflict:** both seem possible. The "dangling else" is one; tools choose shift.
- **Reduce-reduce conflict:** two rules fit.

| Parser | Reduces when | States |
|---|---|---|
| LR(0) | Always, in that state | Few |
| SLR(1) | Next symbol is in FOLLOW | Same as LR(0) |
| LALR(1) | Next symbol is in the merged look-ahead | Same as LR(0) |
| CLR(1) | Next symbol is in the exact look-ahead | Many |

Joining CLR states into LALR can create a new **reduce-reduce** conflict but never a new shift-reduce one.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q48; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q1; [June 2026](../../previous-papers/sessions/june-2026.md) Q150.

## Operator precedence and error recovery

**Operator precedence parsing** compares neighbouring operators with &lt;·, ≐ and ·>. It suits expressions and needs a grammar with no ε rules and no two variables side by side.

**After an error:** **panic mode** (skip to a safe symbol such as ;), **phrase level** (small repair), **error productions** (rules for common mistakes), **global correction** (fewest changes; mostly theory).

## What each compiler part produces

| Part | Takes | Gives |
|---|---|---|
| Scanner | Characters | Tokens |
| Parser | Tokens | Parse tree |
| Semantic analysis | Parse tree | Checked, annotated tree |
| Intermediate code | Annotated tree | Three-address code |
| Optimiser | Intermediate code | Better intermediate code |
| Code generator | Intermediate code | Machine code |

A **top-down** parser gives a **leftmost** derivation. A **bottom-up** parser gives a **rightmost** derivation in reverse.

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q35; [July 2018](../../previous-papers/july-2018-paper-2.md) Q39; [June 2023](../../previous-papers/sessions/june-2023.md) Q60; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q71; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q100.

## FIRST, FOLLOW and table counting, worked

S → a B D, B → b B ∣ ε, D → d ∣ ε.

- FIRST(B) = {b, ε}, FIRST(D) = {d, ε}
- FOLLOW(B) = FIRST(D) without ε, and FOLLOW(S) because D can vanish = {d, $}
- FOLLOW(D) = {$}

| | a | b | d | $ |
|---|---|---|---|---|
| **S** | aBD | | | |
| **B** | | bB | ε | ε |
| **D** | | | d | ε |

Row B has 3 filled boxes and D has 2. No box has two rules, so it is **LL(1)**.

**What goes into each phase?** Characters → lexical; tokens → syntax; syntax tree → semantic; intermediate code → code generator. **Shift-reduce parser parts:** stack, input buffer, parsing table.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q74; [December 2023](../../previous-papers/sessions/december-2023.md) Q71; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q107; [June 2026](../../previous-papers/sessions/june-2026.md) Q147, Q148.

## Finding handles

A **handle** is the piece to be reduced next in bottom-up parsing.

**Worked example.** E → E + n ∣ n, word n + n: reduce **n** to E; then E + n is the handle; reduce it to E. The handles are n, then E + n.

**An LR parser** reads from left to right and builds a rightmost derivation backwards. The item for an ε-rule A → ε is A → • : only one.

**yacc** makes **LALR(1)** parsers. **Weak to strong:** LR(0), SLR(1), LALR(1), LR(1).

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q91; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q31; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q31; [June 2023](../../previous-papers/sessions/june-2023.md) Q68; [December 2023](../../previous-papers/sessions/december-2023.md) Q24; [December 2024](../../previous-papers/sessions/december-2024.md) Q74; [June 2025](../../previous-papers/sessions/june-2025.md) Q88.

## Start and end of LL and LR parsing

w is the input and $ marks the end. The top of the stack is written on the right for LR and on the left for LL.

| | Stack | Input |
|---|---|---|
| LL starts | S $ | w $ |
| LL ends | $ | $ |
| LR starts | $ | w $ |
| LR ends | $ S | $ |

**Why so different?** LL begins with the start symbol and breaks it down. LR begins with an empty stack and builds up to the start symbol.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q73.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q35: Match parts of a compiler.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q39: What does a bottom-up parser produce?

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/08-lexical-and-syntax-analysis.md), in the style of the exam.

---

[Previous: Unsolvable problems](../unit-08/05-unsolvable-problems.md) · [Next: Semantic analysis](../unit-08/07-semantic-analysis.md)
