# Data representation

[Unit 2: Computer System Architecture](../02-computer-system-architecture.md)

*Writing numbers in bits: number systems, complements, fixed point, floating point, error detection codes*

**Exam weight:** 27 questions in 16 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

Computers store everything in bits, so we need ways to write numbers, negatives and fractions with 0 and 1.

- **Decimal** uses base 10, **binary** base 2, **octal** base 8, **hexadecimal** base 16 (digits 0 to 9, then A to F for 10 to 15).

**Worked example.** Decimal 25 to binary: divide by 2 and note the remainders. 25→12 r1, 12→6 r0, 6→3 r0, 3→1 r1, 1→0 r1. Read upwards: 11001.

- **Binary to hex:** group in fours from the right. 1101 0110 = D6.

**Negative numbers.** **1's complement:** flip every bit. **2's complement:** flip every bit and add 1. Computers use 2's complement because subtraction becomes addition.

**Worked example.** −5 in 4 bits: 5 is 0101, flip to 1010, add 1 to get 1011.

With n bits, 2's complement covers −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1. For 8 bits that is −128 to 127.

**Fixed point** keeps the dot in one place. **Floating point** is like scientific notation: a sign, an exponent and a fraction. In IEEE 754 single precision these take 1, 8 and 23 bits, with an exponent bias of 127. Double precision uses 1, 11 and 52 bits, with bias 1023.

**Error detection:** a **parity bit** makes the count of 1s even (or odd). It catches any single wrong bit. **Hamming distance** is how many positions differ between two codes. To detect d errors you need distance d + 1; to correct d errors, 2d + 1.

**Exam tip.** Overflow in 2's complement happens when two numbers of the same sign give an answer of the opposite sign.

**Quick check.** What is hex 2F in decimal?

<details>
<summary>Show the answer</summary>

2 × 16 + 15 = 47.

</details>

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q8; [December 2024](../../previous-papers/2024.md?id=december-2024) Q82.

### Changing between number systems

```mermaid
flowchart TD
  D["Decimal"] -->|"divide by 2, read remainders up"| B["Binary"]
  B -->|"add place values"| D
  B -->|"groups of 3"| O["Octal"]
  B -->|"groups of 4"| H["Hexadecimal"]
```

- **Any base to decimal:** multiply each digit by its place value. 1A3 in hex = 1 × 256 + 10 × 16 + 3 = 419.
- **Decimal to any base:** keep dividing and read the remainders upwards.
- **A decimal fraction to binary:** keep multiplying by 2 and read the whole parts downwards. 0.625 × 2 = **1**.25, 0.25 × 2 = **0**.5, 0.5 × 2 = **1**.0. So 0.625 = 0.101.
- **Binary to octal:** groups of three. 110 101 = 65 in octal.

Some fractions never end in binary. 0.1 is one of them, so computers store it only approximately.

**Asked in:** [June 2025](../../previous-papers/2025.md?id=june-2025) Q29.

### Codes: BCD, Excess-3, Gray and ASCII

- **BCD:** each decimal digit in 4 bits. 59 = 0101 1001.
- **Excess-3:** BCD plus 3. The digit 5 becomes 1000. It is **self-complementing**: flipping the bits gives the 9's complement.
- **Gray code:** neighbours differ in one bit. **Binary to Gray:** keep the first bit, then XOR each pair of neighbours. 1011 becomes 1110.
- **ASCII:** letters as 7-bit numbers. A = 65, a = 97, 0 = 48. **Unicode** covers all scripts, including Hindi and Kannada.

**Asked in:** [December 2023](../../previous-papers/2023.md?id=december-2023) Q6; [June 2025](../../previous-papers/2025.md?id=june-2025) Q44.

### Complements and subtraction

For base r there are two complements: **(r − 1)'s** and **r's**. In decimal they are 9's and 10's; in binary 1's and 2's.

![4-bit numbers on a wheel: 0000 to 0111 are 0 to 7, and 1000 to 1111 are −8 to −1](../../assets/diagrams/twos-complement-wheel.svg)

*After 0111 (7) comes 1000 (−8): that step is overflow.*

**Worked example.** 7 − 5 in 4 bits: 7 = 0111, −5 = 1011. Add: 1 0010. Drop the extra carry: 0010 = **2**.

**Worked example.** 5 − 7: 0101 + 1001 = 1110. There is no carry and the first bit is 1, so it is negative. Flip and add 1: 0010, so the answer is **−2**.

| Method, 4 bits | Range | Zeros |
|---|---|---|
| Sign and magnitude | −7 to 7 | Two |
| 1's complement | −7 to 7 | Two |
| 2's complement | −8 to 7 | One |

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q10; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q5.

### Floating point (IEEE 754), worked

A number is stored as sign, exponent and fraction: value = (−1)ˢ × 1.fraction × 2^(exponent − bias).

![IEEE 754 single precision: 1 sign bit, 8 exponent bits, 23 fraction bits, filled in for −6.5](../../assets/diagrams/ieee-754-single.svg)

**Worked example.** Store −6.5 in single precision.

1. 6.5 = 110.1 in binary = 1.101 × 2².
2. Sign = 1, because it is negative.
3. Exponent = 2 + 127 = 129 = 10000001.
4. Fraction = 101 followed by twenty 0s. The leading 1 is not stored.

**Special values:** exponent all 0s and fraction 0 means zero. Exponent all 1s and fraction 0 means infinity. Exponent all 1s with another fraction means **NaN** (not a number), such as 0 ÷ 0.

**To add two floating-point numbers:** make the exponents equal, add the fractions, normalise and round.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q16.

### Multiplication: shift-add and Booth

Binary multiplication is like school multiplication: for each 1 in the multiplier, add a shifted copy.

```mermaid
flowchart TD
  A["Look at Q0 and Q−1"] --> B{"Pair?"}
  B -->|"10"| S["A ← A − M"]
  B -->|"01"| P["A ← A + M"]
  B -->|"00 or 11"| N["Nothing"]
  S --> R["Arithmetic shift right"]
  P --> R
  N --> R
  R --> A
```

**Worked example.** 5 × 3 = 101 × 011: 101 + 1010 = 1111 = 15.

**Booth's algorithm** also handles negative numbers. Look at the present bit and the bit to its right (start with an extra 0):

| Pair | Do |
|---|---|
| 00 or 11 | Only shift |
| 10 | Subtract the multiplicand, then shift |
| 01 | Add the multiplicand, then shift |

It is quick when there are long runs of 1s: 0111110 needs only one subtraction and one addition. Alternating bits such as 010101 are its worst case.

### Division: restoring and non-restoring

Computers divide like long division: shift, try to subtract, note 1 or 0.

- **Restoring:** subtract. If the result is negative, write 0 and add the divisor back.
- **Non-restoring:** if negative, do not add back; in the next step add instead of subtracting. It needs fewer steps.

**Worked example.** 13 ÷ 4 = 1101 ÷ 100: quotient 11 (3), remainder 1.

**Divide overflow** happens when the answer does not fit, or when dividing by 0.

### Error-detecting and error-correcting codes

**Parity:** add a bit so that the count of 1s is even. It misses two wrong bits.

![Hamming code 0110011: which places each check bit covers](../../assets/diagrams/hamming-7-4.svg)

*Each row has an even number of 1s under its dots.*

**Hamming code:** put check bits at places 1, 2, 4, 8. Each checks certain places, and together they point to the wrong bit. For m data bits you need r check bits with 2ʳ ≥ m + r + 1.

**Worked example.** m = 4: r = 3, because 8 ≥ 8. So 4 data bits need 3 check bits, giving 7 bits: Hamming (7, 4).

**Worked example.** Data 1011 at places 3, 5, 6, 7, with even parity. P1 checks 1, 3, 5, 7: 1, 0, 1 has two 1s, so P1 = 0. P2 checks 2, 3, 6, 7: 1, 1, 1 gives P2 = 1. P4 checks 4, 5, 6, 7: 0, 1, 1 gives P4 = 0. The code is **0110011**.

If place 5 is flipped in travel, checks 1 and 4 fail and 1 + 4 = 5: that is the wrong place.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q5.

### Adding and subtracting in other bases

Work as in decimal, but carry when you reach the base.

**Worked example.** Base 4: 313 + 322. 3 + 2 = 5 = 11₄: write 1, carry 1. 1 + 2 + 1 = 4 = 10₄: write 0, carry 1. 3 + 3 + 1 = 7 = 13₄. Answer **1301₄**.

**Worked example.** Hexadecimal: 3A − 49. This is 58 − 73 = −15. In 8 bits: 256 − 15 = 241 = **F1**.

**Worked example.** (−14) + (−15) in 8 bits: 11110010 + 11110001 = 1 11100011. Drop the carry: **11100011** = −29. No overflow.

**Overflow test:** the carry into the sign bit differs from the carry out of it.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q34; [November 2017](../../previous-papers/november-2017-paper-2.md) Q2; [July 2018](../../previous-papers/july-2018-paper-2.md) Q96.

### Fractions and quick base changes

Digits after the point have weights 1/8, 1/64, … in octal.

**Worked example.** 0.4₈ = 4/8 = 0.5. 0.24₈ = 2/8 + 4/64 = 0.3125.

**Octal to hexadecimal:** go through binary. 57₈ = 101 111 = 0010 1111 = **2F**.

**Binary to octal:** 10 111 010 = **272₈**. Group from the right for whole numbers, and from the left after the point.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q9, Q10; [November 2017](../../previous-papers/november-2017-paper-2.md) Q7; [July 2018](../../previous-papers/july-2018-paper-2.md) Q95; [November 2021](../../previous-papers/2021.md?id=november-2021) Q82; [June 2023](../../previous-papers/2023.md?id=june-2023) Q32.

### Hamming distance and the Hamming bound

| Smallest distance d | Can detect | Can correct |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 1 | 0 |
| 3 | 2 | 1 |
| 4 | 3 | 1 |
| 5 | 4 | 2 |

Detect d − 1; correct ⌊(d − 1)/2⌋. So to correct t errors you need d ≥ **2t + 1**.

**Hamming bound:** M code words of length n over q symbols, correcting t errors, must fit: M × (sum of C(n, i)(q − 1)ⁱ for i = 0 to t) ≤ qⁿ. A code that meets it exactly is **perfect**.

**Worked example.** Hamming (7, 4): 2⁴ × (1 + 7) = 128 = 2⁷. It is perfect.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q64, Q65; [July 2018](../../previous-papers/july-2018-paper-2.md) Q49.

### Finding the base from an equation; codes that complement themselves

**Base from the roots:** the numbers in the equation are written in an unknown base b, and the roots are one digit each.

**Worked example.** x² − 11x + 22 = 0 has roots 3 and 6. Sum 9 = (11) in base b = b + 1, so b = **8**. Check: product 18 = 2 × 8 + 2.

**Self-complementing code:** changing every 0 to 1 and every 1 to 0 gives the code of 9 − digit.

| Digit | 8421 | 2421 | Excess-3 |
|---|---|---|---|
| 3 | 0011 | 0011 | 0110 |
| 6 | 0110 | 1100 | 1001 |

2421 and excess-3 are self-complementing; 8421 is not.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q18; [December 2019](../../previous-papers/2019.md?id=december-2019) Q12, Q69; [November 2020](../../previous-papers/2020.md?id=november-2020) Q8; [November 2021](../../previous-papers/2021.md?id=november-2021) Q81; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q11.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Number systems

**Start here.** 347 means 3 × 100 + 4 × 10 + 7. In binary the places are 1, 2, 4, 8 …; in hexadecimal 1, 16, 256 …

- **Decimal to binary:** divide the whole part by 2 again and again and read the remainders upwards. Multiply the fraction by 2 and read the whole parts downwards.
- **Binary to hex:** groups of 4 bits from the point. **To octal:** groups of 3.

**Worked example.** 13.625 = 1101.101₂ = 15.5₈ = D.A₁₆.

**Trap.** 0.1 has no exact binary form, so in Java `0.1 + 0.2 == 0.3` is false.

**Find the base.** If √41 = 5 in base b, then 4b + 1 = 25, so b = **6**.

### Complements

**Start here.** A car meter with 4 digits that goes back 1 from 0000 shows 9999. So 9999 can stand for −1. Computers do this in binary: subtraction becomes addition.

| | Rule | 0101 (5) becomes |
|---|---|---|
| 1's complement | Flip all bits | 1010 |
| **2's complement** | Flip and add 1 | 1011 (−5) |

**Quick way:** from the right, copy up to and including the first 1, then flip the rest.

| n bits | Range | Zeros |
|---|---|---|
| Unsigned | 0 to 2ⁿ − 1 | 1 |
| Sign and magnitude, 1's complement | −(2ⁿ⁻¹ − 1) to 2ⁿ⁻¹ − 1 | 2 |
| **2's complement** | −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1 | 1 |

**Overflow.** Adding two numbers of the *same* sign gives the opposite sign. In hardware: V = carry into the sign bit ⊕ carry out of it. In 4 bits, 0110 + 0011 = 1001: 6 + 3 looks like −7, so it is overflow.

**Trap.** A carry out is **not** overflow for signed numbers: 1111 + 0001 = 0000 with carry 1 is correct (−1 + 1 = 0).

**Sign extension:** to widen a signed number, repeat the sign bit. 1011 becomes 11111011.

### Floating point

**Start here.** It is scientific notation in binary: 6.02 × 10²³ keeps a sign, some digits and an exponent.

| IEEE 754 | Sign | Exponent | Fraction | Bias |
|---|---|---|---|---|
| Single, 32 bits | 1 | 8 | 23 | 127 |
| Double, 64 bits | 1 | 11 | 52 | 1023 |

> Value = (−1)ˢ × 1.F × 2^(E − bias)

The leading 1 is not stored, which saves a bit.

**Worked example: −6.5 in single precision**

1. 6.5 = 110.1₂ = 1.101 × 2².
2. E = 2 + 127 = 129 = 10000001.
3. Bits: 1 10000001 10100000000000000000000 = **C0D00000**₁₆.

| E | F | Meaning |
|---|---|---|
| 0 | 0 | ±0 |
| 0 | not 0 | Denormal: 0.F × 2^(1 − bias) |
| All 1s | 0 | ±∞ |
| All 1s | not 0 | NaN |

**Expert note.** More exponent bits give more *range*; more fraction bits give more *precision*. Addition is not associative: with a large A, (A + (−A)) + 1 = 1, but A + (−A + 1) may be 0.

### Codes

| Code | Point | 5 is |
|---|---|---|
| BCD (8421) | 4 bits for each decimal digit | 0101 |
| Excess-3 | BCD + 3; self-complementing | 1000 |
| Gray | Neighbours differ in one bit | 0111 |

Binary to Gray: keep the first bit, then XOR neighbours. 1011 → **1110**. **BCD addition:** if a digit is over 9 or gives a carry, add 6.

### Error detection and correction

**Hamming distance** = number of places in which two words differ. With minimum distance d you can detect **d − 1** errors, or correct **⌊(d − 1)/2⌋**.

- **Parity bit:** makes the number of 1s even (or odd). It finds any *odd* number of errors.
- **Checksum** and **CRC** are explained in Unit 9.

**Hamming code** for m data bits: r check bits with 2ʳ ≥ m + r + 1. For 4 data bits, r = 3. Check bits sit at positions 1, 2, 4.

**Worked example.** Data 1011, even parity:

| Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Kind | p₁ | p₂ | d | p₄ | d | d | d |
| Bit | **0** | **1** | 1 | **0** | 0 | 1 | 1 |

p₁ checks positions 1, 3, 5, 7; p₂ checks 2, 3, 6, 7; p₄ checks 4, 5, 6, 7. If position 6 is received wrong, checks p₂ and p₄ fail: 2 + 4 = **6**. The failed checks give the address of the error.

### Multiplication

**Shift and add** works as on paper: for every 1 in the multiplier, add the multiplicand, then shift.

**Booth's algorithm** handles signed numbers and skips runs of 1s, because 0111 = 1000 − 1.

| Q₀ Q₋₁ | Action, then arithmetic shift right |
|---|---|
| 00 or 11 | Nothing |
| 10 | A ← A − M |
| 01 | A ← A + M |

**Worked example.** 5 × (−3): M = 0101, −M = 1011, Q = 1101.

| Step | Action | A | Q | Q₋₁ |
|---|---|---|---|---|
| Start | – | 0000 | 1101 | 0 |
| 1 | 10: A − M, shift | 1101 | 1110 | 1 |
| 2 | 01: A + M, shift | 0001 | 0111 | 0 |
| 3 | 10: A − M, shift | 1110 | 0011 | 1 |
| 4 | 11: Nothing, shift | 1111 | 0001 | 1 |

The result is 1111 0001 = **−15**.

The worst case is alternating bits (0101…). The best is a long run of equal bits.

### Division

**Restoring division.** Shift A, Q left. Subtract M from A. If A is negative, set Q₀ = 0 and add M back; if not, set Q₀ = 1.

**Worked example.** 11 ÷ 3: M = 0011, Q = 1011.

| Step | A, Q after the shift | A − M | Result |
|---|---|---|---|
| 1 | 00001 011· | −2 | negative: restore, Q₀ = 0: A = 00001, Q = 0110 |
| 2 | 00010 110· | −1 | negative: restore, Q₀ = 0: A = 00010, Q = 1100 |
| 3 | 00101 100· | 2 | keep, Q₀ = 1: A = 00010, Q = 1001 |
| 4 | 00101 001· | 2 | keep, Q₀ = 1: A = 00010, Q = 0011 |

Quotient 0011 = **3**, remainder 0010 = **2**.

**Non-restoring** division does not add back. If A is negative, the next step *adds* M in place of subtracting. It needs one operation per bit, plus a possible final correction.

**Divide overflow** occurs if the quotient does not fit, or the divisor is 0.

### Floating-point arithmetic

- **Add:** compare exponents, shift the *smaller* number right, add, normalise, round.
- **Multiply:** add exponents (subtract one bias), multiply fractions, normalise, round.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. What is the 8-bit 2's complement of 44?
2. How many check bits does a Hamming code need for 16 data bits?
3. Which number is 0x41200000 in single precision?
4. Convert Gray 1101 to binary.

<details>
<summary>Show answers</summary>

1. **11010100**. 44 is 00101100.
2. **5**. 2⁵ = 32 ≥ 16 + 5 + 1.
3. **10**. E = 130, so 1.25 × 2³.
4. **1001**. Keep 1, then XOR each result with the next bit.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Base change.* The number (3F)₁₆ in octal is

- (A) 63
- (B) 37
- (C) 76
- (D) 77

<details><summary>Show answer</summary>

**(D)** 77

3F = 0011 1111 = 111 111 in groups of three = 77. In decimal it is 63.

</details>

**Q2.** *Two's complement.* What is −45 in 8-bit two's complement?

- (A) 11010011
- (B) 10101101
- (C) 11010010
- (D) 00101101

<details><summary>Show answer</summary>

**(A)** 11010011

45 = 00101101. Turn the bits: 11010010. Add 1: 11010011.

</details>

**Q3.** *Range.* Which numbers fit into 10-bit two's complement?

- (A) −511 to 511
- (B) 0 to 1023
- (C) −512 to 512
- (D) −512 to 511

<details><summary>Show answer</summary>

**(D)** −512 to 511

−2⁹ to 2⁹ − 1. There is one more negative number than positive ones.

</details>

**Q4.** *Overflow.* Which 4-bit two's complement sum overflows?

- (A) 0101 + 1100
- (B) 0101 + 0100
- (C) 1111 + 1110
- (D) 0011 + 0010

<details><summary>Show answer</summary>

**(B)** 0101 + 0100

5 + 4 = 9 is larger than 7. The others are 5 − 4 = 1, −1 − 2 = −3 and 3 + 2 = 5.

</details>

**Q5.** *Unknown base.* (34) in base b equals (22) in base 10. What is b?

- (A) 5
- (B) 7
- (C) 6
- (D) 8

<details><summary>Show answer</summary>

**(C)** 6

3b + 4 = 22, so b = 6.

</details>

**Q6.** *Gray code.* What is the Gray code of binary 1101?

- (A) 0100
- (B) 1011
- (C) 1001
- (D) 1110

<details><summary>Show answer</summary>

**(B)** 1011

Keep the first bit, then XOR neighbours: 1, 1⊕1 = 0, 1⊕0 = 1, 0⊕1 = 1.

</details>

**Q7.** *IEEE 754.* What does the 32-bit pattern with sign 1, exponent 10000001 and fraction 0100… mean?

- (A) 5.0
- (B) −2.5
- (C) −5.0
- (D) −1.25

<details><summary>Show answer</summary>

**(C)** −5.0

The exponent is 129 − 127 = 2 and the number 1.01₂ = 1.25. So −1.25 × 4 = −5.

</details>

**Q8.** *Codes.* Match each code for the digit 7.

| | List I | | List II |
|---|---|---|---|
| **A** | 8421 BCD | **I** | 0100 |
| **B** | Excess-3 | **II** | 0111 |
| **C** | 2421 | **III** | 1101 |
| **D** | 7 in Gray code | **IV** | 1010 |

Options:

- (A) A-II, B-IV, C-III, D-I
- (B) A-IV, B-II, C-III, D-I
- (C) A-II, B-III, C-I, D-IV
- (D) A-II, B-IV, C-I, D-III

<details><summary>Show answer</summary>

**(A)** A-II, B-IV, C-III, D-I

Excess-3 is 7 + 3 = 10. In 2421, 2 + 4 + 1 = 7.

</details>

**Q9.** *Booth's algorithm.* In Booth's multiplication, the current multiplier bit is 1 and the bit to its right is 0. The action before the shift is

- (A) Complement the multiplier
- (B) Add the multiplicand
- (C) Subtract the multiplicand
- (D) No addition or subtraction

<details><summary>Show answer</summary>

**(C)** The pair 10 marks the start of a run of 1s, where the multiplicand is subtracted. The pair 01 marks the end, where it is added.

</details>

**Q10.** *Booth's algorithm.* How many additions and subtractions together does Booth's algorithm need for the 8-bit multiplier 01111100?

- (A) 8
- (B) 6
- (C) 5
- (D) 2

<details><summary>Show answer</summary>

**(D)** There is one run of 1s: one subtraction at its start and one addition at its end. Simple shift-and-add would need 5 additions.

</details>

**Q11.** *Division algorithm.* In non-restoring division, when the partial remainder becomes negative, the next step

- (A) Shifts and subtracts the divisor
- (B) Adds the divisor back, then shifts and subtracts
- (C) Shifts and adds the divisor
- (D) Stops with an overflow

<details><summary>Show answer</summary>

**(C)** Restoring and then shifting and subtracting gives 2(R + D) − D = 2R + D. So a shift followed by one addition has the same effect.

</details>

## Past papers

17 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 29, 44 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 82 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 11 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 6 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 32 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 5, 8 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 5 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 81, 82 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 8 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 12, 69 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 18 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 10, 16 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q9: Octal 0.4051 in decimal.
- Q10: Octal 2357 in hexadecimal.
- Q34: 3AH − 49H in 8 bits.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q64: Errors corrected with minimum distance 2t + 1.
- Q65: Hamming bound for a t-error-correcting code.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q2: Add 313 and 322 in base 4.
- Q7: Binary 1011101011 in octal.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q49: Minimum Hamming distance to correct t errors.
- Q95: 110101101 in hexadecimal.
- Q96: (−14) + (−15) in 8 bits.
