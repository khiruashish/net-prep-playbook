# Probability

[Unit 1: Discrete Structures and Optimization](../01-discrete-structures-optimization.md)

*How likely something is, and Bayes’ theorem for updating a guess after new facts*

**Exam weight:** 11 questions in 9 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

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

**Asked in:** [December 2023](../../previous-papers/2023.md?id=december-2023) Q1; [June 2025](../../previous-papers/2025.md?id=june-2025) Q27.

### Sample space and events

The **sample space** is the list of all outcomes. An **event** is the part you care about.

```mermaid
flowchart TD
  N0["Experiment: roll a die"] --> N1
  N1["Sample space: 1 to 6"] --> N2
  N2["Event: even = 2, 4, 6"] --> N3
  N3["Probability = 3/6"]
```

Two dice give 6 × 6 = 36 outcomes. "The sum is 7" has 6 of them: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1). So P = 6/36 = 1/6.

**Complement:** P(not A) = 1 − P(A). It is often the quick way for "at least one".

**Worked example.** Roll a die 4 times. P(at least one 6) = 1 − (5/6)⁴ = 1 − 625/1296 ≈ 0.518.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q45, Q72.

### Mutually exclusive and independent are different

**Mutually exclusive:** both cannot happen together (a coin cannot be head and tail). P(A ∩ B) = 0. **Independent:** one tells you nothing about the other. P(A ∩ B) = P(A)P(B).

If two events can each happen (probability above 0), they cannot be both exclusive and independent. If one happened, you would know that the other did not.

**Asked in:** [December 2024](../../previous-papers/2024.md?id=december-2024) Q22.

### Conditional probability with a picture

"Given B" means: throw away everything outside B, and count inside B only.

**Worked example.** A family has two children, and boys and girls are equally likely. Outcomes: BB, BG, GB, GG. Given at least one boy, what is the chance of two boys? Keep BB, BG, GB. The answer is **1/3**, not 1/2.

### Bayes' theorem with a tree

```mermaid
flowchart LR
  S[Person] -->|0.01 ill| I[Ill]
  S -->|0.99 well| W[Well]
  I -->|0.9| P1[Test positive: 0.009]
  W -->|0.05| P2[Test positive: 0.0495]
```

Positive tests in total: 0.009 + 0.0495 = 0.0585. P(ill given positive) = 0.009/0.0585 ≈ **0.154**. Even with a good test, most positives here are well, because the illness is rare.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q2.

### Random variables and common distributions

A **random variable** is a number that depends on chance.

```mermaid
flowchart LR
  R["Distributions"] --> N0["Binomial: successes in n tries"]
  R --> N1["Poisson: arrivals in a time"]
  R --> N2["Geometric: tries until the first success"]
  R --> N3["Normal: bell shape"]
```

- **Expected value** E(X) = sum of value × probability. **Variance** = E(X²) − (E(X))². It shows the spread.
- **Binomial:** n tries, each succeeding with chance p. P(k successes) = C(n, k) pᵏ (1 − p)ⁿ⁻ᵏ. Mean np, variance np(1 − p).
- **Poisson:** rare events in a fixed time, such as calls per minute. Mean = variance = λ.
- **Normal:** the bell curve. About 68% lies within one standard deviation and 95% within two.

**Worked example.** 5 fair coins, exactly 2 heads: C(5,2)/2⁵ = 10/32 = 0.3125.

### Waiting lines: Poisson arrivals and Little's law

If events come at an average rate, the chance of exactly k in a period with mean λ is e^(−λ) λᵏ/k!. The chance of **none** is e^(−λ).

**Worked example.** 30 customers an hour on average. In 40 minutes the mean is 20. P(none) = e^(−20).

**Little's law:** average number in the system L = arrival rate λ × average time W.

**Worked example.** 10 customers arrive a minute and 40 are inside on average: each stays 40/10 = **4 minutes**.

In a simple one-server queue (M/M/1) with arrival rate λ and service rate μ: use ρ = λ/μ, average number in the system = ρ/(1 − ρ), average time = 1/(μ − λ).

**Worked example.** λ = 8, μ = 10 an hour: ρ = 0.8, 4 customers on average, 0.5 hour each.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q53; [June 2023](../../previous-papers/2023.md?id=june-2023) Q57.

### A probability from a formula

If p(i) is given by a rule, add p over the values you want. First check that all of them add up to 1.

**Worked example.** p(i) = (5 − i)/15 for i = 0 to 4: 5/15, 4/15, 3/15, 2/15, 1/15, total 1. P(even) = p(0) + p(2) + p(4) = 9/15 = **0.6**.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q84.

### Bayes with rare causes, worked

**Worked example.** A cold causes a cough 80% of the time. 5% of people have a cold and 10% have a cough. P(cold given cough) = 0.8 × 0.05/0.1 = **0.4**.

**Drawing without putting back:** = 5 red and 3 blue balls, take 2. Same colour: (C(5,2) + C(3,2))/C(8,2) = (10 + 3)/28 = **13/28**.

**Three coins, one or two heads:** 3 + 3 = 6 of 8: 3/4.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q3; [June 2026](../../previous-papers/2026.md?id=june-2026) Q137.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Probability

**Start here.** With equally likely outcomes, P = favourable ÷ total.

| Rule | Form |
|---|---|
| Complement | P(not A) = 1 − P(A) |
| Addition | P(A ∪ B) = P(A) + P(B) − P(A ∩ B) |
| Conditional | P(A given B) = P(A ∩ B)/P(B) |
| Independent | P(A ∩ B) = P(A)·P(B) |
| Mutually exclusive | P(A ∩ B) = 0 |

**Trap.** Mutually exclusive events with non-zero probability are **never** independent. If one occurs, the other cannot.

**Worked example.** Two dice. P(sum 7) = 6/36 = **1/6**. P(sum 7 given that the first is 4) is also 1/6, so these two events are independent.

| Distribution | Use | Mean | Variance |
|---|---|---|---|
| Binomial (n, p) | Successes in n trials | np | np(1 − p) |
| Geometric (p) | Trials up to the first success | 1/p | (1 − p)/p² |
| Poisson (λ) | Rare events in an interval | λ | λ |

**Linearity:** E(X + Y) = E(X) + E(Y), even if X and Y are **dependent**. If n people take hats at random, the expected number of correct hats is n × 1/n = 1.

### Bayes' theorem

**Start here.** You know how often a cause gives a result. Bayes turns it round: you saw the result, so how likely is the cause?

> P(cause given result) = P(result given cause) × P(cause) ÷ P(result)

**Worked example.** 1% of code changes have a serious bug. A scanner flags 90% of the bad changes and 5% of the good ones. A change is flagged. How likely is a bug? Take 10,000 changes:

```mermaid
flowchart LR
  A[10,000 changes] --> B[100 bad]
  A --> G[9,900 good]
  B --> BF[90 flagged]
  B --> BN[10 missed]
  G --> GF[495 flagged]
  G --> GN[9,405 clear]
```

P = 90/(90 + 495) = **0.154**, or about 15%. The bug is rare, so most flags are false. Ignoring this is the *base rate fallacy*.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. Box A has 3 red and 1 blue ball. Box B has 1 red and 3 blue. A box is picked at random and a red ball is drawn. Find P(box A).

<details>
<summary>Show answers</summary>

1. **3/4**. (3/4)/(3/4 + 1/4); the halves cancel.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Sample space.* Two dice are thrown. What is the chance that the sum is 9?

- (A) 5/36
- (B) 1/6
- (C) 1/9
- (D) 1/12

<details><summary>Show answer</summary>

**(C)** 1/9

(3,6), (4,5), (5,4), (6,3): 4 of 36.

</details>

**Q2.** *Events.* Which statements are true?

- **A.** If A and B exclude each other, P(A ∪ B) = P(A) + P(B)
- **B.** Events that exclude each other are always independent
- **C.** P(not A) = 1 − P(A)
- **D.** If A and B are independent, P(A ∩ B) = P(A) × P(B)

Options:

- (A) A and C only
- (B) C and D only
- (C) A only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(D)** A, C and D only

If one excludes the other, knowing A tells you a lot about B: they are dependent.

</details>

**Q3.** *Bayes.* 30% of e-mails are spam. A word occurs in 40% of the spam and in 10% of the other mails. A mail has this word. What is the chance that it is spam?

- (A) 12/19
- (B) 2/5
- (C) 4/5
- (D) 3/10

<details><summary>Show answer</summary>

**(A)** 12/19

0.12/(0.12 + 0.07) = 12/19 ≈ 0.63.

</details>

**Q4.** *Expected value.* A game pays ₹60 with the chance 1/4 and nothing otherwise. A ticket costs ₹20. What is the average result for each game?

- (A) A gain of ₹5
- (B) A loss of ₹5
- (C) Zero
- (D) A gain of ₹40

<details><summary>Show answer</summary>

**(B)** A loss of ₹5

60/4 − 20 = 15 − 20 = −5.

</details>

## Past papers

9 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 137 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 27 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 22 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 45, 72 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 1 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 57 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 2 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 3 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q53: Poisson arrivals, 30 an hour. Probability of none in 40 minutes.
- Q84: p(i) = (33 − i)/561 for i = 0 to 32. Probability of an even number.
