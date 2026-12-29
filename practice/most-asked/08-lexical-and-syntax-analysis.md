# Practice: Lexical and syntax analysis

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-08/06-lexical-and-syntax-analysis.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *FIRST.* S → AB, A → a ∣ ε, B → b ∣ c. What is FIRST(S)?

- (A) {a, b, c}
- (B) {b, c}
- (C) {a, ε}
- (D) {a, b, c, ε}

<details><summary>Show answer</summary>

**(A)** {a, b, c}

A can vanish, so B's first letters count too. B cannot vanish, so ε is not in FIRST(S).

</details>

**Q2.** *FOLLOW.* S → AB, A → a ∣ ε, B → b ∣ c. What is FOLLOW(A)?

- (A) {a, b}
- (B) {$}
- (C) {b, c, $}
- (D) {b, c}

<details><summary>Show answer</summary>

**(D)** {b, c}

B comes right after A and never vanishes, so FOLLOW(A) = FIRST(B).

</details>

**Q3.** *Left recursion.* Which grammar replaces E → E + T ∣ T without left recursion?

- (A) E → X T, X → T + ∣ ε
- (B) E → T X, X → + T X ∣ ε
- (C) E → T + E ∣ E
- (D) E → E T X, X → + ∣ ε

<details><summary>Show answer</summary>

**(B)** E → T X, X → + T X ∣ ε

A → Aα ∣ β becomes A → βX, X → αX ∣ ε. Here α is "+ T" and β is "T".

</details>

**Q4.** *Tokens.* How many tokens has the C line: total = total + 25 ; ?

- (A) 7
- (B) 4
- (C) 5
- (D) 6

<details><summary>Show answer</summary>

**(D)** 6

total, =, total, +, 25, ; are six tokens. Spaces are not tokens.

</details>

**Q5.** *Parser power.* Order these parsers from weakest to strongest.

- **A.** SLR(1)
- **B.** LALR(1)
- **C.** LR(1)
- **D.** LR(0)

Options:

- (A) D, A, B, C
- (B) A, B, D, C
- (C) C, A, B, D
- (D) D, A, C, B

<details><summary>Show answer</summary>

**(A)** D, A, B, C

SLR and LALR have equally many states. LR(1) can have many more.

</details>

**Q6.** *Parser ideas.* Match.

| | List I | | List II |
|---|---|---|---|
| **A** | LL(1) | **I** | One function for each variable |
| **B** | Shift-reduce | **II** | Bottom-up with a stack |
| **C** | Recursive descent | **III** | Top-down, one symbol of look-ahead |
| **D** | Operator precedence | **IV** | Compares the strength of signs |

Options:

- (A) A-I, B-III, C-II, D-IV
- (B) A-III, B-IV, C-II, D-I
- (C) A-III, B-II, C-I, D-IV
- (D) A-I, B-II, C-III, D-IV

<details><summary>Show answer</summary>

**(C)** A-III, B-II, C-I, D-IV

LL reads left to right and makes a **leftmost** derivation; LR makes a rightmost one backwards.

</details>

**Q7.** *Conflicts.* Which statements are true?

- **A.** An ambiguous grammar is never LL(1)
- **B.** Every LR(1) grammar is also LL(1)
- **C.** A reduce-reduce conflict means that two rules fit
- **D.** Joining LR(1) states for LALR can make a new shift-reduce conflict

Options:

- (A) B and C only
- (B) A and C only
- (C) A, B and C only
- (D) A and B only

<details><summary>Show answer</summary>

**(B)** A and C only

Joining states with the same core can create only new reduce-reduce conflicts.

</details>

**Q8.** *Lexer.* Read the assertion and the reason, then choose.

- **Assertion A:** A finite automaton is enough to find names and numbers.
- **Reason R:** The patterns of names and numbers are regular.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

Nested brackets are not regular, so they are left to the parser.

</details>

---

[Next set: Data representation](02-data-representation.md)
