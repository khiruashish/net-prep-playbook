# Advanced algorithms

[Unit 7: Data Structures and Algorithms](../07-data-structures-algorithms.md)

*Number theory, polynomials and FFT, string matching, parallel, approximation and randomized methods*

**Exam weight:** 13 questions in 8 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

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

### Number theoretic algorithms

**Extended Euclid** also finds x and y with ax + by = GCD(a, b). It gives modular inverses.

**Worked example.** Inverse of 7 mod 26: 7 × 15 = 105 = 4 × 26 + 1. So it is 15.

**Euler's φ(n)** counts numbers up to n with no common factor with n. φ(p) = p − 1 for a prime. φ(pq) = (p − 1)(q − 1). φ(12) = 4: 1, 5, 7, 11.

**Fermat's little theorem:** a^(p−1) = 1 (mod p), if p is prime and does not divide a. Example: 2¹⁰ mod 11 = 1.

**Chinese remainder theorem:** x = 2 (mod 3) and x = 3 (mod 5) gives x = 8 (mod 15).

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q63, Q70; [December 2023](../../previous-papers/2023.md?id=december-2023) Q76.

### Polynomials and the FFT

A polynomial can be stored by its **coefficients** or by its **values** at enough points. Multiplying values is easy: point by point.

```mermaid
flowchart LR
  A[Coefficients] -->|FFT, n log n| B[Values] -->|multiply, n| C[Values of the product] -->|inverse FFT, n log n| D[Coefficients]
```

The FFT chooses special points, the **complex roots of unity**, so that halves can be shared: T(n) = 2T(n/2) + n.

**Horner's rule** finds a value with n multiplications: 2x³ + 3x + 1 = ((2x + 0)x + 3)x + 1. At x = 2: 23.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q42; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q26; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q27; [June 2023](../../previous-papers/2023.md?id=june-2023) Q10.

### String matching, worked

**KMP prefix table** says: when a mismatch comes, how much of the word still matches?

```mermaid
flowchart LR
  R["String matching"] --> N0["Naive: try every place"]
  R --> N1["KMP: never go back in the text"]
  R --> N2["Rabin-Karp: compare hash values"]
  R --> N3["Boyer-Moore: compare from the right"]
```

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

### Parallel sorting, searching and merging

- **Odd-even transposition sort:** neighbours compare in pairs, by turns. n steps with n processors.
- **Bitonic sort:** O(log² n) steps with a sorting network.
- **Parallel search** with p processors: about log n / log(p + 1) steps on a CREW machine.
- **Parallel merge:** each item finds its place in the other list by binary search: O(log n) steps.

**Cost** = time × processors. It is **cost-optimal** if this equals the best single-processor time.

**Brent's idea:** W total work and depth D take at most W/p + D steps on p processors.

### Approximation algorithms

An answer within a known factor of the best.

| Problem | Method | Within |
|---|---|---|
| Vertex cover | Take both ends of any uncovered edge | 2 × best |
| TSP with triangle inequality | Walk round the MST | 2 × best |
| TSP with triangle inequality | Christofides | 1.5 × best |
| Set cover | Greedy | about ln n × best |
| Bin packing | First fit decreasing | about 11/9 × best |

Without the triangle inequality, no constant factor is possible for TSP unless P = NP.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q86, Q87; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q89.

### Randomised algorithms

- **Las Vegas:** always right, time varies. Random quick sort: expected O(n log n) for **every** input.
- **Monte Carlo:** time fixed, small chance of error. Repeat it to make the error tiny.

**Worked example.** A **Miller-Rabin** prime test is wrong with chance at most 1/4 in one round. After 10 rounds: at most (1/4)¹⁰, about one in a million.

**Skip lists**, **random hashing** and **Karger's minimum cut** also use chance.

### LZW and other compression, worked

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

### Modular powers, worked; parallel transpose

**Worked example.** 5¹³ mod 23. 13 = 8 + 4 + 1. 5² = 25 → 2. 5⁴ → 4. 5⁸ → 16. 5¹³ → 16 × 4 × 5 = 320 → 320 − 299 = **21**.

**Work** = all steps together. **Span** = steps on the longest chain. **Parallelism** = work ÷ span.

**Worked example.** Transpose an n × n matrix by splitting into 4 quarters at the same time: work Θ(n²), span Θ(log n), parallelism **Θ(n²/log n)**.

**Vertex cover** has an easy method that gives at most twice the best size.

**Rabin-Karp** compares hash values first: worst case Θ((n − m + 1)m).

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q35, Q75; [September 2022](../../previous-papers/2022.md?id=september-2022) Q86, Q87; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q89.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Number theoretic algorithms

**Euclid.** gcd(a, b) = gcd(b, a mod b), because any common divisor of a and b also divides the remainder.

gcd(252, 105): 252 mod 105 = 42; 105 mod 42 = 21; 42 mod 21 = 0. Answer **21**. It takes O(log min(a, b)) steps. Neighbouring Fibonacci numbers are the worst case.

**Extended Euclid** also finds x and y with ax + by = gcd(a, b). If the gcd is 1, x is the *inverse* of a mod b.

**Inverse of 3 mod 11:** 11 = 3·3 + 2 and 3 = 2 + 1. Back: 1 = 3 − 2 = 3 − (11 − 3·3) = 4·3 − 11. The inverse is **4**, and 12 mod 11 = 1.

**Fast power.** Square again and again, and multiply where the exponent has a 1 bit. 3¹³ mod 7: 13 = 8 + 4 + 1. The powers 3¹, 3², 3⁴, 3⁸ are 3, 2, 4, 2. So 2 × 4 × 3 = 24 mod 7 = **3**. It takes O(log n) multiplications.

| Theorem | Says |
|---|---|
| Fermat | aᵖ⁻¹ ≡ 1 (mod p), p prime, p does not divide a |
| Euler | a^φ(n) ≡ 1 (mod n) if gcd(a, n) = 1 |
| Chinese remainder | One solution modulo the product, if the moduli have no common factors |

*Chinese remainder:* x ≡ 2 (mod 3) and x ≡ 3 (mod 5) gives **x ≡ 8 (mod 15)**.

### Polynomial arithmetic

- **Horner:** 2x³ + 3x − 5 = ((2x + 0)x + 3)x − 5. A polynomial of degree n needs only n multiplications.
- Multiplying two polynomials of degree n directly takes O(n²).

### Fast Fourier transform

**Start here.** A polynomial of degree n can be stored as n + 1 *coefficients*, or as its values at n + 1 *points*. Multiplying is slow in the first form and easy in the second. The FFT moves between them quickly.

```mermaid
flowchart LR
  A["Coefficients"] -->|"FFT: n log n"| B["Values"]
  B -->|"Multiply point by point: n"| C["Values of the product"]
  C -->|"Inverse FFT: n log n"| D["Coefficients of the product"]
```

It uses the complex n-th *roots of unity* as points. Their squares are the roots for n/2, so the work halves: T(n) = 2T(n/2) + n = **Θ(n log n)**.

**Worked example.** (1 + 2x)(3 + x) at the points 1, i, −1, −i:

| Point | First | Second | Product |
|---|---|---|---|
| 1 | 3 | 4 | 12 |
| i | 1 + 2i | 3 + i | 1 + 7i |
| −1 | −1 | 2 | −2 |
| −i | 1 − 2i | 3 − i | 1 − 7i |

The constant term is the average, 12/4 = 3. The full product is **3 + 7x + 2x²**.

The FFT size must be larger than the degree of the *product*, usually the next power of 2.

### String matching

**Start here.** Find a pattern of length m in a text of length n. The naive way starts again after each mismatch: O(nm).

**KMP** does not re-read the text. When a mismatch comes, the matched part already tells you how far to slide. The *prefix function* π gives the longest proper prefix that is also a suffix.

| Pattern | A | B | A | B | A | C | A |
|---|---|---|---|---|---|---|---|
| π | 0 | 0 | 1 | 2 | 3 | 0 | 1 |

If 5 letters matched and the 6th fails, continue with π = 3 letters already matched.

| Algorithm | Preparation | Matching | Idea |
|---|---|---|---|
| Naive | – | O(nm) | Try each place |
| Rabin-Karp | O(m) | O(n + m) expected | Compare rolling hashes; check on a hit |
| Automaton | O(m × alphabet) | O(n) | One state for each matched length |
| KMP | O(m) | O(n) | Prefix function |
| Boyer-Moore | O(m + alphabet) | Often skips letters | Compare from the right end |

A Rabin-Karp hash match that is not a real match is a **spurious hit**.

### Parallel algorithms

| Term | Meaning |
|---|---|
| Speedup | T₁/Tₚ |
| Efficiency | Speedup/p |
| Cost | p × Tₚ; *cost-optimal* if equal in order to the best serial time |
| Work and depth | All operations; longest chain of dependent ones |

**Amdahl:** if a part f must be serial, speedup ≤ 1/(f + (1 − f)/p). With f = 10% it can never pass **10**.

**PRAM models:** EREW (exclusive read and write), CREW (concurrent read), CRCW (both concurrent).

| Problem | Method | Time |
|---|---|---|
| Sorting on a line of n processors | Odd-even transposition | O(n) |
| Sorting network | Bitonic, or Batcher's odd-even merge | O(log² n) depth |
| Searching a sorted list, p processors | (p + 1)-way search | O(log n/log p) |
| Merging, n processors | Rank by binary search | O(log n) |

**Odd-even transposition** on 4, 3, 2, 1:

| Step | Pairs compared | Result |
|---|---|---|
| 1 | (1, 2), (3, 4) | 3 4 1 2 |
| 2 | (2, 3) | 3 1 4 2 |
| 3 | (1, 2), (3, 4) | 1 3 2 4 |
| 4 | (2, 3) | 1 2 3 4 |

n steps are always enough. **0-1 principle:** a comparison network that sorts every input of 0s and 1s sorts everything.

### Approximation algorithms

**Start here.** If the best answer takes too long, accept one that is *provably* near it. Ratio 2 for a minimum problem means at most twice the best cost.

**Vertex cover, ratio 2.** Pick any uncovered edge, take **both** ends, and repeat. The picked edges share no vertex, so any cover needs at least one end of each. We took two.

| Problem | Ratio |
|---|---|
| Vertex cover | 2 |
| Travelling salesman with triangle inequality | 2 (double the MST), 1.5 (Christofides) |
| Set cover | about ln n |
| Bin packing, first fit decreasing | 11/9 (plus a constant) |
| 0/1 knapsack | as near as you like: an FPTAS exists |
| General travelling salesman | no constant ratio unless P = NP |

- **PTAS:** ratio 1 + ε in polynomial time for each fixed ε. **FPTAS:** polynomial in 1/ε as well.

### Randomised algorithms

| | Las Vegas | Monte Carlo |
|---|---|---|
| Answer | Always right | May be wrong |
| Time | Random | Bounded |
| Example | Randomised quicksort | Miller-Rabin primality, Karger's minimum cut |

**Repeat to be sure.** One Miller-Rabin round accepts a composite with probability at most 1/4. After 10 rounds it is at most 4⁻¹⁰, below one in a million.

**Why randomise quicksort?** No fixed input is always bad. The expected number of comparisons is about 1.39 n log₂ n for *every* input.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. Find 7¹⁰ mod 11.
2. Find π for the pattern AABAA.
3. A program is 20% serial. What is the greatest possible speedup?
4. How many multiplications does Horner's rule need for degree 6?

<details>
<summary>Show answers</summary>

1. **1**, by Fermat.
2. **0, 1, 0, 1, 2**.
3. **5**. 1/0.2.
4. **6**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Euclid.* What is the greatest common divisor of 252 and 198?

- (A) 36
- (B) 6
- (C) 9
- (D) 18

<details><summary>Show answer</summary>

**(D)** 18

252 = 198 + 54, 198 = 3 × 54 + 36, 54 = 36 + 18, 36 = 2 × 18.

</details>

**Q2.** *String matching.* Match each method with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Naive | **I** | Uses a table of the pattern's own beginnings |
| **B** | Rabin-Karp | **II** | Compares hash values first |
| **C** | KMP | **III** | Compares from the right and jumps |
| **D** | Boyer-Moore | **IV** | Tries every place |

Options:

- (A) A-IV, B-II, C-I, D-III
- (B) A-II, B-I, C-IV, D-III
- (C) A-IV, B-III, C-II, D-I
- (D) A-III, B-II, C-I, D-IV

<details><summary>Show answer</summary>

**(A)** A-IV, B-II, C-I, D-III

KMP needs O(n + m) even in the worst case.

</details>

**Q3.** *Random methods.* A method always gives the right answer, but its running time depends on chance. It is a

- (A) Monte Carlo method
- (B) greedy method
- (C) Las Vegas method
- (D) parallel method

<details><summary>Show answer</summary>

**(C)** Las Vegas method

A Monte Carlo method has a fixed time but may be wrong with a small chance.

</details>

**Q4.** *Speed-up.* A parallel method on 8 processors is 6 times as quick as the best serial one. What is its efficiency?

- (A) 48%
- (B) 75%
- (C) 60%
- (D) 133%

<details><summary>Show answer</summary>

**(B)** 75%

6/8 = 0.75.

</details>

**Q5.** *Number theory.* The multiplicative inverse of 11 modulo 26 is

- (A) 21
- (B) 19
- (C) 15
- (D) 7

<details><summary>Show answer</summary>

**(B)** 11 × 19 = 209 = 8 × 26 + 1.

</details>

**Q6.** *Fermat's theorem.* The value of 3¹⁰⁰ mod 7 is

- (A) 4
- (B) 3
- (C) 2
- (D) 1

<details><summary>Show answer</summary>

**(A)** 3⁶ ≡ 1 (mod 7) and 100 = 6 × 16 + 4. So the value is 3⁴ = 81 ≡ 4.

</details>

**Q7.** *Chinese remainder theorem.* The smallest positive x with x ≡ 2 (mod 3), x ≡ 1 (mod 4) and x ≡ 2 (mod 5) is

- (A) 5
- (B) 29
- (C) 17
- (D) 57

<details><summary>Show answer</summary>

**(C)** 17 leaves remainders 2, 1 and 2. The solution is unique modulo 60.

</details>

**Q8.** *Fast Fourier transform.* Two polynomials of degree n in coefficient form can be multiplied through the FFT in

- (A) Θ(n²)
- (B) Θ(n)
- (C) Θ(n log n)
- (D) Θ(n² log n)

<details><summary>Show answer</summary>

**(C)** Two transforms, a pointwise product in Θ(n) and one inverse transform. The simple method takes Θ(n²).

</details>

**Q9.** *Horner's rule.* How many multiplications does Horner's rule use for a general polynomial of degree 8?

- (A) 8
- (B) 7
- (C) 15
- (D) 36

<details><summary>Show answer</summary>

**(A)** Each step multiplies by x once and adds the next coefficient, so degree n needs n multiplications.

</details>

**Q10.** *Approximation algorithm.* The usual algorithm for vertex cover picks an uncovered edge and adds both ends. If the smallest cover has 12 vertices, the guaranteed limit on the size of its result is

- (A) 144 vertices
- (B) 24 vertices
- (C) 12 vertices
- (D) 18 vertices

<details><summary>Show answer</summary>

**(B)** The picked edges share no vertex, and any cover needs one end of each. So the result is at most twice the optimum.

</details>

**Q11.** *Parallel algorithms.* An algorithm has work W = 1000 and depth D = 20. The bound that Brent's theorem gives for its time on 50 processors is

- (A) 1000
- (B) 50
- (C) 20
- (D) 40

<details><summary>Show answer</summary>

**(D)** T ≤ W/p + D = 1000/50 + 20 = 40.

</details>

## Past papers

12 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 76 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 10 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 27, 89 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 26 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 86, 87 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 35, 42, 75 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 63, 70 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q67: Which is not in the LZ dictionary for abbaabbaab?
