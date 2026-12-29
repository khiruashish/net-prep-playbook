# Fuzzy sets and genetic algorithms

[Back to Unit 10](../10-artificial-intelligence.md)

**Syllabus covered:** fuzziness; membership functions; fuzzification and defuzzification; operations; fuzzy functions and linguistic variables; relations; rules and inference; control and rule-based systems; genetic algorithms: encoding, operators, fitness, cycle and problem solving.

## The idea of fuzziness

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

## Operations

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

## Linguistic variables

A variable whose values are words: Temperature ∈ {cold, warm, hot}. **Hedges** change them:

| Hedge | Rule | 0.8 becomes |
|---|---|---|
| Very (*concentration*) | μ² | 0.64 |
| More or less (*dilation*) | √μ | 0.89 |
| Not | 1 − μ | 0.2 |

"Very tall" is *smaller or equal* to "tall".

**Extension principle:** a normal function works on fuzzy sets. If several inputs give the same output, take the **max**. For f(x) = x² and A = {0.3/−1, 0.8/1, 0.5/2}: **{0.8/1, 0.5/4}**.

## Fuzzy relations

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

## Fuzzy control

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

## Genetic algorithms

**Start here.** Nature improves animals by selection, mixing and small changes. A genetic algorithm treats *solutions* like animals. It helps when the space is very large and there is no formula.

```mermaid
flowchart TD
  A[Random population] --> B[Measure fitness] --> C{Good enough?}
  C -->|Yes| Z[Best solution]
  C -->|No| D[Select parents] --> E[Crossover] --> F[Mutation] --> G[New generation] --> B
```

| Nature | Algorithm |
|---|---|
| Chromosome | One solution |
| Gene, allele | A part, its value |
| Genotype, phenotype | Code, decoded solution |
| Fitness | How good it is |

### Encoding

| Encoding | Example | Use |
|---|---|---|
| Binary | 10110 | Knapsack: take or leave |
| Permutation | 3 1 4 2 | Travelling salesman |
| Value | 1.2, 0.7 | Weights of a neural network |
| Tree | (+ x 3) | Genetic *programming* |

### Operators

**Selection.** Roulette wheel: the chance is fitness ÷ total. For fitness 10, 20, 30, 40 the chances are 10%, 20%, 30%, **40%**. *Tournament:* pick k, take the best. *Rank:* chance by position, which avoids one giant winner. **Elitism:** the best are copied unchanged.

**Crossover** (usual rate 0.6 to 0.9):

| Kind | Parents 11001 and 01010 | Children |
|---|---|---|
| One point, after 3 | 110\|01, 010\|10 | 11010, 01001 |
| Two point, after 1 and 3 | 1\|10\|01, 0\|10\|10 | 11001, 01010 (equal middle here) |
| Uniform | A coin for each bit | – |

For permutations use *order* or *partially mapped* crossover, or a city may appear twice.

**Mutation** (small, 0.001 to 0.05): flip a bit, or swap two cities. It brings back lost variety.

**Exploration and exploitation:** crossover and selection use what is known; mutation tries the new. Too little variety causes *premature convergence*.

**Worked example.** Maximise x² for x from 0 to 31, with 5 bits. Parents 01101 (13) and 11000 (24), crossover after 4 bits: 0110|1 and 1100|0 → 01100 (12) and **11001 (25)**. Fitness 625 is better than either parent (169, 576).

**Schema theorem** (Holland): short, low-order patterns with above-average fitness grow in number. The schema 1\*\*0\* has order **2** and defining length **3**, and covers 2³ = 8 strings.

**Genetic algorithms and other methods:** they use many points at once, only the fitness (no derivative) and chance. They do **not** promise the best answer.

## Check yourself

1. μ(tall) = 0.5. What is μ(very tall)?
2. A = 0.6, B = 0.9. Find μ of (A and not B).
3. What are the order and defining length of 1\*0\*\*1?
4. Why is one-point crossover bad for the travelling salesman?

<details>
<summary>Show answers</summary>

1. **0.25**.
2. **0.1**. min(0.6, 0.1).
3. **3 and 5**.
4. Children may visit a city **twice** and miss another.

</details>
