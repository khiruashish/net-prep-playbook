# Data representation

[Back to Unit 2 lessons](../unit-02.md) · [Detailed notes for this unit](../../paper-2/02-computer-system-architecture.md)

*Writing numbers in bits: number systems, complements, fixed point, floating point, error detection codes*

**In this lesson:** the basics; Changing between number systems; Codes: BCD, Excess-3, Gray and ASCII; Complements and subtraction; Floating point (IEEE 754), worked; Multiplication: shift-add and Booth; Division: restoring and non-restoring; Error-detecting and error-correcting codes; Adding and subtracting in other bases; Fractions and quick base changes; Hamming distance and the Hamming bound; Finding the base from an equation; codes that complement themselves.

**Exam weight:** 27 questions in 16 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q8; [December 2024](../../previous-papers/sessions/december-2024.md) Q82.

## Changing between number systems

- **Any base to decimal:** multiply each digit by its place value. 1A3 in hex = 1 × 256 + 10 × 16 + 3 = 419.
- **Decimal to any base:** keep dividing and read the remainders upwards.
- **A decimal fraction to binary:** keep multiplying by 2 and read the whole parts downwards. 0.625 × 2 = **1**.25, 0.25 × 2 = **0**.5, 0.5 × 2 = **1**.0. So 0.625 = 0.101.
- **Binary to octal:** groups of three. 110 101 = 65 in octal.

Some fractions never end in binary. 0.1 is one of them, so computers store it only approximately.

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q29.

## Codes: BCD, Excess-3, Gray and ASCII

- **BCD:** each decimal digit in 4 bits. 59 = 0101 1001.
- **Excess-3:** BCD plus 3. The digit 5 becomes 1000. It is **self-complementing**: flipping the bits gives the 9's complement.
- **Gray code:** neighbours differ in one bit. **Binary to Gray:** keep the first bit, then XOR each pair of neighbours. 1011 becomes 1110.
- **ASCII:** letters as 7-bit numbers. A = 65, a = 97, 0 = 48. **Unicode** covers all scripts, including Hindi and Kannada.

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q6; [June 2025](../../previous-papers/sessions/june-2025.md) Q44.

## Complements and subtraction

For base r there are two complements: **(r − 1)'s** and **r's**. In decimal they are 9's and 10's; in binary 1's and 2's.

**Worked example.** 7 − 5 in 4 bits: 7 = 0111, −5 = 1011. Add: 1 0010. Drop the extra carry: 0010 = **2**.

**Worked example.** 5 − 7: 0101 + 1001 = 1110. There is no carry and the first bit is 1, so it is negative. Flip and add 1: 0010, so the answer is **−2**.

| Method, 4 bits | Range | Zeros |
|---|---|---|
| Sign and magnitude | −7 to 7 | Two |
| 1's complement | −7 to 7 | Two |
| 2's complement | −8 to 7 | One |

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q10; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q5.

## Floating point (IEEE 754), worked

A number is stored as sign, exponent and fraction: value = (−1)ˢ × 1.fraction × 2^(exponent − bias).

**Worked example.** Store −6.5 in single precision.

1. 6.5 = 110.1 in binary = 1.101 × 2².
2. Sign = 1, because it is negative.
3. Exponent = 2 + 127 = 129 = 10000001.
4. Fraction = 101 followed by twenty 0s. The leading 1 is not stored.

**Special values:** exponent all 0s and fraction 0 means zero. Exponent all 1s and fraction 0 means infinity. Exponent all 1s with another fraction means **NaN** (not a number), such as 0 ÷ 0.

**To add two floating-point numbers:** make the exponents equal, add the fractions, normalise and round.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q16.

## Multiplication: shift-add and Booth

Binary multiplication is like school multiplication: for each 1 in the multiplier, add a shifted copy.

**Worked example.** 5 × 3 = 101 × 011: 101 + 1010 = 1111 = 15.

**Booth's algorithm** also handles negative numbers. Look at the present bit and the bit to its right (start with an extra 0):

| Pair | Do |
|---|---|
| 00 or 11 | Only shift |
| 10 | Subtract the multiplicand, then shift |
| 01 | Add the multiplicand, then shift |

It is quick when there are long runs of 1s: 0111110 needs only one subtraction and one addition. Alternating bits such as 010101 are its worst case.

## Division: restoring and non-restoring

Computers divide like long division: shift, try to subtract, note 1 or 0.

- **Restoring:** subtract. If the result is negative, write 0 and add the divisor back.
- **Non-restoring:** if negative, do not add back; in the next step add instead of subtracting. It needs fewer steps.

**Worked example.** 13 ÷ 4 = 1101 ÷ 100: quotient 11 (3), remainder 1.

**Divide overflow** happens when the answer does not fit, or when dividing by 0.

## Error-detecting and error-correcting codes

**Parity:** add a bit so that the count of 1s is even. It misses two wrong bits.

**Hamming code:** put check bits at places 1, 2, 4, 8. Each checks certain places, and together they point to the wrong bit. For m data bits you need r check bits with 2ʳ ≥ m + r + 1.

**Worked example.** m = 4: r = 3, because 8 ≥ 8. So 4 data bits need 3 check bits, giving 7 bits: Hamming (7, 4).

**Worked example.** Data 1011 at places 3, 5, 6, 7, with even parity. P1 checks 1, 3, 5, 7: 1, 0, 1 has two 1s, so P1 = 0. P2 checks 2, 3, 6, 7: 1, 1, 1 gives P2 = 1. P4 checks 4, 5, 6, 7: 0, 1, 1 gives P4 = 0. The code is **0110011**.

If place 5 is flipped in travel, checks 1 and 4 fail and 1 + 4 = 5: that is the wrong place.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q5.

## Adding and subtracting in other bases

Work as in decimal, but carry when you reach the base.

**Worked example.** Base 4: 313 + 322. 3 + 2 = 5 = 11₄: write 1, carry 1. 1 + 2 + 1 = 4 = 10₄: write 0, carry 1. 3 + 3 + 1 = 7 = 13₄. Answer **1301₄**.

**Worked example.** Hexadecimal: 3A − 49. This is 58 − 73 = −15. In 8 bits: 256 − 15 = 241 = **F1**.

**Worked example.** (−14) + (−15) in 8 bits: 11110010 + 11110001 = 1 11100011. Drop the carry: **11100011** = −29. No overflow.

**Overflow test:** the carry into the sign bit differs from the carry out of it.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q34; [November 2017](../../previous-papers/november-2017-paper-2.md) Q2; [July 2018](../../previous-papers/july-2018-paper-2.md) Q96.

## Fractions and quick base changes

Digits after the point have weights 1/8, 1/64, … in octal.

**Worked example.** 0.4₈ = 4/8 = 0.5. 0.24₈ = 2/8 + 4/64 = 0.3125.

**Octal to hexadecimal:** go through binary. 57₈ = 101 111 = 0010 1111 = **2F**.

**Binary to octal:** 10 111 010 = **272₈**. Group from the right for whole numbers, and from the left after the point.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q9, Q10; [November 2017](../../previous-papers/november-2017-paper-2.md) Q7; [July 2018](../../previous-papers/july-2018-paper-2.md) Q95; [November 2021](../../previous-papers/sessions/november-2021.md) Q82; [June 2023](../../previous-papers/sessions/june-2023.md) Q32.

## Hamming distance and the Hamming bound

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

## Finding the base from an equation; codes that complement themselves

**Base from the roots:** the numbers in the equation are written in an unknown base b, and the roots are one digit each.

**Worked example.** x² − 11x + 22 = 0 has roots 3 and 6. Sum 9 = (11) in base b = b + 1, so b = **8**. Check: product 18 = 2 × 8 + 2.

**Self-complementing code:** changing every 0 to 1 and every 1 to 0 gives the code of 9 − digit.

| Digit | 8421 | 2421 | Excess-3 |
|---|---|---|---|
| 3 | 0011 | 0011 | 0110 |
| 6 | 0110 | 1100 | 1001 |

2421 and excess-3 are self-complementing; 8421 is not.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q18; [December 2019](../../previous-papers/sessions/december-2019.md) Q12, Q69; [November 2020](../../previous-papers/sessions/november-2020.md) Q8; [November 2021](../../previous-papers/sessions/november-2021.md) Q81; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q11.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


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

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/02-data-representation.md), in the style of the exam.

---

[Previous: Flip-flops and sequential circuits](../unit-02/03-flip-flops-and-sequential-circuits.md) · [Next: Register transfer and microoperations](../unit-02/05-register-transfer-and-microoperations.md)
