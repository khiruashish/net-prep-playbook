# Probability

[Back to Unit 1 lessons](../unit-01.md) · [Detailed notes for this unit](../../paper-2/01-discrete-structures-optimization.md)

*How likely something is, and Bayes’ theorem for updating a guess after new facts*

**In this lesson:** the basics; Sample space and events; Mutually exclusive and independent are different; Conditional probability with a picture; Bayes' theorem with a tree; Random variables and common distributions.

## The basics

**Probability** measures how likely something is, from 0 (impossible) to 1 (certain). When all outcomes are equally likely, it is favourable outcomes ÷ total outcomes.

- Rolling an even number on a die: 3 of 6, so 1/2.
- **Either event:** P(A ∪ B) = P(A) + P(B) − P(A ∩ B).
- **Independent events** do not affect each other: P(A ∩ B) = P(A) × P(B). Two coin tosses are independent.
- **Conditional probability** P(A | B) means "the chance of A, given that B has happened". It is P(A ∩ B) / P(B).

**Bayes' theorem** turns the question around: P(A | B) = P(B | A) × P(A) / P(B). We use it to find a likely cause after seeing a result.

**Worked example.** Machine X makes 60% of bulbs and 2% of its bulbs are bad. Machine Y makes 40% and 5% are bad. A bulb is bad. What is the chance it came from Y? Bad from X: 0.6 × 0.02 = 0.012. Bad from Y: 0.4 × 0.05 = 0.020. Total bad: 0.032. Answer: 0.020 / 0.032 = 0.625.

**Expected value** is the long-run average: multiply each value by its probability and add. For one die it is 3.5.

**Exam tip.** In a Bayes question, first write the "bad" part from every source. The answer is one part divided by the total of all the parts.

**Quick check.** Two coins are tossed. What is the chance of at least one head?

<details>
<summary>Show the answer</summary>

1 − P(no head) = 1 − 1/4 = 3/4.

</details>

## Sample space and events

The **sample space** is the list of all outcomes. An **event** is the part you care about.

Two dice give 6 × 6 = 36 outcomes. "The sum is 7" has 6 of them: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1). So P = 6/36 = 1/6.

**Complement:** P(not A) = 1 − P(A). It is often the quick way for "at least one".

**Worked example.** Roll a die 4 times. P(at least one 6) = 1 − (5/6)⁴ = 1 − 625/1296 ≈ 0.518.

## Mutually exclusive and independent are different

**Mutually exclusive:** both cannot happen together (a coin cannot be head and tail). P(A ∩ B) = 0. **Independent:** one tells you nothing about the other. P(A ∩ B) = P(A)P(B).

If two events can each happen (probability above 0), they cannot be both exclusive and independent. If one happened, you would know that the other did not.

## Conditional probability with a picture

"Given B" means: throw away everything outside B, and count inside B only.

**Worked example.** A family has two children, and boys and girls are equally likely. Outcomes: BB, BG, GB, GG. Given at least one boy, what is the chance of two boys? Keep BB, BG, GB. The answer is **1/3**, not 1/2.

## Bayes' theorem with a tree

```mermaid
flowchart LR
  S[Person] -->|0.01 ill| I[Ill]
  S -->|0.99 well| W[Well]
  I -->|0.9| P1[Test positive: 0.009]
  W -->|0.05| P2[Test positive: 0.0495]
```

Positive tests in total: 0.009 + 0.0495 = 0.0585. P(ill given positive) = 0.009/0.0585 ≈ **0.154**. Even with a good test, most positives here are well, because the illness is rare.

## Random variables and common distributions

A **random variable** is a number that depends on chance.

- **Expected value** E(X) = sum of value × probability. **Variance** = E(X²) − (E(X))². It shows the spread.
- **Binomial:** n tries, each succeeding with chance p. P(k successes) = C(n, k) pᵏ (1 − p)ⁿ⁻ᵏ. Mean np, variance np(1 − p).
- **Poisson:** rare events in a fixed time, such as calls per minute. Mean = variance = λ.
- **Normal:** the bell curve. About 68% lies within one standard deviation and 95% within two.

**Worked example.** 5 fair coins, exactly 2 heads: C(5,2)/2⁵ = 10/32 = 0.3125.

---

[Previous: Counting and induction](../unit-01/03-counting-and-induction.md) · [Next: Group theory](../unit-01/05-group-theory.md)
