# Practice: Counting and induction

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-01/03-counting-and-induction.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Pigeonhole.* How many people must be in a room so that at least 4 were born in the same month?

- (A) 37
- (B) 13
- (C) 36
- (D) 48

<details><summary>Show answer</summary>

**(A)** 37

With 36 people every month could have exactly 3. One more gives a fourth: 12 × 3 + 1 = 37.

</details>

**Q2.** *Inclusion-exclusion.* How many numbers from 1 to 300 divide by 4 or by 6?

- (A) 112
- (B) 75
- (C) 100
- (D) 125

<details><summary>Show answer</summary>

**(C)** 100

75 + 50 − 25 (those that divide by 12) = 100.

</details>

**Q3.** *Stars and bars.* In how many ways can 9 equal pens go to 4 children?

- (A) 220
- (B) 126
- (C) 495
- (D) 84

<details><summary>Show answer</summary>

**(A)** 220

C(9 + 3, 3) = C(12, 3) = 220.

</details>

**Q4.** *Letters.* How many different arrangements has the word LEVEL?

- (A) 120
- (B) 20
- (C) 30
- (D) 60

<details><summary>Show answer</summary>

**(C)** 30

5!/(2! × 2!) = 120/4 = 30, because L and E each occur twice.

</details>

**Q5.** *Bit strings.* How many 7-bit words begin with 11 or end with 0?

- (A) 96
- (B) 80
- (C) 112
- (D) 64

<details><summary>Show answer</summary>

**(B)** 80

32 + 64 − 16 = 80.

</details>

**Q6.** *Onto functions.* In how many ways can 5 different tasks go to 2 people if each person gets at least one?

- (A) 32
- (B) 10
- (C) 25
- (D) 30

<details><summary>Show answer</summary>

**(D)** 30

2⁵ − 2 = 30. The two cases where one person gets everything are removed.

</details>

**Q7.** *Proof by induction.* Put the steps of a proof by induction in order.

- **A.** Show that P(k + 1) is then true
- **B.** Assume that P(k) is true
- **C.** State what P(n) says
- **D.** Show that P(1) is true

Options:

- (A) D, C, B, A
- (B) C, A, B, D
- (C) C, D, B, A
- (D) B, C, D, A

<details><summary>Show answer</summary>

**(C)** C, D, B, A

P(1) starts the chain. The step from k to k + 1 keeps it going.

</details>

**Q8.** *Combinations.* Read the assertion and the reason, then choose.

- **Assertion A:** C(20, 17) = C(20, 3).
- **Reason R:** C(n, r) = C(n, r + 1) for all n and r.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

Choosing 17 things to take is the same as choosing 3 to leave: C(n, r) = C(n, n − r). R fails for C(4, 1) = 4 and C(4, 2) = 6.

</details>

---

[Next set: Sets and relations](01-sets-and-relations.md)
