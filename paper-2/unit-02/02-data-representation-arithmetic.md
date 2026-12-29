# Data representation and computer arithmetic

[Back to Unit 2](../02-computer-system-architecture.md)

**Syllabus covered:** data types; number systems and conversion; complements; fixed point; floating point; error detection codes; addition, subtraction, multiplication and division algorithms.

## Number systems

**Start here.** 347 means 3 × 100 + 4 × 10 + 7. In binary the places are 1, 2, 4, 8 …; in hexadecimal 1, 16, 256 …

- **Decimal to binary:** divide the whole part by 2 again and again and read the remainders upwards. Multiply the fraction by 2 and read the whole parts downwards.
- **Binary to hex:** groups of 4 bits from the point. **To octal:** groups of 3.

**Worked example.** 13.625 = 1101.101₂ = 15.5₈ = D.A₁₆.

**Trap.** 0.1 has no exact binary form, so in Java `0.1 + 0.2 == 0.3` is false.

**Find the base.** If √41 = 5 in base b, then 4b + 1 = 25, so b = **6**.

## Complements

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

## Floating point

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

## Codes

| Code | Point | 5 is |
|---|---|---|
| BCD (8421) | 4 bits for each decimal digit | 0101 |
| Excess-3 | BCD + 3; self-complementing | 1000 |
| Gray | Neighbours differ in one bit | 0111 |

Binary to Gray: keep the first bit, then XOR neighbours. 1011 → **1110**. **BCD addition:** if a digit is over 9 or gives a carry, add 6.

## Error detection and correction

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

## Multiplication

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

## Division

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

## Floating-point arithmetic

- **Add:** compare exponents, shift the *smaller* number right, add, normalise, round.
- **Multiply:** add exponents (subtract one bias), multiply fractions, normalise, round.

## Check yourself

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
