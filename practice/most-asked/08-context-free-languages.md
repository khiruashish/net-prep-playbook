# Practice: Context-free languages

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-08/03-context-free-languages.md)

8 original questions, about 10 minutes. They are not previous-year questions.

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

- (A) 6
- (B) 5
- (C) 11
- (D) 12

<details><summary>Show answer</summary>

**(C)** 11

n − 1 = 5 steps make the variables and n = 6 steps make the letters: 2n − 1 = 11.

</details>

**Q3.** *Language of a grammar.* S → aSbb ∣ ε generates

- (A) {a²ⁿbⁿ ∣ n ≥ 0}
- (B) {aⁿbⁿ ∣ n ≥ 0}
- (C) (abb)\*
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
- (B) A only
- (C) A and C only
- (D) A and B only

<details><summary>Show answer</summary>

**(C)** A and C only

One stack can check one pair, or nested pairs. It cannot check three equal counts or a plain copy.

</details>

**Q5.** *Closure.* The family of context-free languages is closed under

- **A.** Union
- **B.** Intersection
- **C.** Joining (concatenation)
- **D.** Complement

Options:

- (A) A and C only
- (B) All of them
- (C) A only
- (D) C only

<details><summary>Show answer</summary>

**(A)** A and C only

The intersection of two CFLs can be {aⁿbⁿcⁿ}, which is not context-free. Because union is closed, complement cannot be.

</details>

**Q6.** *Cleaning a grammar.* Put the safe order of cleaning a grammar for CNF.

- **A.** Break long right sides into pairs
- **B.** Remove unit rules
- **C.** Remove ε-rules
- **D.** Remove useless symbols

Options:

- (A) A, B, D, C
- (B) C, A, B, D
- (C) B, D, C, A
- (D) C, B, D, A

<details><summary>Show answer</summary>

**(D)** C, B, D, A

Removing ε-rules can create unit rules, so it comes first.

</details>

**Q7.** *Automata and languages.* Match each machine with its language family.

| | List I | | List II |
|---|---|---|---|
| **A** | Finite automaton | **I** | Context-free |
| **B** | Pushdown automaton | **II** | Context-sensitive |
| **C** | Linear bounded automaton | **III** | Regular |
| **D** | Turing machine | **IV** | Recursively enumerable |

Options:

- (A) A-III, B-II, C-I, D-IV
- (B) A-III, B-I, C-II, D-IV
- (C) A-I, B-IV, C-II, D-III
- (D) A-III, B-IV, C-II, D-I

<details><summary>Show answer</summary>

**(B)** A-III, B-I, C-II, D-IV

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

---

[Next set: Memory management](05-memory-management.md)
