# Practice: Mathematical logic

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-01/01-mathematical-logic.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Contrapositive.* What is the contrapositive of "If it rains, the match stops"?

- (A) If the match stops, it rains
- (B) If the match does not stop, it does not rain
- (C) If it does not rain, the match does not stop
- (D) It rains and the match does not stop

<details><summary>Show answer</summary>

**(B)** If the match does not stop, it does not rain

Turn p → q round and put "not" on both sides: ¬q → ¬p. It always has the same truth value as the sentence itself.

</details>

**Q2.** *Models.* How many of the 16 rows make (p ∨ q) ∧ (r ∨ s) true?

- (A) 9
- (B) 12
- (C) 7
- (D) 8

<details><summary>Show answer</summary>

**(A)** 9

Each bracket is true in 3 of 4 cases: 3 × 3 = 9.

</details>

**Q3.** *Simplify.* ¬(p → q) ∨ (p ∧ q) is equivalent to

- (A) p ∨ q
- (B) q
- (C) p
- (D) p → q

<details><summary>Show answer</summary>

**(C)** p

¬(p → q) is p ∧ ¬q. Together with p ∧ q this gives p ∧ (¬q ∨ q) = p.

</details>

**Q4.** *Quantifiers.* The letters stand for whole numbers (positive, negative or zero). Which are true?

- **A.** ∀x ∃y (y = x + 3)
- **B.** ∃y ∀x (y > x)
- **C.** ∃x ∀y (xy = x)
- **D.** ∀x (x² > x)

Options:

- (A) C only
- (B) A and B only
- (C) All of them
- (D) A and C only

<details><summary>Show answer</summary>

**(D)** A and C only

No number is larger than all others, so the second is false. In the third, x = 0 works. In the fourth, x = 0 and x = 1 fail.

</details>

**Q5.** *Everyday sentences.* B(x) means "x is a bird" and F(x) means "x can fly". Match.

| | List I | | List II |
|---|---|---|---|
| **A** | All birds can fly | **I** | ∃x (B(x) ∧ F(x)) |
| **B** | Some birds can fly | **II** | ∃x (B(x) ∧ ¬F(x)) |
| **C** | No bird can fly | **III** | ∀x (B(x) → ¬F(x)) |
| **D** | Some birds cannot fly | **IV** | ∀x (B(x) → F(x)) |

Options:

- (A) A-IV, B-III, C-I, D-II
- (B) A-IV, B-I, C-III, D-II
- (C) A-IV, B-II, C-III, D-I
- (D) A-I, B-II, C-III, D-IV

<details><summary>Show answer</summary>

**(B)** A-IV, B-I, C-III, D-II

"All" goes with →. "Some" goes with ∧.

</details>

**Q6.** *Rules of inference.* Match each name with its pattern.

| | List I | | List II |
|---|---|---|---|
| **A** | Modus ponens | **I** | ¬q, p → q, so ¬p |
| **B** | Modus tollens | **II** | p ∨ q, ¬p, so q |
| **C** | Disjunctive syllogism | **III** | p, p → q, so q |
| **D** | Hypothetical syllogism | **IV** | p → q, q → r, so p → r |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-I, B-II, C-III, D-IV
- (C) A-III, B-I, C-II, D-IV
- (D) A-IV, B-I, C-II, D-III

<details><summary>Show answer</summary>

**(C)** A-III, B-I, C-II, D-IV

Modus ponens goes forward through the arrow. Modus tollens goes backwards with "not".

</details>

**Q7.** *Tautologies.* Which formulas are always true?

- **A.** p → (p ∨ q)
- **B.** (p ∨ q) → p
- **C.** (p ∧ q) → p
- **D.** p ∨ ¬p

Options:

- (A) A, B and D only
- (B) A, C and D only
- (C) A and C only
- (D) D only

<details><summary>Show answer</summary>

**(B)** A, C and D only

The second fails when p is false and q is true.

</details>

**Q8.** *Wrong converse.* Read the assertion and the reason, then choose.

- **Assertion A:** From "p → q" and "q" we can conclude p.
- **Reason R:** p → q is true whenever p is false.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

With p false and q true, both given statements hold, but p does not. This wrong step is called affirming the conclusion.

</details>

---

[Next set: Functions of the layers](09-functions-of-the-layers.md)
