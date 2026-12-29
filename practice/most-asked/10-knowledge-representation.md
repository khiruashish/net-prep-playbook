# Practice: Knowledge representation

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-10/03-knowledge-representation.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Certainty factors.* A rule has the certainty 0.8. Its condition is known with the certainty 0.5. How certain is the conclusion?

- (A) 0.40
- (B) 0.80
- (C) 0.90
- (D) 0.50

<details><summary>Show answer</summary>

**(A)** 0.40

The factor of the condition is multiplied by the factor of the rule: 0.5 × 0.8.

</details>

**Q2.** *Two rules agree.* Two rules support the same conclusion with certainty factors 0.6 and 0.5. What is the combined factor?

- (A) 0.55
- (B) 1.10
- (C) 0.30
- (D) 0.80

<details><summary>Show answer</summary>

**(D)** 0.80

For two positive factors: a + b(1 − a) = 0.6 + 0.5 × 0.4 = 0.8. It never goes above 1.

</details>

**Q3.** *Joint table.* P(cold and cough) = 0.06, P(cold, no cough) = 0.02, P(no cold, cough) = 0.09. What is P(cold given cough)?

- (A) 0.06
- (B) 0.75
- (C) 0.15
- (D) 0.40

<details><summary>Show answer</summary>

**(D)** 0.40

P(cough) = 0.06 + 0.09 = 0.15 and 0.06/0.15 = 0.4.

</details>

**Q4.** *English to logic.* Which formula says "Every student likes some subject"?

- (A) ∃x (Student(x) → ∀y (Subject(y) ∧ Likes(x, y)))
- (B) ∃y (Subject(y) ∧ ∀x (Student(x) → Likes(x, y)))
- (C) ∀x (Student(x) → ∃y (Subject(y) ∧ Likes(x, y)))
- (D) ∀x (Student(x) ∧ ∃y (Subject(y) → Likes(x, y)))

<details><summary>Show answer</summary>

**(C)** ∀x (Student(x) → ∃y (Subject(y) ∧ Likes(x, y)))

With ∃y in front, **one** subject would have to be liked by all. With ∧ after ∀x, everything in the world would be a student.

</details>

**Q5.** *Reasoning.* Match each kind with its direction.

| | List I | | List II |
|---|---|---|---|
| **A** | Forward chaining | **I** | Add the opposite and look for a contradiction |
| **B** | Backward chaining | **II** | From known facts to new facts |
| **C** | Resolution | **III** | From the goal back to facts |
| **D** | Abduction | **IV** | From an effect to a likely cause |

Options:

- (A) A-III, B-IV, C-I, D-II
- (B) A-II, B-III, C-I, D-IV
- (C) A-II, B-I, C-III, D-IV
- (D) A-IV, B-II, C-I, D-III

<details><summary>Show answer</summary>

**(B)** A-II, B-III, C-I, D-IV

Doctors often use abduction: fever could mean an infection. It is useful but not certain.

</details>

**Q6.** *Clauses.* Which of these are Horn clauses?

- **A.** ¬A ∨ ¬B ∨ C
- **B.** A ∨ B ∨ ¬C
- **C.** ¬A ∨ ¬B
- **D.** A

Options:

- (A) A, C and D only
- (B) A, B and D only
- (C) All of them
- (D) A and C only

<details><summary>Show answer</summary>

**(A)** A, C and D only

A Horn clause has at most one positive literal. A ∨ B ∨ ¬C has two.

</details>

**Q7.** *Resolution proof.* Put the steps in order.

- **A.** Add the opposite of the goal
- **B.** Change it to clauses
- **C.** Resolve until the empty clause appears
- **D.** Write everything in logic

Options:

- (A) A, B, C, D
- (B) B, A, D, C
- (C) A, D, B, C
- (D) D, B, A, C

<details><summary>Show answer</summary>

**(D)** D, B, A, C

The empty clause is a contradiction, so the goal must be true.

</details>

**Q8.** *Semantic networks.* Read the assertion and the reason, then choose.

- **Assertion A:** In a semantic network a sparrow can inherit "has wings" from bird.
- **Reason R:** The arrow "is a" passes properties from the general thing to the special one.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

Exceptions, such as a penguin that cannot fly, are stored directly at the special thing.

</details>

---

[Next set: Lexical and syntax analysis](08-lexical-and-syntax-analysis.md)
