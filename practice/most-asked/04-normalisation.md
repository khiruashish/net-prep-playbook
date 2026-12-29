# Practice: Normalisation

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-04/04-normalisation.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Closure.* R(A, B, C, D, E) with A → B, B → C, CD → E. What is {A, D}⁺?

- (A) {A, B, C, D, E}
- (B) {A, B, D, E}
- (C) {A, D}
- (D) {A, B, C, D}

<details><summary>Show answer</summary>

**(A)** {A, B, C, D, E}

A gives B, B gives C, and C with D gives E. So AD is a key.

</details>

**Q2.** *Candidate keys.* R(P, Q, R, S) with P → Q, Q → P, P → R, R → S. How many candidate keys are there?

- (A) 4
- (B) 1
- (C) 2
- (D) 3

<details><summary>Show answer</summary>

**(C)** 2

P gives Q, R, S. Q gives P and then everything. R and S cannot give P, so the keys are P and Q.

</details>

**Q3.** *Highest normal form.* R(A, B, C) with key AB and also C → B. In which normal form is R at most?

- (A) 1NF
- (B) 3NF
- (C) BCNF
- (D) 2NF

<details><summary>Show answer</summary>

**(B)** 3NF

C is not a superkey, so BCNF fails. But B is part of a key (prime), so 3NF holds.

</details>

**Q4.** *Second normal form.* Marks(roll, subject, teacher, marks) has key (roll, subject), and subject → teacher. What is the problem?

- (A) A transitive dependency, so it is not in 3NF only
- (B) A multivalued dependency
- (C) There is no problem
- (D) A partial dependency, so it is not in 2NF

<details><summary>Show answer</summary>

**(D)** A partial dependency, so it is not in 2NF

teacher depends on only a part of the key.

</details>

**Q5.** *Lossless join.* R(A, B, C) has only A → B. Which splits are lossless?

- **A.** (A, B) and (A, C)
- **B.** (A, B) and (B, C)
- **C.** (A, C) and (B, C)

Options:

- (A) A only
- (B) C only
- (C) All of them
- (D) B only

<details><summary>Show answer</summary>

**(A)** A only

The common column must be a key of one part. A is a key of (A, B). B and C are not keys of anything here.

</details>

**Q6.** *Normal forms.* Match each normal form with what it removes.

| | List I | | List II |
|---|---|---|---|
| **A** | 2NF | **I** | Transitive dependencies of non-key columns |
| **B** | 3NF | **II** | Partial dependencies on a key |
| **C** | 4NF | **III** | Join dependencies that do not come from keys |
| **D** | 5NF | **IV** | Non-trivial multivalued dependencies |

Options:

- (A) A-III, B-II, C-IV, D-I
- (B) A-II, B-I, C-III, D-IV
- (C) A-II, B-I, C-IV, D-III
- (D) A-IV, B-II, C-I, D-III

<details><summary>Show answer</summary>

**(C)** A-II, B-I, C-IV, D-III

Each step assumes that the earlier forms already hold.

</details>

**Q7.** *Steps of normalising.* Put the normal forms in order, from weakest to strongest.

- **A.** BCNF
- **B.** 3NF
- **C.** 2NF
- **D.** 1NF

Options:

- (A) A, C, B, D
- (B) D, C, B, A
- (C) D, B, A, C
- (D) A, C, D, B

<details><summary>Show answer</summary>

**(B)** D, C, B, A

BCNF is a stricter 3NF. Then come 4NF and 5NF.

</details>

**Q8.** *BCNF.* Read the assertion and the reason, then choose.

- **Assertion A:** A table can be in 3NF but not in BCNF.
- **Reason R:** Every dependency X → A that 3NF allows has a superkey as X.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

3NF also allows X → A when A is part of a candidate key. That exception is the only difference between the two.

</details>

---

[Next set: Software process models](06-software-process-models.md)
