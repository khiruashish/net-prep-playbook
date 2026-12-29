# Selected topics and advanced algorithms

[Back to Unit 7](../07-data-structures-algorithms.md)

**Syllabus covered:** number theoretic algorithms; polynomial arithmetic; fast Fourier transform; string matching; parallel algorithms for sorting, searching and merging; approximation algorithms; randomised algorithms.

## Number theoretic algorithms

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

## Polynomial arithmetic

- **Horner:** 2x³ + 3x − 5 = ((2x + 0)x + 3)x − 5. A polynomial of degree n needs only n multiplications.
- Multiplying two polynomials of degree n directly takes O(n²).

## Fast Fourier transform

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

## String matching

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

## Parallel algorithms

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

## Approximation algorithms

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

## Randomised algorithms

| | Las Vegas | Monte Carlo |
|---|---|---|
| Answer | Always right | May be wrong |
| Time | Random | Bounded |
| Example | Randomised quicksort | Miller-Rabin primality, Karger's minimum cut |

**Repeat to be sure.** One Miller-Rabin round accepts a composite with probability at most 1/4. After 10 rounds it is at most 4⁻¹⁰, below one in a million.

**Why randomise quicksort?** No fixed input is always bad. The expected number of comparisons is about 1.39 n log₂ n for *every* input.

## Check yourself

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
