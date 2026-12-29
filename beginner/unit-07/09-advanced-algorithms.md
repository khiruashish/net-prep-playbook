# Advanced algorithms

[Back to Unit 7 lessons](../unit-07.md) · [Detailed notes for this unit](../../paper-2/07-data-structures-algorithms.md)

*Number theory, polynomials and FFT, string matching, parallel, approximation and randomized methods*

**In this lesson:** the basics; Number theoretic algorithms; Polynomials and the FFT; String matching, worked; Parallel sorting, searching and merging; Approximation algorithms; Randomised algorithms; LZW and other compression, worked; Modular powers, worked; parallel transpose.

**Exam weight:** 13 questions in 8 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

**Number theory.** **Euclid's algorithm** finds the greatest common divisor (GCD) by repeated remainders.

**Worked example.** GCD(48, 18): 48 mod 18 = 12, 18 mod 12 = 6, 12 mod 6 = 0. Answer 6.

**Modular power:** to find 3⁵ mod 7, square step by step: 3² = 2, 3⁴ = 4, so 3⁵ = 4 × 3 = 12 = 5 (mod 7).

**Polynomials and FFT:** multiplying two polynomials directly takes O(n²). The **fast Fourier transform** does it in O(n log n).

**String matching:** find a word inside a text of length n; the word has length m.

- **Naive:** try every place. O(nm).
- **Rabin-Karp:** compare hash values first. Average O(n + m).
- **KMP:** when a mismatch happens, use what is already known, and never go back in the text. O(n + m).
- **Boyer-Moore:** compares from the right end and can skip far.

**Worked example.** KMP prefix table for ABAB: 0, 0, 1, 2. After matching ABAB, the last AB is also the beginning AB.

**Parallel algorithms:** many processors together. **PRAM** is the model: EREW (one reader, one writer), CREW, CRCW. **Speed-up** = time alone ÷ time together. **Efficiency** = speed-up ÷ processors.

**Approximation:** for hard problems, accept a nearly best answer with a promise. Vertex cover has a method at most 2 times the best.

**Randomized:** uses chance. **Las Vegas** is always right, but its time varies (random quick sort). **Monte Carlo** has a fixed time, but may be wrong rarely (primality test).

**Exam tip.** Sorting networks compare fixed pairs. **0–1 principle:** if a network sorts every list of 0s and 1s, it sorts everything.

**Quick check.** 4 processors give a speed-up of 3. Efficiency?

<details>
<summary>Show the answer</summary>

75%.

</details>

## Number theoretic algorithms

**Extended Euclid** also finds x and y with ax + by = GCD(a, b). It gives modular inverses.

**Worked example.** Inverse of 7 mod 26: 7 × 15 = 105 = 4 × 26 + 1. So it is 15.

**Euler's φ(n)** counts numbers up to n with no common factor with n. φ(p) = p − 1 for a prime. φ(pq) = (p − 1)(q − 1). φ(12) = 4: 1, 5, 7, 11.

**Fermat's little theorem:** a^(p−1) = 1 (mod p), if p is prime and does not divide a. Example: 2¹⁰ mod 11 = 1.

**Chinese remainder theorem:** x = 2 (mod 3) and x = 3 (mod 5) gives x = 8 (mod 15).

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q63, Q70; [December 2023](../../previous-papers/sessions/december-2023.md) Q76.

## Polynomials and the FFT

A polynomial can be stored by its **coefficients** or by its **values** at enough points. Multiplying values is easy: point by point.

```mermaid
flowchart LR
  A[Coefficients] -->|FFT, n log n| B[Values] -->|multiply, n| C[Values of the product] -->|inverse FFT, n log n| D[Coefficients]
```

The FFT chooses special points, the **complex roots of unity**, so that halves can be shared: T(n) = 2T(n/2) + n.

**Horner's rule** finds a value with n multiplications: 2x³ + 3x + 1 = ((2x + 0)x + 3)x + 1. At x = 2: 23.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q42; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q26; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q27; [June 2023](../../previous-papers/sessions/june-2023.md) Q10.

## String matching, worked

**KMP prefix table** says: when a mismatch comes, how much of the word still matches?

| Word | A | B | A | B | C |
|---|---|---|---|---|---|
| Table | 0 | 0 | 1 | 2 | 0 |

**Rabin-Karp:** compare numbers. Example: Find 31 in 2359023141526731 using mod 11: 31 mod 11 = 9. Check only the places with remainder 9. A match of remainders with different digits is a **spurious hit**.

**Finite automaton matcher:** builds a DFA first, then reads the text once: O(n).

| Method | Preparation | Matching (worst) |
|---|---|---|
| Naive | 0 | nm |
| Rabin-Karp | m | nm (average n + m) |
| KMP | m | n |
| Automaton | m × letters | n |

## Parallel sorting, searching and merging

- **Odd-even transposition sort:** neighbours compare in pairs, by turns. n steps with n processors.
- **Bitonic sort:** O(log² n) steps with a sorting network.
- **Parallel search** with p processors: about log n / log(p + 1) steps on a CREW machine.
- **Parallel merge:** each item finds its place in the other list by binary search: O(log n) steps.

**Cost** = time × processors. It is **cost-optimal** if this equals the best single-processor time.

**Brent's idea:** W total work and depth D take at most W/p + D steps on p processors.

## Approximation algorithms

An answer within a known factor of the best.

| Problem | Method | Within |
|---|---|---|
| Vertex cover | Take both ends of any uncovered edge | 2 × best |
| TSP with triangle inequality | Walk round the MST | 2 × best |
| TSP with triangle inequality | Christofides | 1.5 × best |
| Set cover | Greedy | about ln n × best |
| Bin packing | First fit decreasing | about 11/9 × best |

Without the triangle inequality, no constant factor is possible for TSP unless P = NP.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q86, Q87; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q89.

## Randomised algorithms

- **Las Vegas:** always right, time varies. Random quick sort: expected O(n log n) for **every** input.
- **Monte Carlo:** time fixed, small chance of error. Repeat it to make the error tiny.

**Worked example.** A **Miller-Rabin** prime test is wrong with chance at most 1/4 in one round. After 10 rounds: at most (1/4)¹⁰, about one in a million.

**Skip lists**, **random hashing** and **Karger's minimum cut** also use chance.

## LZW and other compression, worked

**LZW** builds a dictionary while reading. Send ababab. Start: a = 1, b = 2.

| Read | Send | Add |
|---|---|---|
| a, next b | 1 | ab = 3 |
| b, next a | 2 | ba = 4 |
| ab, next a | 3 | aba = 5 |
| ab, end | 3 | |

Output 1, 2, 3, 3: four codes in place of six letters. The receiver rebuilds the same dictionary, so it need not be sent.

**Run-length coding:** aaaabb → 4a2b. **Huffman:** short codes for common letters. These are **lossless**. JPEG and MP3 are **lossy**.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q67.

## Modular powers, worked; parallel transpose

**Worked example.** 5¹³ mod 23. 13 = 8 + 4 + 1. 5² = 25 → 2. 5⁴ → 4. 5⁸ → 16. 5¹³ → 16 × 4 × 5 = 320 → 320 − 299 = **21**.

**Work** = all steps together. **Span** = steps on the longest chain. **Parallelism** = work ÷ span.

**Worked example.** Transpose an n × n matrix by splitting into 4 quarters at the same time: work Θ(n²), span Θ(log n), parallelism **Θ(n²/log n)**.

**Vertex cover** has an easy method that gives at most twice the best size.

**Rabin-Karp** compares hash values first: worst case Θ((n − m + 1)m).

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q35, Q75; [September 2022](../../previous-papers/sessions/september-2022.md) Q86, Q87; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q89.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q67: Which is not in the LZ dictionary for abbaabbaab?

---

[Previous: Complexity theory](../unit-07/08-complexity-theory.md) · [Next: Theory of computation basics](../unit-08/01-theory-of-computation-basics.md)
