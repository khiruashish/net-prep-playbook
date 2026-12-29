# Performance analysis and recurrences

[Back to Unit 7](../07-data-structures-algorithms.md)

**Syllabus covered:** time and space complexities; asymptotic notation; recurrence relations.

## Why count steps?

**Start here.** Seconds depend on the machine. The *growth* of the number of steps does not. For large input, growth decides everything.

| n | log₂ n | n | n log₂ n | n² | 2ⁿ |
|---|---|---|---|---|---|
| 10 | 3.3 | 10 | 33 | 100 | 1,024 |
| 20 | 4.3 | 20 | 86 | 400 | about 1 million |
| 1,000 | 10 | 1,000 | about 10,000 | 1 million | has 302 digits |

- **Time complexity:** steps as a function of input size. **Space complexity:** memory, including the recursion stack.
- **Best, average and worst case** are different *inputs*. **O, Ω and Θ** are different *bounds*. You can give an O bound for the best case.

## Asymptotic notation

| Notation | Exact meaning | Think |
|---|---|---|
| f = O(g) | f(n) ≤ c·g(n) for some c > 0 and all large n | ≤ |
| f = Ω(g) | f(n) ≥ c·g(n) for some c > 0 and all large n | ≥ |
| f = Θ(g) | Both | = |
| f = o(g) | f/g → 0 | < |
| f = ω(g) | f/g → ∞ | > |

**Worked example.** Show 3n² + 5n = O(n²). For n ≥ 5, 5n ≤ n², so 3n² + 5n ≤ 4n². Take **c = 4, n₀ = 5**.

**Compare two functions** by taking the limit of f/g, or by taking logs. n^(log n) against 2ⁿ: the logs are (log n)² and n, so 2ⁿ is larger.

**Order to remember:** 1, log log n, log n, √n, n, n log n, n², n³, 2ⁿ, n!, nⁿ.

**Traps**

- log₂ n and log₁₀ n have the same order. **2ⁿ and 3ⁿ do not**, nor do 2ⁿ and 2²ⁿ.
- Not every pair can be compared: n and n^(1 + sin n).
- log(n!) = Θ(n log n), but n! is not Θ(nⁿ).

## Reading loops

| Code | Steps |
|---|---|
| `for i = 1..n` | n |
| `for (i = 1; i < n; i *= 2)` | log n |
| `for (i = 2; i < n; i = i * i)` | log log n |
| `for i = 1..n: for j = 1..i` | n(n + 1)/2 = Θ(n²) |
| `for i = 1..n: for (j = 1; j <= n; j += i)` | n(1 + 1/2 + … + 1/n) = Θ(n log n) |
| `while (s < n) { i++; s += i; }` | √n |
| `for (i = n; i > 0; i /= 2) for j = 1..i` | n + n/2 + … = Θ(n) |

## Amortised analysis

**Start here.** A monthly pass costs a lot on day 1 and nothing later. Spread over the month, each ride is cheap.

A dynamic array that doubles: n appends cost n writes plus 1 + 2 + 4 + … < 2n copies. In total less than 3n, so **O(1) amortised** each.

| Method | Idea |
|---|---|
| Aggregate | Total cost ÷ number of operations |
| Accounting | Pay extra now, use the credit later |
| Potential | Stored "energy" Φ; amortised = actual + change in Φ |

It is not the average case: no probability is involved.

## Recurrences

**Start here.** A recursive program describes its own cost with a formula that refers to itself.

Merge sort: T(n) = 2T(n/2) + n.

### Method 1: recursion tree

```mermaid
flowchart TD
  A["n"] --> B["n/2"]
  A --> C["n/2"]
  B --> D["n/4"]
  B --> E["n/4"]
  C --> F["n/4"]
  C --> G["n/4"]
```

Every level adds up to n. There are log₂ n + 1 levels. Total: **Θ(n log n)**.

### Method 2: substitution

Guess the answer, then prove it by induction. For T(n) = T(n − 1) + n, unfold: n + (n − 1) + … + 1 = **Θ(n²)**.

### Method 3: master theorem

For T(n) = aT(n/b) + f(n), the leaves cost n^(log_b a). Compare them with f(n).

| Winner | Result | Example |
|---|---|---|
| Leaves, by a power of n | Θ(n^(log_b a)) | 8T(n/2) + n² = Θ(n³) |
| Tie, f = n^(log_b a) logᵏ n | Θ(f(n) log n) | 2T(n/2) + n log n = Θ(n log² n) |
| f, by a power of n (and regular) | Θ(f(n)) | 2T(n/2) + n² = Θ(n²) |

**Trap: the gap.** T(n) = 2T(n/2) + n/log n does not fit the three cases, because log n is not a power of n. The answer is Θ(n log log n).

### Method 4: change the variable

T(n) = 2T(√n) + log n. Put n = 2ᵐ, S(m) = T(2ᵐ) = 2S(m/2) + m = Θ(m log m). So T(n) = **Θ(log n · log log n)**.

### Common results

| Recurrence | Answer | Where |
|---|---|---|
| T(n/2) + 1 | log n | Binary search |
| T(n/2) + n | n | Quickselect, good pivots |
| T(n − 1) + 1 | n | Factorial |
| 2T(n − 1) + 1 | 2ⁿ | Hanoi, exactly 2ⁿ − 1 |
| T(n − 1) + T(n − 2) + 1 | φⁿ, φ ≈ 1.618 | Naive Fibonacci |
| 3T(n/2) + n | n^1.585 | Karatsuba multiplication |
| 7T(n/2) + n² | n^2.807 | Strassen |
| T(n/3) + T(2n/3) + n | n log n | Uneven split |
| T(n/5) + T(7n/10) + n | n | Median of medians |

**Expert note.** For the last line: 1/5 + 7/10 = 9/10 < 1, so each level costs at most 0.9 of the one above. A decreasing geometric sum is dominated by the first term. **Akra-Bazzi** covers such unequal parts in general.

## Check yourself

1. Solve T(n) = 9T(n/3) + n.
2. Solve T(n) = T(n/2) + 2ⁿ.
3. How many times does the body run for `i = 1; while (i <= 100) i = i * 3`?
4. Which grows faster: n² or n log⁵ n?

<details>
<summary>Show answers</summary>

1. **Θ(n²)**. The leaves win.
2. **Θ(2ⁿ)**.
3. **5**. i = 1, 3, 9, 27, 81.
4. **n²**. A power of n beats any power of log n.

</details>
