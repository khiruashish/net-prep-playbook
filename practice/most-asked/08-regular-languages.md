# Practice: Regular languages

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-08/02-regular-languages.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Counting states.* What is the smallest number of states of a complete DFA over {0, 1} for binary words whose number of 1s divides by 5?

- (A) 6
- (B) 4
- (C) 5
- (D) 32

<details><summary>Show answer</summary>

**(C)** 5

Only the remainder of the count of 1s matters: 0, 1, 2, 3 or 4. That is five states.

</details>

**Q2.** *Third from the end.* The smallest DFA for words over {a, b} whose third letter from the end is a has how many states?

- (A) 3
- (B) 6
- (C) 4
- (D) 8

<details><summary>Show answer</summary>

**(D)** 8

The DFA must remember the last 3 letters: 2³ = 8 cases. An NFA needs only 4 states.

</details>

**Q3.** *Regular expression.* Which expression describes all words over {a, b} that contain **no** two a's side by side?

- (A) (ab + ba)\*
- (B) (a + b)\*bb(a + b)\*
- (C) (b + ab)\*
- (D) (b + ab)\*(a + ε)

<details><summary>Show answer</summary>

**(D)** (b + ab)\*(a + ε)

Every a must be followed by b, except perhaps the last one. (b + ab)\* alone misses words that end in a, such as "a".

</details>

**Q4.** *Not regular.* Which language is **not** regular?

- (A) {aⁿbᵐ ∣ n, m ≥ 0}
- (B) Words with equal numbers of a's and b's
- (C) Words whose length divides by 7
- (D) Words that begin and end with the same letter

<details><summary>Show answer</summary>

**(B)** Words with equal numbers of a's and b's

Comparing two counts without a limit needs unlimited memory. The other three need only a fixed number of states.

</details>

**Q5.** *Closure.* L and M are regular. Which languages must be regular too?

- **A.** L ∩ M
- **B.** The complement of L
- **C.** The reverse of L
- **D.** Every subset of L

Options:

- (A) A, B and C only
- (B) A, B and D only
- (C) All of them
- (D) B only

<details><summary>Show answer</summary>

**(A)** A, B and C only

Subsets can be anything. For example, {aⁿbⁿ} is a subset of the regular language a\*b\*.

</details>

**Q6.** *Machines.* Match each idea with its fact.

| | List I | | List II |
|---|---|---|---|
| **A** | Moore machine | **I** | Output belongs to the state |
| **B** | Mealy machine | **II** | Can move without reading a letter |
| **C** | NFA | **III** | Output belongs to the arrow |
| **D** | ε-NFA | **IV** | May have several arrows for one letter |

Options:

- (A) A-I, B-IV, C-III, D-II
- (B) A-IV, B-III, C-I, D-II
- (C) A-I, B-III, C-IV, D-II
- (D) A-IV, B-III, C-II, D-I

<details><summary>Show answer</summary>

**(C)** A-I, B-III, C-IV, D-II

All of these can be turned into an ordinary DFA or into each other, as far as accepted words or outputs go.

</details>

**Q7.** *Expression to small DFA.* Put the usual steps from a regular expression to a smallest DFA in order.

- **A.** Join states that behave the same
- **B.** Write the regular expression
- **C.** Use the subset construction
- **D.** Build an NFA with ε-moves

Options:

- (A) C, D, A, B
- (B) B, D, C, A
- (C) B, C, D, A
- (D) B, A, C, D

<details><summary>Show answer</summary>

**(B)** B, D, C, A

The subset construction makes the DFA. Joining equal states comes last.

</details>

**Q8.** *Finite languages.* Read the assertion and the reason, then choose.

- **Assertion A:** Every finite language is regular.
- **Reason R:** Every regular language is finite.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

A finite union of single words is a regular expression, so A is true. But a\* is regular and has endlessly many words.

</details>

---

[Next set: Data modelling](04-data-modelling.md)
