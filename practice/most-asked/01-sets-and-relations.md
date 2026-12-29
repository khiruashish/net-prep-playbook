# Practice: Sets and relations

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-01/02-sets-and-relations.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Equivalence relations.* How many equivalence relations are there on a set of 4 items?

- (A) 16
- (B) 12
- (C) 15
- (D) 24

<details><summary>Show answer</summary>

**(C)** 15

Each one is a way to cut the set into groups. The Bell numbers are 1, 2, 5, 15.

</details>

**Q2.** *Reflexive and symmetric.* How many relations on 4 items are both reflexive and symmetric?

- (A) 64
- (B) 16
- (C) 1024
- (D) 4096

<details><summary>Show answer</summary>

**(A)** 64

The 4 pairs (x, x) must be there. The other 6 unordered pairs are free: 2⁶ = 64.

</details>

**Q3.** *Divisor order.* In the set {2, 3, 4, 6, 12} ordered by "divides", which items are minimal?

- (A) 1
- (B) 12
- (C) 2 only
- (D) 2 and 3

<details><summary>Show answer</summary>

**(D)** 2 and 3

Nothing else in the set divides 2 or 3. There are two minimal items, so there is no least item. 12 is the greatest.

</details>

**Q4.** *Functions.* A has 3 items and B has 5. How many one-to-one functions go from A to B?

- (A) 10
- (B) 60
- (C) 243
- (D) 125

<details><summary>Show answer</summary>

**(B)** 60

5 × 4 × 3 = 60.

</details>

**Q5.** *Relation "divides".* On the positive whole numbers, "a divides b" is

- **A.** Reflexive
- **B.** Symmetric
- **C.** Antisymmetric
- **D.** Transitive

Options:

- (A) D only
- (B) C only
- (C) B, C and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(D)** A, C and D only

2 divides 6, but 6 does not divide 2. The other three make it a partial order.

</details>

**Q6.** *Relations on people.* Match each relation with its property.

| | List I | | List II |
|---|---|---|---|
| **A** | Has the same birthday as | **I** | Equivalence relation |
| **B** | Is taller than | **II** | Symmetric, not transitive |
| **C** | Is married to | **III** | Transitive, never reflexive |
| **D** | Is at least as old as | **IV** | Reflexive and transitive |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-I, B-III, C-II, D-IV
- (C) A-I, B-II, C-III, D-IV
- (D) A-II, B-III, C-IV, D-I

<details><summary>Show answer</summary>

**(B)** A-I, B-III, C-II, D-IV

"Same as" relations are usually equivalence relations.

</details>

**Q7.** *Sets.* A = {1, {2}, 3}. Which are true?

- **A.** {2} ∈ A
- **B.** 2 ∈ A
- **C.** {1, 3} ⊆ A
- **D.** {2} ⊆ A

Options:

- (A) A, C and D only
- (B) C only
- (C) A and C only
- (D) A only

<details><summary>Show answer</summary>

**(C)** A and C only

{2} is one item of A. For {2} ⊆ A, the number 2 itself would have to be an item.

</details>

**Q8.** *Transitive closure.* Read the assertion and the reason, then choose.

- **Assertion A:** The transitive closure of {(1, 2), (2, 3)} contains (1, 3).
- **Reason R:** It is the smallest transitive relation that contains the given one.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

(1, 2) and (2, 3) force (1, 3), and nothing else is added.

</details>

---

[Next set: Problem solving and search](10-problem-solving-and-search.md)
