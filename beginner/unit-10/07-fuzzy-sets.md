# Fuzzy sets

[Back to Unit 10 lessons](../unit-10.md) · [Detailed notes for this unit](../../paper-2/10-artificial-intelligence.md)

*Truth in between, like “fairly tall”: membership, operations, fuzzy rules, defuzzification*

**In this lesson:** the basics; Membership functions, worked; More operations; Linguistic variables and hedges; Fuzzy relations and composition, worked; Fuzzy control: a fan, worked; Defuzzification methods; Composition with larger relations, worked; Pairs of fuzzy operations; Crossover point, λ-cuts and more pairs.

**Exam weight:** 11 questions in 7 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

In ordinary sets, you are in or out. Life is softer: is 5′9″ tall? **Fuzzy sets** give a **membership** between 0 and 1. A person may be "tall" to the degree 0.7.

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

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q39.

## Membership functions, worked

**Triangle (a, b, c):** 0 at a, rises to 1 at b, falls to 0 at c.

**Worked example.** "Warm" = triangle (20, 25, 30). At 22: (22 − 20)/(25 − 20) = 0.4. At 28: (30 − 28)/(30 − 25) = 0.4.

**Trapezium (a, b, c, d):** flat top from b to c. **Gaussian** and **bell:** smooth curves.

## More operations

A(x) = 0.6, B(x) = 0.3.

| Operation | Rule | Result |
|---|---|---|
| Algebraic product | ab | 0.18 |
| Algebraic sum | a + b − ab | 0.72 |
| Bounded sum | min(1, a + b) | 0.9 |
| Bounded difference (one form) | max(0, a − b) | 0.3 |
| Cardinality of {0.2, 0.7, 1} | Sum | 1.9 |

An AND rule is a **t-norm** (min, product). An OR rule is a **t-conorm** (max, algebraic sum).

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q60.

## Linguistic variables and hedges

A **linguistic variable** takes words as values: temperature = {cold, warm, hot}. Each word is a fuzzy set.

| Hedge | Does | On 0.49 |
|---|---|---|
| Very (concentration) | Square | 0.24 |
| Somewhat (dilation) | Square root | 0.7 |
| Not | 1 − x | 0.51 |

**Fuzzy function / extension principle:** if y = x² and "about 2" is {0.5/1, 1/2, 0.5/3}, then y is {0.5/1, 1/4, 0.5/9}. The memberships travel along; if two x give the same y, take the larger.

## Fuzzy relations and composition, worked

R links people to skills, S links skills to jobs.

| R | s1 | s2 | | S | j1 |
|---|---|---|---|---|---|
| **p1** | 0.7 | 0.5 | | **s1** | 0.9 |
| **p2** | 0.8 | 0.4 | | **s2** | 0.6 |

**Max-min:** p1 to j1 = max(min(0.7, 0.9), min(0.5, 0.6)) = max(0.7, 0.5) = **0.7**. p2 to j1 = max(0.8, 0.4) = **0.8**.

**Max-product:** p1 = max(0.63, 0.30) = 0.63.

A fuzzy relation can be reflexive (diagonal all 1), symmetric and max-min transitive. All three make a **fuzzy equivalence (similarity)** relation.

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q74.

## Fuzzy control: a fan, worked

Temperature 28. "Warm" = 0.4 and "hot" = triangle (25, 35, 45) gives 0.3.

- Rule 1: IF warm THEN fan medium (speed 50): strength 0.4.
- Rule 2: IF hot THEN fan fast (speed 90): strength 0.3.

**Weighted average (Sugeno style):** (0.4 × 50 + 0.3 × 90)/(0.4 + 0.3) = 47/0.7 ≈ **67**.

```mermaid
flowchart LR
  I[28 degrees] --> F[Fuzzify] --> R[Rules] --> C[Combine] --> D[Defuzzify] --> O[Speed 67]
```

## Defuzzification methods

| Method | Idea |
|---|---|
| Centroid | Centre of the area; the most common |
| Bisector | Line that halves the area |
| Mean of maxima | Middle of the highest part |
| Smallest or largest of maxima | One end of the highest part |
| Weighted average | For symmetrical outputs |
| Max-membership | The single peak |

**Worked example.** Outputs 10, 20, 30 with memberships 0.2, 0.8, 0.5. Centroid = (2 + 16 + 15)/1.5 = **22**. Max-membership = 20.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q96.

## Composition with larger relations, worked

R (2 × 2) has rows (0.6, 0.3) and (0.2, 0.9). S (2 × 3) has rows (1, 0.5, 0.3) and (0.8, 0.4, 0.7).

- Row 1: max(min(0.6, 1), min(0.3, 0.8)) = 0.6; max(0.5, 0.3) = 0.5; max(0.3, 0.3) = 0.3
- Row 2: max(0.2, 0.8) = 0.8; max(0.2, 0.4) = 0.4; max(0.2, 0.7) = 0.7

Result: (0.6, 0.5, 0.3) and (0.8, 0.4, 0.7).

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q71.

## Pairs of fuzzy operations

A t-norm (AND) and a t-conorm (OR, also called s-norm) form a **dual pair** if De Morgan links them: S(a, b) = 1 − T(1 − a, 1 − b).

| AND | OR |
|---|---|
| min(a, b) | max(a, b) |
| ab | a + b − ab |
| max(0, a + b − 1) | min(1, a + b) |

**α-cuts shrink:** if α₁ &lt; α₂, the α₂-cut lies inside the α₁-cut.

**Parts of a fuzzy system:** fuzzifier, rule base, inference engine, defuzzifier.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q94, Q95; [June 2023](../../previous-papers/sessions/june-2023.md) Q28.

## Crossover point, λ-cuts and more pairs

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

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q61, Q62; [December 2023](../../previous-papers/sessions/december-2023.md) Q38; [June 2025](../../previous-papers/sessions/june-2025.md) Q60, Q74.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q71: Max-min composition of two fuzzy relations.

---

[Previous: Multi-agent systems](../unit-10/06-multi-agent-systems.md) · [Next: Genetic algorithms](../unit-10/08-genetic-algorithms.md)
