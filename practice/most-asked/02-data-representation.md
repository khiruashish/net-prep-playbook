# Practice: Data representation

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-02/04-data-representation.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Base change.* The number (3F)₁₆ in octal is

- (A) 76
- (B) 77
- (C) 63
- (D) 37

<details><summary>Show answer</summary>

**(B)** 77

3F = 0011 1111 = 111 111 in groups of three = 77. In decimal it is 63.

</details>

**Q2.** *Two's complement.* What is −45 in 8-bit two's complement?

- (A) 11010011
- (B) 10101101
- (C) 00101101
- (D) 11010010

<details><summary>Show answer</summary>

**(A)** 11010011

45 = 00101101. Turn the bits: 11010010. Add 1: 11010011.

</details>

**Q3.** *Range.* Which numbers fit into 10-bit two's complement?

- (A) −512 to 512
- (B) −511 to 511
- (C) −512 to 511
- (D) 0 to 1023

<details><summary>Show answer</summary>

**(C)** −512 to 511

−2⁹ to 2⁹ − 1. There is one more negative number than positive ones.

</details>

**Q4.** *Overflow.* Which 4-bit two's complement sum overflows?

- (A) 0011 + 0010
- (B) 0101 + 1100
- (C) 1111 + 1110
- (D) 0101 + 0100

<details><summary>Show answer</summary>

**(D)** 0101 + 0100

5 + 4 = 9 is larger than 7. The others are 5 − 4 = 1, −1 − 2 = −3 and 3 + 2 = 5.

</details>

**Q5.** *Unknown base.* (34) in base b equals (22) in base 10. What is b?

- (A) 8
- (B) 6
- (C) 7
- (D) 5

<details><summary>Show answer</summary>

**(B)** 6

3b + 4 = 22, so b = 6.

</details>

**Q6.** *Gray code.* What is the Gray code of binary 1101?

- (A) 1011
- (B) 1110
- (C) 0100
- (D) 1001

<details><summary>Show answer</summary>

**(A)** 1011

Keep the first bit, then XOR neighbours: 1, 1⊕1 = 0, 1⊕0 = 1, 0⊕1 = 1.

</details>

**Q7.** *IEEE 754.* What does the 32-bit pattern with sign 1, exponent 10000001 and fraction 0100… mean?

- (A) −2.5
- (B) −1.25
- (C) 5.0
- (D) −5.0

<details><summary>Show answer</summary>

**(D)** −5.0

The exponent is 129 − 127 = 2 and the number 1.01₂ = 1.25. So −1.25 × 4 = −5.

</details>

**Q8.** *Codes.* Match each code for the digit 7.

| | List I | | List II |
|---|---|---|---|
| **A** | 8421 BCD | **I** | 0111 |
| **B** | Excess-3 | **II** | 1010 |
| **C** | 2421 | **III** | 0100 |
| **D** | 7 in Gray code | **IV** | 1101 |

Options:

- (A) A-II, B-III, C-IV, D-I
- (B) A-IV, B-II, C-III, D-I
- (C) A-I, B-II, C-IV, D-III
- (D) A-I, B-II, C-III, D-IV

<details><summary>Show answer</summary>

**(C)** A-I, B-II, C-IV, D-III

Excess-3 is 7 + 3 = 10. In 2421, 2 + 4 + 1 = 7.

</details>

---

[All practice sets](../README.md)
