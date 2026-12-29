# Performance analysis

[Back to Unit 7 lessons](../unit-07.md) · [Detailed notes for this unit](../../paper-2/07-data-structures-algorithms.md)

*How time grows with input: big O, omega, theta, recurrences, master theorem*

**In this lesson:** the basics; Time and space complexity; Reading loops, a small table; Little-o and little-omega; Solving recurrences three ways; Amortised analysis; When the master theorem has a log below; Largest input in a given time.

**Exam weight:** 24 questions in 15 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

We compare methods by how the work **grows** as the input grows, not by seconds on one machine.

- **Big O (O):** an upper limit; grows no faster than this.
- **Omega (Ω):** a lower limit; grows at least this fast.
- **Theta (Θ):** both, so the exact growth.

**From fast to slow:** 1 &lt; log n &lt; √n &lt; n &lt; n log n &lt; n² &lt; n³ &lt; 2ⁿ &lt; n! &lt; nⁿ.

**How to count:** one simple step is O(1). A loop to n is O(n). A loop inside a loop is O(n²). Halving each time is O(log n). Keep the biggest part and drop constants: 3n² + 5n + 2 is O(n²).

**Worked example.** for (i = 1; i &lt; n; i = i \* 2) takes values 1, 2, 4, 8 …, so it runs about log₂ n times: O(log n).

**Recurrence:** a formula for methods that call themselves.

**Master theorem** for T(n) = a T(n/b) + f(n). Compare f(n) with n^(log_b a):

- f is smaller: T = Θ(n^(log_b a)).
- They are equal: T = Θ(n^(log_b a) × log n).
- f is larger (and well behaved): T = Θ(f(n)).

**Worked example.** Merge sort: T(n) = 2T(n/2) + n. n^(log₂2) = n, equal, so Θ(n log n).

**Worked example.** Binary search: T(n) = T(n/2) + 1. n⁰ = 1, equal, so Θ(log n).

**Worked example.** T(n) = 4T(n/2) + n. n^(log₂4) = n², which is larger than n, so Θ(n²).

**Best, average and worst case** describe different inputs. **Amortized** cost is the average over many steps.

**Exam tip.** T(n) = T(n − 1) + n gives Θ(n²). T(n) = 2T(n − 1) + 1 gives Θ(2ⁿ).

**Quick check.** Which grows faster, n log n or n²?

<details>
<summary>Show the answer</summary>

n².

</details>

## Time and space complexity

**Time complexity** counts steps as the input grows. **Space complexity** counts extra memory.

```text
total = 0                    1 time
for i in 1..n:               n times
    for j in 1..n:           n × n times
        total = total + 1
```

Time O(n²), extra space O(1). Recursion uses stack space: a depth of n means O(n) space.

## Reading loops, a small table

| Loop | Runs | Order |
|---|---|---|
| i = i + 1 up to n | n | O(n) |
| i = i + 2 up to n | n/2 | O(n) |
| i = i × 2 up to n | log₂ n | O(log n) |
| j up to i, inside i up to n | n(n + 1)/2 | O(n²) |
| j = j × 2 inside i up to n | n log n | O(n log n) |
| while i × i ≤ n | √n | O(√n) |

## Little-o and little-omega

- f = **O**(g): f grows no faster than g (like ≤).
- f = **Ω**(g): at least as fast (like ≥).
- f = **Θ**(g): the same rate (like =).
- f = **o**(g): strictly slower (like &lt;).
- f = **ω**(g): strictly faster (like >).

**Worked example.** log(n!) = Θ(n log n). 2ⁿ⁺¹ = O(2ⁿ), but 2²ⁿ is not O(2ⁿ).

## Solving recurrences three ways

**Substitution (unrolling):** T(n) = T(n − 1) + n = T(n − 2) + (n − 1) + n = … = 1 + 2 + … + n = n(n + 1)/2, so Θ(n²).

**Recursion tree** for T(n) = 2T(n/2) + n: each level costs n, and there are log₂ n + 1 levels, so Θ(n log n).

**Master theorem:** compare f(n) with n^(log_b a).

| T(n) | n^(log_b a) | Answer |
|---|---|---|
| 8T(n/2) + n² | n³ | Θ(n³) |
| 7T(n/2) + n² | n^2.81 | Θ(n^2.81), Strassen |
| 2T(n/2) + n² | n | Θ(n²) |
| 3T(n/4) + n log n | n^0.79 | Θ(n log n) |
| T(2n/3) + 1 | 1 | Θ(log n) |

**When it does not apply directly:** 2T(n/2) + n/log n, because the difference is not a power of n.

**Worked example.** T(n) = 2T(√n) + log n. Put n = 2ᵐ: S(m) = 2S(m/2) + m = Θ(m log m). So T(n) = Θ(log n × log log n).

## Amortised analysis

A list doubles its space when full. Most insertions cost 1, but some cost n for copying. For n insertions the copying costs 1 + 2 + 4 + … &lt; 2n, so the total is below 3n and the **average is O(1)**. Methods: **aggregate**, **accounting** (save a little each time) and **potential**.

## When the master theorem has a log below

T(n) = 2T(n/2) + n/log n. Each level costs n/log(n/2ⁱ). The sum over the levels is n × (1 + 1/2 + 1/3 + …) = **Θ(n log log n)**.

**Extended rule** for T(n) = aT(n/b) + n^(log_b a) × (log n)^k:

| k | Answer |
|---|---|
| k > −1 | n^(log_b a) (log n)^(k + 1) |
| k = −1 | n^(log_b a) log log n |
| k &lt; −1 | n^(log_b a) |

**Worked example.** T(m) = T(3m/4) + 1: a = 1, so m⁰ = 1, k = 0: **Θ(log m)**.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q31; [July 2018](../../previous-papers/july-2018-paper-2.md) Q21.

## Largest input in a given time

**Worked example.** One step takes 1 µs and we have 1 second = 10⁶ steps.

| Steps needed | Largest n |
|---|---|
| n | 1,000,000 |
| n² | 1000 |
| n³ | 100 |
| 2ⁿ | 19 |
| n! | 9 |

**Tower of Hanoi:** T(n) = 2T(n − 1) + 1 = 2ⁿ − 1 moves. Example: 5 discs: 31.

**From quick to slow:** binary search, heap sort, adding two n × n matrices, Hanoi.

**Asked in:** [June 2026](https://ntaexampapers.com/ugc-net-computer-science-and-applications-question-paper/) Q60; [December 2025](https://ntaexampapers.com/ugc-net-computer-science-and-applications-question-paper/) Q91; [August 2024](https://ntaexampapers.com/ugc-net-computer-science-and-applications-question-paper/) Q128; June 2023 Q56 (from an unofficial copy).

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q31: T(n) = 2T(n/2) + n/lg n

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q21: T(m) = T(3m/4) + 1

---

[Previous: Graphs and hashing](../unit-07/03-graphs-and-hashing.md) · [Next: Searching and sorting](../unit-07/05-searching-and-sorting.md)
