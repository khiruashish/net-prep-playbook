# Practice: Data modelling

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-04/02-data-modelling.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Natural join size.* R(A, B) has 40 rows and S(B, C) has 12 rows. B is the primary key of S, and a non-null foreign key in R. How many rows does the natural join have?

- (A) 40
- (B) 52
- (C) 12
- (D) 480

<details><summary>Show answer</summary>

**(A)** 40

Each row of R finds exactly one partner in S, so the join has as many rows as R.

</details>

**Q2.** *Outer join.* Table X has keys 1, 2, 3, 4. Table Y has keys 3, 4, 5. How many rows has the full outer join on the key?

- (A) 2
- (B) 12
- (C) 7
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

Two keys match (3, 4). Add the lonely rows 1, 2 from X and 5 from Y: 2 + 2 + 1 = 5.

</details>

**Q3.** *Tables from an ER diagram.* Two entity sets E and F are linked by a many-to-many relationship that has one attribute. What is the smallest number of tables?

- (A) 4
- (B) 1
- (C) 3
- (D) 2

<details><summary>Show answer</summary>

**(C)** 3

One table for E, one for F and one for the relationship, which holds both keys and its attribute.

</details>

**Q4.** *Keys.* Which statements are true?

- **A.** Every candidate key is a superkey
- **B.** Every superkey is a candidate key
- **C.** A table can have several candidate keys
- **D.** A primary key may contain a null value

Options:

- (A) A and C only
- (B) A and B only
- (C) C and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(A)** A and C only

A candidate key is a smallest superkey. One candidate key becomes the primary key, which can never be null.

</details>

**Q5.** *Attributes.* Match each kind of attribute with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | Composite | **I** | Languages a person speaks |
| **B** | Multivalued | **II** | Years of service, from the joining date |
| **C** | Derived | **III** | Full name: first and last |
| **D** | Key | **IV** | Employee number |

Options:

- (A) A-II, B-I, C-IV, D-III
- (B) A-III, B-II, C-IV, D-I
- (C) A-III, B-I, C-II, D-IV
- (D) A-III, B-IV, C-II, D-I

<details><summary>Show answer</summary>

**(C)** A-III, B-I, C-II, D-IV

Derived values are worked out, so they are usually not stored.

</details>

**Q6.** *Algebra signs.* Match each operation with its result.

| | List I | | List II |
|---|---|---|---|
| **A** | Selection σ | **I** | Rows linked with **every** row of another table |
| **B** | Projection π | **II** | Same rows, new names |
| **C** | Division ÷ | **III** | Some of the rows |
| **D** | Renaming ρ | **IV** | Some of the columns |

Options:

- (A) A-IV, B-II, C-I, D-III
- (B) A-I, B-III, C-IV, D-II
- (C) A-I, B-IV, C-II, D-III
- (D) A-III, B-IV, C-I, D-II

<details><summary>Show answer</summary>

**(D)** A-III, B-IV, C-I, D-II

Division answers questions with the word "every", such as students who took every course.

</details>

**Q7.** *Division.* Took = {(s1, c1), (s1, c2), (s2, c1), (s3, c1), (s3, c2), (s3, c3)}. Need = {c1, c2}. What is Took ÷ Need?

- (A) {s1, s2, s3}
- (B) {s1, s3}
- (C) {s1}
- (D) {s3}

<details><summary>Show answer</summary>

**(B)** {s1, s3}

s1 has both c1 and c2. s3 has both and one more, which is fine. s2 misses c2.

</details>

**Q8.** *Foreign key.* Read the assertion and the reason, then choose.

- **Assertion A:** A foreign key can never hold a null value.
- **Reason R:** A foreign key value that is not null must exist in the table it refers to.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

A foreign key may be null unless NOT NULL is added. R states the rule correctly.

</details>

---

[Next set: Mathematical logic](01-mathematical-logic.md)
