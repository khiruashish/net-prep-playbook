# Fuzzy sets

[Unit 10: Artificial Intelligence](../10-artificial-intelligence.md)

*Truth in between, like “fairly tall”: membership, operations, fuzzy rules, defuzzification*

**Exam weight:** 11 questions in 7 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

Is 25 °C warm? Partly. Is a man of 175 cm tall? A little. Ordinary logic knows only yes and no; fuzzy logic allows "0.6 yes".

### Words you need first

| Word | Meaning |
|---|---|
| **Crisp** | with a sharp border |
| **Membership** | degree of belonging, 0 to 1 |
| **Linguistic variable** | a variable with words as values |
| **Fuzzify** | number to words |
| **Defuzzify** | words to number |

### The whole picture

```mermaid
flowchart LR
N0["Measured number"]
N1["Fuzzification"]
N2["Rules"]
N3["Inference"]
N4["Defuzzification"]
N5["Control number"]
N0 --> N1
N1 --> N2
N2 --> N3
N3 --> N4
N4 --> N5
```

### Notion of fuzziness

Things can belong partly to a group.

**Advantages**

- Fits human words

**Disadvantages and limits**

- The borders are a matter of opinion

> **Common mistake:** Fuzzy is not probability. "0.7 full" describes a glass that you can see. "70% chance" is about something you do not know.

### Membership functions

A curve that tells the degree: triangle, trapezium, bell.

**Example:** "Warm" as triangle (15, 25, 35): 20 °C has degree 0.5.

**Where it is used**

- Turning expert words such as "warm" into numbers

### Fuzzification and defuzzification

First turn a number into degrees; at the end turn the fuzzy result into one number, usually by the centre of gravity.

**Disadvantages and limits**

- Defuzzifying throws away some information

### Operations on fuzzy sets

Union: maximum. Intersection: minimum. Complement: 1 − degree.

**Example:** Degrees 0.3 and 0.8: or 0.8, and 0.3, not 0.7 and 0.2.

**Where it is used**

- Joining conditions in rules

> **Common mistake:** A or not A need not be 1.

### Fuzzy functions and linguistic variables

A variable whose values are words: speed = slow, medium, fast. "Very" makes sharper (square) and "more or less" makes wider (root).

**Advantages**

- Rules read like normal speech

### Fuzzy relations: the basics

"x is much larger than y" with a degree for each pair. Relations are joined by max-min.

**Where it is used**

- Similarity of customers, matching patterns

### Fuzzy rules and inference

IF it is hot AND humid THEN fan is fast. Mamdani: the result is a fuzzy set. Sugeno: a number or formula.

**Advantages**

- **Mamdani:** easy to understand
- **Sugeno:** quick to calculate

**Disadvantages and limits**

- Many inputs need very many rules

### Fuzzy control and rule-based systems

Four parts: fuzzifier, rule base, inference, defuzzifier.

**Advantages**

- No exact mathematical model needed
- Smooth control

**Disadvantages and limits**

- Rules must be found by trial
- Hard to prove correct

**Where it is used**

- Washing machines, air conditioners, trains, cameras

## Learn

### The basics

In ordinary sets, you are in or out. Life is softer: is 5′9″ tall? **Fuzzy sets** give a **membership** between 0 and 1. A person may be "tall" to the degree 0.7.

```mermaid
flowchart LR
  X["Crisp input"] --> F["Fuzzify"]
  F --> R["Rules"]
  R --> D["Defuzzify"]
  D --> Y["Crisp output"]
```

**It is not probability.** A 0.7 membership says how well the word fits, not how likely it is.

**Operations** (Zadeh):

- **Union (OR):** take the larger.
- **Intersection (AND):** take the smaller.
- **Complement (NOT):** 1 − value.

**Worked example.** A = {0.2/x, 0.7/y}, B = {0.5/x, 0.4/y}. A ∪ B = {0.5/x, 0.7/y}. A ∩ B = {0.2/x, 0.4/y}. A′ = {0.8/x, 0.3/y}.

Here A ∪ A′ is not everything: 0.7 OR 0.3 is 0.7, not 1. The "in or out" law fails.

**Words to know:**

- **Support:** items with membership above 0. **Core:** membership exactly 1. **Height:** the largest membership; if it is 1, the set is **normal**.
- **α-cut:** items with membership at least α. A **strong** α-cut needs more than α.

**Worked example.** C = {0.1/a, 0.5/b, 0.8/c, 1/d}. The 0.5-cut is {b, c, d}. The strong 0.5-cut is {c, d}.

**Hedges:** "very" squares the value (0.8 becomes 0.64). "Somewhat" takes the square root.

**Membership shapes:** triangle, trapezium, bell.

**Fuzzy system, as in a washing machine or AC:** **fuzzify** (28° is 0.6 warm) → **apply rules** (IF warm THEN fan medium) → combine → **defuzzify** to one number. Common method: **centroid** (centre of the area); also mean of maxima.

**Mamdani** has fuzzy outputs; **Sugeno** has formula outputs.

**Fuzzy relation composition (max-min):** for each path take the smaller, then choose the largest.

**Exam tip.** De Morgan's laws still hold for fuzzy sets. A ∩ A′ = ∅ does not.

**Quick check.** Membership of "tall" is 0.6. What is "very tall"?

<details>
<summary>Show the answer</summary>

0.36.

</details>

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q39.

### Membership functions, worked

**Triangle (a, b, c):** 0 at a, rises to 1 at b, falls to 0 at c.

**Worked example.** "Warm" = triangle (20, 25, 30). At 22: (22 − 20)/(25 − 20) = 0.4. At 28: (30 − 28)/(30 − 25) = 0.4.

**Trapezium (a, b, c, d):** flat top from b to c. **Gaussian** and **bell:** smooth curves.

### Crossover point, λ-cuts and more pairs

- **Core:** membership 1. **Support:** more than 0. **Crossover point:** exactly **0.5**.
- **λ-cut of a relation:** put 1 where the value is at least λ, otherwise 0. The cut of a union is the union of the cuts; the same for intersection. For the **complement** it fails, except at λ = 0.5.

| Operation | Formula |
|---|---|
| Bounded sum | min(1, a + b) |
| Bounded difference | max(0, a − b) |
| Algebraic sum | a + b − ab |
| Algebraic product | ab |

**A less common dual pair:** AND = ab/(a + b − ab), OR = (a + b − 2ab)/(1 − ab).

**Rule models:** Mamdani (the answer is a fuzzy set), Takagi-Sugeno-Kang (a formula), Kosko's standard additive model. The last two are called **additive** rule models, because they add up the results of the rules.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q61, Q62; [December 2023](../../previous-papers/2023.md?id=december-2023) Q38; [June 2025](../../previous-papers/2025.md?id=june-2025) Q60, Q74.

### More operations

A(x) = 0.6, B(x) = 0.3.

| Operation | Rule | Result |
|---|---|---|
| Algebraic product | ab | 0.18 |
| Algebraic sum | a + b − ab | 0.72 |
| Bounded sum | min(1, a + b) | 0.9 |
| Bounded difference (one form) | max(0, a − b) | 0.3 |
| Cardinality of {0.2, 0.7, 1} | Sum | 1.9 |

An AND rule is a **t-norm** (min, product). An OR rule is a **t-conorm** (max, algebraic sum).

**Asked in:** [June 2025](../../previous-papers/2025.md?id=june-2025) Q60.

### Pairs of fuzzy operations

A t-norm (AND) and a t-conorm (OR, also called s-norm) form a **dual pair** if De Morgan links them: S(a, b) = 1 − T(1 − a, 1 − b).

| AND | OR |
|---|---|
| min(a, b) | max(a, b) |
| ab | a + b − ab |
| max(0, a + b − 1) | min(1, a + b) |

**α-cuts shrink:** if α₁ &lt; α₂, the α₂-cut lies inside the α₁-cut.

**Parts of a fuzzy system:** fuzzifier, rule base, inference engine, defuzzifier.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q94, Q95; [June 2023](../../previous-papers/2023.md?id=june-2023) Q28.

### Linguistic variables and hedges

A **linguistic variable** takes words as values: temperature = {cold, warm, hot}. Each word is a fuzzy set.

| Hedge | Does | On 0.49 |
|---|---|---|
| Very (concentration) | Square | 0.24 |
| Somewhat (dilation) | Square root | 0.7 |
| Not | 1 − x | 0.51 |

**Fuzzy function / extension principle:** if y = x² and "about 2" is {0.5/1, 1/2, 0.5/3}, then y is {0.5/1, 1/4, 0.5/9}. The memberships travel along; if two x give the same y, take the larger.

### Fuzzy relations and composition, worked

R links people to skills, S links skills to jobs.

| R | s1 | s2 | | S | j1 |
|---|---|---|---|---|---|
| **p1** | 0.7 | 0.5 | | **s1** | 0.9 |
| **p2** | 0.8 | 0.4 | | **s2** | 0.6 |

**Max-min:** p1 to j1 = max(min(0.7, 0.9), min(0.5, 0.6)) = max(0.7, 0.5) = **0.7**. p2 to j1 = max(0.8, 0.4) = **0.8**.

**Max-product:** p1 = max(0.63, 0.30) = 0.63.

A fuzzy relation can be reflexive (diagonal all 1), symmetric and max-min transitive. All three make a **fuzzy equivalence (similarity)** relation.

**Asked in:** [June 2025](../../previous-papers/2025.md?id=june-2025) Q74.

### Composition with larger relations, worked

R (2 × 2) has rows (0.6, 0.3) and (0.2, 0.9). S (2 × 3) has rows (1, 0.5, 0.3) and (0.8, 0.4, 0.7).

- Row 1: max(min(0.6, 1), min(0.3, 0.8)) = 0.6; max(0.5, 0.3) = 0.5; max(0.3, 0.3) = 0.3
- Row 2: max(0.2, 0.8) = 0.8; max(0.2, 0.4) = 0.4; max(0.2, 0.7) = 0.7

Result: (0.6, 0.5, 0.3) and (0.8, 0.4, 0.7).

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q71.

### Fuzzy control: a fan, worked

Temperature 28. "Warm" = 0.4 and "hot" = triangle (25, 35, 45) gives 0.3.

- Rule 1: IF warm THEN fan medium (speed 50): strength 0.4.
- Rule 2: IF hot THEN fan fast (speed 90): strength 0.3.

**Weighted average (Sugeno style):** (0.4 × 50 + 0.3 × 90)/(0.4 + 0.3) = 47/0.7 ≈ **67**.

```mermaid
flowchart LR
  I[28 degrees] --> F[Fuzzify] --> R[Rules] --> C[Combine] --> D[Defuzzify] --> O[Speed 67]
```

### Defuzzification methods

| Method | Idea |
|---|---|
| Centroid | Centre of the area; the most common |
| Bisector | Line that halves the area |
| Mean of maxima | Middle of the highest part |
| Smallest or largest of maxima | One end of the highest part |
| Weighted average | For symmetrical outputs |
| Max-membership | The single peak |

**Worked example.** Outputs 10, 20, 30 with memberships 0.2, 0.8, 0.5. Centroid = (2 + 16 + 15)/1.5 = **22**. Max-membership = 20.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q96.

## Examples

Try each one on paper first, then tap **Show the working**. 40 examples in 2 sets. They are original, not from past papers.

### 20 examples: Fuzzy set operations

0.7/a means that a belongs to the set with degree 0.7.

**1.** A = {0.7/a, 0.5/b, 0.7/c, 0.5/d} and B = {0.9/a, 0.5/b, 0.8/c, 0.9/d}. Find A ∪ B.

<details><summary>Show the working</summary>

- For each item take: larger.
- **{0.9/a, 0.5/b, 0.8/c, 0.9/d}**

</details>

**2.** A = {0.1/a, 0.4/b, 1/c, 0.4/d} and B = {0.4/a, 0.3/b, 0/c, 0.6/d}. Find the bounded sum.

<details><summary>Show the working</summary>

- For each item take: smaller of 1 and a + b.
- **{0.5/a, 0.7/b, 1/c, 1/d}**

</details>

**3.** A = {0.2/a, 0.1/b, 0.4/c, 0.2/d}. Find A′.

<details><summary>Show the working</summary>

- For each item take: 1 − value.
- **{0.8/a, 0.9/b, 0.6/c, 0.8/d}**

</details>

**4.** A = {0.4/a, 0.1/b, 0.9/c, 0.2/d} and B = {0.9/a, 0.1/b, 0.5/c, 0.1/d}. Find the algebraic sum.

<details><summary>Show the working</summary>

- For each item take: a + b − ab.
- **{0.94/a, 0.19/b, 0.95/c, 0.28/d}**

</details>

**5.** A = {0.4/a, 0.7/b, 0.1/c, 0.1/d}. Find A′.

<details><summary>Show the working</summary>

- For each item take: 1 − value.
- **{0.6/a, 0.3/b, 0.9/c, 0.9/d}**

</details>

**6.** A = {0.4/a, 0.1/b, 0.6/c, 0.7/d} and B = {0.7/a, 0.4/b, 0.6/c, 0.9/d}. Find A ∪ B.

<details><summary>Show the working</summary>

- For each item take: larger.
- **{0.7/a, 0.4/b, 0.6/c, 0.9/d}**

</details>

**7.** A = {0.9/a, 0.6/b, 0.6/c, 0.6/d} and B = {0.8/a, 0.2/b, 0.7/c, 0.4/d}. Find A ∩ B′.

<details><summary>Show the working</summary>

- For each item take: smaller of A and 1 − B.
- **{0.2/a, 0.6/b, 0.3/c, 0.6/d}**

</details>

**8.** A = {0.9/a, 0.6/b, 0.6/c, 0.4/d} and B = {0.6/a, 0.7/b, 0.5/c, 0.8/d}. Find A ∪ B.

<details><summary>Show the working</summary>

- For each item take: larger.
- **{0.9/a, 0.7/b, 0.6/c, 0.8/d}**

</details>

**9.** A = {0.3/a, 0.9/b, 0.3/c, 0.5/d} and B = {0.2/a, 0/b, 0.1/c, 0.2/d}. Find A ∪ B.

<details><summary>Show the working</summary>

- For each item take: larger.
- **{0.3/a, 0.9/b, 0.3/c, 0.5/d}**

</details>

**10.** A = {0/a, 1/b, 0.1/c, 0.3/d}. Find A′.

<details><summary>Show the working</summary>

- For each item take: 1 − value.
- **{1/a, 0/b, 0.9/c, 0.7/d}**

</details>

**11.** A = {1/a, 0.4/b, 0.5/c, 0.4/d} and B = {0.1/a, 0.7/b, 1/c, 0.8/d}. Find the bounded sum.

<details><summary>Show the working</summary>

- For each item take: smaller of 1 and a + b.
- **{1/a, 1/b, 1/c, 1/d}**

</details>

**12.** A = {0.1/a, 1/b, 1/c, 0.2/d} and B = {0.1/a, 0.8/b, 0.1/c, 0/d}. Find the bounded sum.

<details><summary>Show the working</summary>

- For each item take: smaller of 1 and a + b.
- **{0.2/a, 1/b, 1/c, 0.2/d}**

</details>

**13.** A = {0.4/a, 0/b, 1/c, 0.1/d} and B = {0.2/a, 0.7/b, 0.9/c, 1/d}. Find the bounded sum.

<details><summary>Show the working</summary>

- For each item take: smaller of 1 and a + b.
- **{0.6/a, 0.7/b, 1/c, 1/d}**

</details>

**14.** A = {0.6/a, 0.9/b, 0.4/c, 1/d} and B = {0.3/a, 0.8/b, 0.2/c, 1/d}. Find A ∩ B.

<details><summary>Show the working</summary>

- For each item take: smaller.
- **{0.3/a, 0.8/b, 0.2/c, 1/d}**

</details>

**15.** A = {0.7/a, 0.1/b, 0/c, 0.6/d} and B = {0.2/a, 0.8/b, 0.9/c, 0.5/d}. Find A ∪ B.

<details><summary>Show the working</summary>

- For each item take: larger.
- **{0.7/a, 0.8/b, 0.9/c, 0.6/d}**

</details>

**16.** A = {0.5/a, 0.9/b, 0.4/c, 0.7/d} and B = {0.9/a, 0.2/b, 0.3/c, 0.5/d}. Find the algebraic product AB.

<details><summary>Show the working</summary>

- For each item take: product.
- **{0.45/a, 0.18/b, 0.12/c, 0.35/d}**

</details>

**17.** A = {0.6/a, 0/b, 0.1/c, 0.2/d} and B = {0.4/a, 0/b, 0.3/c, 0.5/d}. Find A ∩ B′.

<details><summary>Show the working</summary>

- For each item take: smaller of A and 1 − B.
- **{0.6/a, 0/b, 0.1/c, 0.2/d}**

</details>

**18.** A = {0.9/a, 0.5/b, 0.1/c, 0.9/d} and B = {0.6/a, 0.9/b, 1/c, 0.4/d}. Find the bounded difference.

<details><summary>Show the working</summary>

- For each item take: larger of 0 and a − b.
- **{0.3/a, 0/b, 0/c, 0.5/d}**

</details>

**19.** A = {0.6/a, 0.2/b, 0.5/c, 0.1/d} and B = {0.6/a, 0/b, 0.6/c, 0.9/d}. Find the algebraic sum.

<details><summary>Show the working</summary>

- For each item take: a + b − ab.
- **{0.84/a, 0.2/b, 0.8/c, 0.91/d}**

</details>

**20.** A = {0.7/a, 0.9/b, 0.3/c, 0.9/d} and B = {0.2/a, 1/b, 0.8/c, 0.8/d}. Find the bounded sum.

<details><summary>Show the working</summary>

- For each item take: smaller of 1 and a + b.
- **{0.9/a, 1/b, 1/c, 1/d}**

</details>

### 20 examples: λ-cuts, support and membership

A cut changes a fuzzy set into an ordinary set.

**1.** A triangle membership function has corners 5, 30, 35. Find the degree of 12.

<details><summary>Show the working</summary>

- 12 is on the rising side: (12 − 5) ÷ (30 − 5)
- **0.28**

</details>

**2.** A = {0.8/a, 0.4/b, 1/c, 0.9/d, 0.8/e}. Find the λ-cut and the strong λ-cut for λ = 0.3.

<details><summary>Show the working</summary>

- λ-cut, degree ≥ 0.3: **{a, b, c, d, e}**
- Strong cut, degree > 0.3: **{a, b, c, d, e}**

</details>

**3.** A triangle membership function has corners 20, 50, 55. Find the degree of 44.

<details><summary>Show the working</summary>

- 44 is on the rising side: (44 − 20) ÷ (50 − 20)
- **0.8**

</details>

**4.** A triangle membership function has corners 20, 45, 50. Find the degree of 36.

<details><summary>Show the working</summary>

- 36 is on the rising side: (36 − 20) ÷ (45 − 20)
- **0.64**

</details>

**5.** A = {0.6/a, 1/b, 0.1/c, 0.2/d, 0.7/e}. Find the λ-cut and the strong λ-cut for λ = 0.4.

<details><summary>Show the working</summary>

- λ-cut, degree ≥ 0.4: **{a, b, e}**
- Strong cut, degree > 0.4: **{a, b, e}**

</details>

**6.** A triangle membership function has corners 20, 25, 30. Find the degree of 30.

<details><summary>Show the working</summary>

- 30 is on the falling side: (30 − 30) ÷ (30 − 25)
- **0**

</details>

**7.** A = {0.4/a, 0.5/b, 0.3/c, 0.1/d, 0.7/e}. Find the λ-cut and the strong λ-cut for λ = 0.4.

<details><summary>Show the working</summary>

- λ-cut, degree ≥ 0.4: **{a, b, e}**
- Strong cut, degree > 0.4: **{b, e}**

</details>

**8.** A = {0.6/a, 1/b, 1/c, 0.2/d, 0.9/e}. Find the λ-cut and the strong λ-cut for λ = 0.7.

<details><summary>Show the working</summary>

- λ-cut, degree ≥ 0.7: **{b, c, e}**
- Strong cut, degree > 0.7: **{b, c, e}**

</details>

**9.** A = {0.3/a, 1/b, 0.2/c, 0.2/d, 0.7/e}. Find the λ-cut and the strong λ-cut for λ = 0.4.

<details><summary>Show the working</summary>

- λ-cut, degree ≥ 0.4: **{b, e}**
- Strong cut, degree > 0.4: **{b, e}**

</details>

**10.** A = {0.4/a, 1/b, 0.3/c, 1/d, 0.9/e}. Find the λ-cut and the strong λ-cut for λ = 0.7.

<details><summary>Show the working</summary>

- λ-cut, degree ≥ 0.7: **{b, d, e}**
- Strong cut, degree > 0.7: **{b, d, e}**

</details>

**11.** A = {1/a, 0.4/b, 0.6/c, 0.6/d, 0.9/e}. Find the λ-cut and the strong λ-cut for λ = 0.6.

<details><summary>Show the working</summary>

- λ-cut, degree ≥ 0.6: **{a, c, d, e}**
- Strong cut, degree > 0.6: **{a, e}**

</details>

**12.** A triangle membership function has corners 0, 5, 40. Find the degree of 22.

<details><summary>Show the working</summary>

- 22 is on the falling side: (40 − 22) ÷ (40 − 5)
- **0.51**

</details>

**13.** A triangle membership function has corners 15, 35, 55. Find the degree of 31.

<details><summary>Show the working</summary>

- 31 is on the rising side: (31 − 15) ÷ (35 − 15)
- **0.8**

</details>

**14.** A triangle membership function has corners 0, 5, 55. Find the degree of 53.

<details><summary>Show the working</summary>

- 53 is on the falling side: (55 − 53) ÷ (55 − 5)
- **0.04**

</details>

**15.** A = {0.5/a, 0.2/b, 0.9/c, 0.6/d, 0.6/e}. Find the support, core and height, and say if A is normal.

<details><summary>Show the working</summary>

- Support (degree above 0): **{a, b, c, d, e}**
- Core (degree 1): **∅**
- Height = largest degree = **0.9**
- **Not normal**, because the height is below 1

</details>

**16.** A = {0.7/a, 0.7/b, 1/c, 0.5/d, 0.6/e}. Find the support, core and height, and say if A is normal.

<details><summary>Show the working</summary>

- Support (degree above 0): **{a, b, c, d, e}**
- Core (degree 1): **{c}**
- Height = largest degree = **1**
- **Normal**, because the height is 1

</details>

**17.** A = {0.8/a, 1/b, 0.4/c, 0.8/d, 0.8/e}. Find the support, core and height, and say if A is normal.

<details><summary>Show the working</summary>

- Support (degree above 0): **{a, b, c, d, e}**
- Core (degree 1): **{b}**
- Height = largest degree = **1**
- **Normal**, because the height is 1

</details>

**18.** A = {0.2/a, 0.5/b, 0.1/c, 0.7/d, 1/e}. Find the λ-cut and the strong λ-cut for λ = 0.7.

<details><summary>Show the working</summary>

- λ-cut, degree ≥ 0.7: **{d, e}**
- Strong cut, degree > 0.7: **{e}**

</details>

**19.** A triangle membership function has corners 0, 20, 30. Find the degree of 25.

<details><summary>Show the working</summary>

- 25 is on the falling side: (30 − 25) ÷ (30 − 20)
- **0.5**

</details>

**20.** A triangle membership function has corners 0, 5, 25. Find the degree of 22.

<details><summary>Show the working</summary>

- 22 is on the falling side: (25 − 22) ÷ (25 − 5)
- **0.15**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### The idea of fuzziness

**Start here.** Is a person of 179 cm tall, if the limit is 180? In ordinary sets, no. In a fuzzy set, he is tall to the degree 0.9 or so. *Membership* runs from 0 to 1.

**Fuzzy is not probability.** "0.9 full" describes a glass that you see. "90% chance to be full" describes a glass that you have not seen.

![Triangular and trapezoidal membership functions for cold, warm and hot](../../assets/diagrams/fuzzy-membership.svg)

At 22 °C: cold 0.3, warm 0.4 and hot 0.

| Term for a fuzzy set A | Meaning |
|---|---|
| Support | Members with degree > 0 |
| Core | Degree = 1 |
| **α-cut** | Degree ≥ α |
| Height | Greatest degree; *normal* if it is 1 |
| Crossover point | Degree = 0.5 |

*Example.* A = {0.2/a, 0.7/b, 1/c, 0.5/d}. Its 0.5-cut is **{b, c, d}**. Its scalar cardinality is **2.4**.

### Operations

| Operation | Rule | A = 0.7, B = 0.4 |
|---|---|---|
| Union | max | 0.7 |
| Intersection | min | 0.4 |
| Complement | 1 − μ | 0.3 for A |
| Algebraic product | ab | 0.28 |
| Algebraic sum | a + b − ab | 0.82 |
| Bounded sum | min(1, a + b) | 1 |
| Bounded difference | max(0, a − b) | 0.3 |

**What breaks:** A ∪ A′ = X and A ∩ A′ = ∅ are **not true** for fuzzy sets. De Morgan's, distributive and associative laws stay true.

Intersections in general are *t-norms*; unions are *s-norms*.

### Linguistic variables

A variable whose values are words: Temperature ∈ {cold, warm, hot}. **Hedges** change them:

| Hedge | Rule | 0.8 becomes |
|---|---|---|
| Very (*concentration*) | μ² | 0.64 |
| More or less (*dilation*) | √μ | 0.89 |
| Not | 1 − μ | 0.2 |

"Very tall" is *smaller or equal* to "tall".

**Extension principle:** a normal function works on fuzzy sets. If several inputs give the same output, take the **max**. For f(x) = x² and A = {0.3/−1, 0.8/1, 0.5/2}: **{0.8/1, 0.5/4}**.

### Fuzzy relations

**Product** A × B: μ(x, y) = min(μ_A(x), μ_B(y)).

**Max-min composition** joins two relations like a matrix product, with min in place of × and max in place of +.

| R | y₁ | y₂ | | S | z₁ | z₂ | z₃ |
|---|---|---|---|---|---|---|---|
| x₁ | 0.7 | 0.5 | | y₁ | 0.9 | 0.6 | 0.2 |
| x₂ | 0.8 | 0.4 | | y₂ | 0.1 | 0.7 | 0.5 |

T(x₁, z₁) = max(min(0.7, 0.9), min(0.5, 0.1)) = max(0.7, 0.1) = **0.7**.

| R ∘ S | z₁ | z₂ | z₃ |
|---|---|---|---|
| x₁ | 0.7 | 0.6 | 0.5 |
| x₂ | 0.8 | 0.6 | 0.4 |

### Fuzzy control

```mermaid
flowchart LR
  X[Exact input: 22 °C] --> F[Fuzzifier] --> I[Inference engine] --> D[Defuzzifier] --> Y[Exact output: fan speed]
  R[(Rules)] --> I
```

**Rules:** IF cold THEN slow. IF warm THEN medium.

1. **Fuzzify:** cold 0.3, warm 0.4.
2. **Fire the rules:** AND = min. "Slow" is cut at 0.3 and "medium" at 0.4.
3. **Join** the outputs by max.
4. **Defuzzify** to one number.

| Defuzzification | Idea |
|---|---|
| **Centroid** | Centre of gravity; most used |
| Bisector | Divides the area in two |
| Mean of maxima | Middle of the highest part |
| Weighted average | Σ(weight × centre)/Σ weight |

*Weighted average:* slow is centred at 20 and medium at 50: (0.3 × 20 + 0.4 × 50)/0.7 = **37.1**.

| | Mamdani | Sugeno |
|---|---|---|
| Result of a rule | Fuzzy set | A formula or constant |
| Strength | Easy to understand | Fast, good for tuning |

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. μ(tall) = 0.5. What is μ(very tall)?
2. A = 0.6, B = 0.9. Find μ of (A and not B).

<details>
<summary>Show answers</summary>

1. **0.25**.
2. **0.1**. min(0.6, 0.1).

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Union and complement.* x has the membership 0.4 in A and 0.7 in B. What is its membership in (A ∪ B)′ with the standard operations?

- (A) 0.4
- (B) 0.6
- (C) 0.3
- (D) 0.7

<details><summary>Show answer</summary>

**(C)** 0.3

max(0.4, 0.7) = 0.7, and 1 − 0.7 = 0.3.

</details>

**Q2.** *Triangle.* A triangular membership function has the corners 10, 20 and 40. What is the membership of 25?

- (A) 0.75
- (B) 0.80
- (C) 0.25
- (D) 0.50

<details><summary>Show answer</summary>

**(A)** 0.75

On the falling side: (40 − 25)/(40 − 20) = 15/20.

</details>

**Q3.** *Fuzzy controller.* Put the steps in order.

- **A.** Turn the result into one number
- **B.** Use the IF–THEN rules
- **C.** Turn numbers into fuzzy values
- **D.** Join the results of the rules

Options:

- (A) B, A, D, C
- (B) C, D, A, B
- (C) C, A, B, D
- (D) C, B, D, A

<details><summary>Show answer</summary>

**(D)** C, B, D, A

The first step is fuzzification and the last one defuzzification.

</details>

**Q4.** *Fuzzy sets.* Which are true?

- **A.** The membership can be any number from 0 to 1
- **B.** A ∩ A′ is always empty
- **C.** Classic sets are a special case
- **D.** "Very" can be modelled by squaring the membership

Options:

- (A) A, B and D only
- (B) D only
- (C) A, C and D only
- (D) A and C only

<details><summary>Show answer</summary>

**(C)** A, C and D only

With membership 0.5, x belongs to A and to A′ to the degree 0.5.

</details>

**Q5.** *Membership function.* A triangular fuzzy set is given by (20, 30, 50). The membership of 44 is

- (A) 0.8
- (B) 0.7
- (C) 0.6
- (D) 0.3

<details><summary>Show answer</summary>

**(D)** 44 is on the falling side: (50 − 44)/(50 − 30) = 6/20 = 0.3.

</details>

**Q6.** *Fuzzy implication.* With the Lukasiewicz implication, a = 0.8 and b = 0.5 give a → b equal to

- (A) 0.7
- (B) 0.4
- (C) 0.5
- (D) 1.0

<details><summary>Show answer</summary>

**(A)** min(1, 1 − a + b) = min(1, 0.7) = 0.7. Mamdani's min would give 0.5.

</details>

**Q7.** *Defuzzification.* Two rules give crisp outputs 20 with strength 0.25 and 40 with strength 0.75. The weighted-average output is

- (A) 30
- (B) 40
- (C) 25
- (D) 35

<details><summary>Show answer</summary>

**(D)** (20 × 0.25 + 40 × 0.75)/(0.25 + 0.75) = 5 + 30 = 35.

</details>

## Past papers

10 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 60, 74 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 38 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 28 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 39 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 61, 62 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 94, 95, 96 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q71: Max-min composition of two fuzzy relations.
