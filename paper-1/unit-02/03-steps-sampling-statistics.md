# Steps of research, sampling and testing

[Unit 2: Research Aptitude](../02-research-aptitude.md)

**Syllabus covered:** steps of research, with the ideas of sampling, hypothesis and data analysis that they need.

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

Research is like cooking for a large feast. You choose the dish (problem), write the recipe (design), taste one spoon (sample), judge the pot (analysis) and tell others how it went (report).

### Words you need first

| Word | Meaning |
|---|---|
| **Population** | everyone you want to know about |
| **Sample** | the part you study |
| **Mean** | the ordinary average |
| **Null hypothesis** | the claim that there is no effect |
| **Significance level** | the risk of a false alarm that you accept, often 5% |
| **Reliability** | same result again |
| **Validity** | measures the right thing |

### The whole picture

```mermaid
flowchart TD
N0["Problem"]
N1["Review of literature"]
N2["Hypothesis"]
N3["Design"]
N4["Collect data"]
N5["Analyse"]
N6["Conclude"]
N7["Report"]
N0 --> N1
N1 --> N2
N2 --> N3
N3 --> N4
N4 --> N5
N5 --> N6
N6 --> N7
```

### Steps of research

Each step feeds the next. The question decides the design, the design decides the data, and the data decide the conclusion.

**Advantages**

- Order saves time and avoids missing data
- Others can follow and check

**Disadvantages and limits**

- Real studies often go back a step

> **Common mistake:** The review of literature comes before the hypothesis, because you must know what is already known.

### Hypothesis: the basics

A hypothesis is a statement that data can support or reject. The null hypothesis (H₀) says "no difference"; the alternative (H₁) says there is one.

**Main points**

- Clear
- Testable
- Links variables
- Based on earlier knowledge

**Advantages**

- Gives direction and limits the data needed

**Disadvantages and limits**

- May make you look only for what you expect

**Where it is used**

- Experiments and surveys. Some qualitative studies start without one.

### Sampling: the basics

We study a part to know about the whole.

**Picture it:** One spoon tells you about the pot, if you stir it first. Stirring is random selection.

**Main points**

- **Probability sampling:** simple random, systematic, stratified, cluster
- **Non-probability sampling:** convenience, purposive, quota, snowball

**Advantages**

- Saves time and money
- Often allows better control than studying everyone

**Disadvantages and limits**

- A biased sample gives a wrong answer, however large
- There is always some sampling error

**Where it is used**

- Opinion polls, quality checks, medical trials

### Descriptive and inferential statistics

Descriptive statistics summarise the data you have: mean, median, mode, standard deviation. Inferential statistics judge the population from the sample: t-test, chi-square, ANOVA.

**Example:** Marks 4, 6, 6, 8, 11: mean 35/5 = 7, median 6, mode 6.

**Advantages**

- **Descriptive:** quick picture
- **Inferential:** a statement about many from a few

**Disadvantages and limits**

- **Inferential:** always carries a chance of error

> **Common mistake:** A very large or small value pulls the mean but hardly moves the median.

### Errors in testing a hypothesis

A type I error is a false alarm: rejecting a true H₀. A type II error is a miss: not rejecting a false H₀.

**Picture it:** A smoke alarm that rings with no fire is type I. An alarm that stays silent in a fire is type II.

**Disadvantages and limits**

- With the same sample size, making one error rarer makes the other more common

**Where it is used**

- **Medicine:** a useless drug accepted is Type I; a useful drug rejected is Type II

## Learn

### The steps

```mermaid
flowchart TD
  A[1 Choose the problem] --> B[2 Review the literature] --> C[3 State objectives and hypothesis] --> D[4 Design the study] --> E[5 Choose the sample] --> F[6 Collect data] --> G[7 Analyse] --> H[8 Interpret, conclude] --> I[9 Report]
  B -.->|sharpen| A
```

**A good problem** is clear, new, useful, and possible with your time, money and skill (**FINER**: feasible, interesting, novel, ethical, relevant).

**Review of literature** shows what is known, the *gap*, and methods to use.

**Operational definition:** says how a thing is measured. "Achievement = marks in the final test."

### Hypothesis

A testable guess about a relation.

| | |
|---|---|
| **Null H₀** | No difference or relation |
| **Alternative H₁** | There is one |
| Directional (one-tailed) | A is **higher** than B |
| Non-directional (two-tailed) | A and B differ |

A hypothesis must be testable, clear and specific. Not every study needs one: exploratory, historical and much qualitative research begins with **questions**.

### Sampling

**Start here.** To taste a pot of soup, one spoon is enough, *if you stir first*. A sample is the spoon; randomness is the stirring.

```mermaid
flowchart LR
  R["Sampling"] --> N0["Probability: random, systematic, stratified, cluster"]
  R --> N1["Non-probability: convenience, purposive, quota, snowball"]
```

| Probability (each has a known chance) | How |
|---|---|
| **Simple random** | Lottery |
| **Systematic** | Every k-th, k = N/n, random start |
| **Stratified** | Groups that are *alike inside*; take some from **each** |
| **Cluster** | Groups that are *mixed inside*; take **some whole groups** |
| Multistage | State → district → village |

| Non-probability | How |
|---|---|
| Convenience | Whoever is near |
| **Purposive** | Chosen by judgement |
| Quota | Fixed numbers, but not random |
| **Snowball** | Each person names others; hidden groups |

*Systematic example.* 1,000 names, sample 50: k = **20**. Start at 7: 7, 27, 47, …

*Proportional strata.* 600 boys and 400 girls, sample 50: **30 and 20**.

**Sampling error** gets smaller with a larger sample. **Non-sampling error** (bad questions, false answers) does not. **Standard error** = σ/√n, so to halve it you need **four** times the sample.

*Population → parameter (μ, σ). Sample → statistic (x̄, s).*

### Levels of measurement (Stevens)

```mermaid
flowchart TD
  N0["Nominal: names only"] --> N1
  N1["Ordinal: order too"] --> N2
  N2["Interval: equal gaps too"] --> N3
  N3["Ratio: true zero too"]
```

| Level | Order | Equal steps | True zero | Example | Centre |
|---|---|---|---|---|---|
| **Nominal** | No | No | No | Blood group | Mode |
| **Ordinal** | Yes | No | No | Rank | Median |
| **Interval** | Yes | Yes | No | °C, IQ | Mean |
| **Ratio** | Yes | Yes | **Yes** | Weight, income | All |

40 °C is not "twice as hot" as 20 °C. 40 kg is twice 20 kg.

### Describing data

For 2, 4, 4, 6, 9: mean **5**, median **4**, mode **4**, range **7**.

| Shape | Order |
|---|---|
| Symmetric | Mean = median = mode |
| Positive skew (tail right) | Mean > median > mode |
| Negative skew | Mean < median < mode |

One very large value moves the **mean**, hardly the median. That is why income is given as a median.

**Normal curve:** 68% of values within 1σ, 95% within 2σ (1.96 exactly), 99.7% within 3σ.

![Normal curve with 68, 95 and 99.7 per cent zones](../../assets/diagrams/normal-curve.svg)

**z = (x − mean)/σ.** 70 marks with mean 60 and σ 5: z = **2**, better than about 97.7%.

**Correlation r** runs from −1 to +1. r = −0.9 is *stronger* than +0.5. r² is the shared variance: r = 0.8 gives **64%**.

### Testing a hypothesis

**Start here.** A court says "innocent until proved guilty". H₀ is "innocent". You reject it only with strong evidence.

```mermaid
flowchart TD
  N0["State H0 and H1"] --> N1
  N1["Choose the significance level"] --> N2
  N2["Collect the sample"] --> N3
  N3["Work out the test value"] --> N4
  N4["Reject or do not reject H0"]
```

| | H₀ is true | H₀ is false |
|---|---|---|
| **Reject H₀** | **Type I error (α)**: punish an innocent | Correct: *power* = 1 − β |
| **Keep H₀** | Correct | **Type II error (β)**: free the guilty |

**If p ≤ α, reject H₀.** With α = 0.05 and p = 0.03, reject. If α is made smaller, Type I falls but Type II rises; a larger sample helps both.

**Trap.** You never "prove" or "accept" H₀; you *fail to reject* it. And p is **not** the probability that H₀ is true.

| Compare | Test |
|---|---|
| Two means, small sample | **t-test** |
| Two means, large sample, σ known | z-test |
| Three or more means | **ANOVA (F)** |
| Counts in categories | **Chi-square** |
| Two ranks | Spearman's ρ |
| Relation of two interval variables | Pearson's r |

| Parametric | Non-parametric twin |
|---|---|
| Independent t | Mann-Whitney U |
| Paired t | Wilcoxon signed rank |
| One-way ANOVA | Kruskal-Wallis |

**Degrees of freedom:** one-sample t: n − 1; two groups: n₁ + n₂ − 2; chi-square table: (rows − 1)(columns − 1). A 3 × 4 table has **6**.

**Expert note.** Three separate t-tests for three groups raise the chance of a false alarm to about 1 − 0.95³ = 14%. So use ANOVA. A small p does not mean a *large* effect: report the effect size too.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. Every 10th customer is asked. Which sampling is it?
2. p = 0.08 and α = 0.05. What do you decide?
3. Houses are numbered 1 to 50. Which level of measurement is this?
4. You compare the mean marks of four sections. Which test do you use?

<details>
<summary>Show answers</summary>

1. **Systematic**.
2. **Do not reject H₀**.
3. **Nominal**: the numbers are only names.
4. **ANOVA**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Steps.* Put these steps in order.

- **A.** Collect data
- **B.** Find the problem
- **C.** Study earlier work
- **D.** Draw conclusions
- **E.** Form a hypothesis

Options:

- (A) D, E, B, A, C
- (B) B, C, D, E, A
- (C) C, D, E, B, A
- (D) B, C, E, A, D

<details><summary>Show answer</summary>

**(D)** B, C, E, A, D

Analysis comes between collecting data and drawing conclusions.

</details>

**Q2.** *Sampling.* Match each kind with its rule.

| | List I | | List II |
|---|---|---|---|
| **A** | Simple random | **I** | Everyone has the same chance |
| **B** | Stratified | **II** | Divide into groups, then draw from each |
| **C** | Cluster | **III** | Fill fixed numbers without chance |
| **D** | Quota | **IV** | Choose whole groups, such as schools |

Options:

- (A) A-I, B-III, C-II, D-IV
- (B) A-I, B-II, C-IV, D-III
- (C) A-I, B-II, C-III, D-IV
- (D) A-III, B-II, C-I, D-IV

<details><summary>Show answer</summary>

**(B)** A-I, B-II, C-IV, D-III

The first three are probability methods. Quota sampling is not.

</details>

**Q3.** *Scales.* Temperature in °C is measured on which scale?

- (A) Interval
- (B) Ratio
- (C) Nominal
- (D) Ordinal

<details><summary>Show answer</summary>

**(A)** Interval

The steps are equal, but 0 °C does not mean "no temperature". Weight has a true zero, so it is on a ratio scale.

</details>

**Q4.** *Z-score.* The mean is 60 and the standard deviation 8. What is the z-score of 76?

- (A) 16
- (B) 1.5
- (C) 2
- (D) 0.5

<details><summary>Show answer</summary>

**(C)** 2

(76 − 60)/8 = 2: two standard deviations above the mean.

</details>

**Q5.** *Errors in testing.* Which are true?

- **A.** Type I: rejecting a true null hypothesis
- **B.** Type II: keeping a false null hypothesis
- **C.** A smaller significance level makes Type I errors more likely
- **D.** The power of a test is 1 − β

Options:

- (A) A and B only
- (B) B, C and D only
- (C) B only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

A smaller α makes Type I errors **rarer**, but Type II errors more likely.

</details>
