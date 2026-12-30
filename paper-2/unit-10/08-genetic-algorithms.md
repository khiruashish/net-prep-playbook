# Genetic algorithms

[Unit 10: Artificial Intelligence](../10-artificial-intelligence.md)

*Improving answers as nature does: encoding, fitness, selection, crossover, mutation*

**Exam weight:** 12 questions in 7 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

A **genetic algorithm (GA)** finds good answers by copying evolution: the fitter ones survive, mix, and sometimes change a little.

```mermaid
flowchart TD
  N0["Chromosome: 0 1 1 0 1"] --> N1
  N1["Fitness: how good?"] --> N2
  N2["Selection: the better ones"] --> N3
  N3["Crossover: mix two"] --> N4
  N4["Mutation: flip a bit"] --> N0
```

**Words:** a **chromosome** is one possible answer, often a string of bits. A **gene** is one part of it. The **population** is all present answers. **Fitness** tells how good an answer is.

**Steps:** make random answers → measure the fitness → **select** parents → **crossover** → **mutation** → new generation → repeat until good enough.

**Encoding:** binary (10110), permutation (order of cities), real values, tree.

**Selection:** **roulette wheel** (chance equals share of fitness), **tournament** (best of a few picked at random), **rank**. **Elitism** keeps the best unchanged.

**Worked example.** Fitness 10, 30, 60: total 100, so the chances are 10%, 30% and 60%.

**Crossover** joins two parents:

**Worked example.** One-point after bit 3: 11011 and 00100 give 110|00 and 001|11.

Also two-point and uniform.

**Mutation** flips a bit with a small chance: 11000 → 11010. It brings in something new and avoids being stuck.

**Worked example.** Maximise x² for x from 0 to 31. Use 5 bits. 01101 is 13, fitness 169. 11000 is 24, fitness 576. The second is more likely to become a parent.

**Too little variety** leads to **premature convergence**: everyone looks alike before the best is found.

**Schema theorem (Holland):** short, low-order patterns that are better than average grow over generations. The schema 1\*0\* has **order** 2 (fixed places) and **defining length** 2 (distance from first to last fixed place).

**Genetic programming** evolves programs, shown as trees.

**Exam tip.** Crossover uses what is already there (exploitation). Mutation searches new places (exploration). Usual rates: crossover high, mutation very low.

**Quick check.** What is the order of the schema 1\*\*01?

<details>
<summary>Show the answer</summary>

3.

</details>

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q97; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q63.

### The GA cycle

```mermaid
flowchart TD
  A[Random population] --> B[Measure fitness] --> C{Good enough?}
  C -->|Yes| D[Stop]
  C -->|No| E[Select] --> F[Crossover] --> G[Mutate] --> B
```

### Encoding strategies

| Encoding | Example | Suits |
|---|---|---|
| Binary | 10110 | Yes/no choices, knapsack |
| Integer or value | 3.2, 7.1 | Numbers |
| Permutation | 4 2 1 3 | Order of cities |
| Tree | (+ x (\* 2 y)) | Programs |

**Worked example.** To cover 0 to 10 with steps of 0.01 you need 1001 values, so 10 bits (1024).

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q59; [December 2023](../../previous-papers/2023.md?id=december-2023) Q83.

### Fitness functions and limits

Fitness must be higher for better answers and quick to compute. For "least cost" use 1/(1 + cost). For broken limits, take away points (**penalty**).

**Worked example.** Knapsack, capacity 10: a string that weighs 12 may get fitness 0 or a value minus a penalty.

**Scaling** stops one very good string from taking over too soon.

### Choosing parents, and when to stop

**Roulette wheel:** the chance is your fitness ÷ the total. Example: Fitness 9, 16, 25: total 50: 18%, 32%, 50%.

**Other ways:** tournament (best of a small random group), rank, Boltzmann, truncation.

| Stop when | Meaning |
|---|---|
| Best individual | One is good enough |
| Worst individual | Even the weakest is good enough |
| Sum of fitness | The whole group is good enough |
| Median fitness | At least half are good enough |

**Order:** first population → fitness → choose parents → crossover → mutation → new generation.

**Order of a schema:** the number of fixed places. Example: 1∗∗0∗1 has order 3 and length 5.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q64, Q65; [December 2023](../../previous-papers/2023.md?id=december-2023) Q39; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q26; [June 2025](../../previous-papers/2025.md?id=june-2025) Q16, Q40, Q47.

### Genetic operators in detail

- **One-point, two-point, uniform crossover** for bits.
- **For orders:** ordinary crossover may repeat a city. **PMX**, **order crossover (OX)** and **cycle crossover** keep each city once.
- **Mutation:** bit flip; for orders, **swap** two places or **reverse** a part.
- **Inversion:** turn a part round.

**Selection:** roulette wheel, rank, tournament, **stochastic universal sampling**, steady state, elitism.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q41.

### One full generation, worked

Maximise x² for x from 0 to 31.

| | String | x | Fitness | Share | Expected copies |
|---|---|---|---|---|---|
| 1 | 01101 | 13 | 169 | 14% | 0.58 |
| 2 | 11000 | 24 | 576 | 49% | 1.97 |
| 3 | 01000 | 8 | 64 | 5% | 0.22 |
| 4 | 10011 | 19 | 361 | 31% | 1.23 |

Total 1170, average 292.5. String 3 will probably vanish and string 2 be copied twice.

Cross 0110∣1 with 1100∣0: 01100 (12) and 11001 (25). Cross 11∣000 with 10∣011: 11011 (27) and 10000 (16). New fitness: 144, 625, 729, 256. The average is now **438.5**, up from 292.5, and the best is 729.

### Schema theorem, worked

A schema is a pattern with \* for "anything". 1\*\*0 stands for 2² = 4 strings. A string of length 5 belongs to 2⁵ = 32 schemas. There are 3⁵ = 243 schemas in all.

**Worked example.** Schema \*1\*\*0 (length 5): order 2, defining length 5 − 2 = 3. The chance that one-point crossover breaks it is at most p_c × 3/4.

**Building block idea:** short good pieces join into longer good ones.

### Problems solved with GA

Timetables, routes (travelling salesman), aircraft parts, choosing features, training networks. **Use it when** the search space is huge and there is no exact quick method. **Do not** when a direct method exists. It does not promise the best answer.

**Relatives:** evolution strategies, genetic programming, **particle swarm** and **ant colony** optimisation.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Genetic algorithms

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

#### Encoding

| Encoding | Example | Use |
|---|---|---|
| Binary | 10110 | Knapsack: take or leave |
| Permutation | 3 1 4 2 | Travelling salesman |
| Value | 1.2, 0.7 | Weights of a neural network |
| Tree | (+ x 3) | Genetic *programming* |

#### Operators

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

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. What are the order and defining length of 1\*0\*\*1?
2. Why is one-point crossover bad for the travelling salesman?

<details>
<summary>Show answers</summary>

1. **3 and 5**.
2. Children may visit a city **twice** and miss another.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Words.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Chromosome | **I** | One part of the solution |
| **B** | Gene | **II** | All solutions of one round |
| **C** | Fitness | **III** | How good the solution is |
| **D** | Population | **IV** | One possible solution |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-III, B-I, C-IV, D-II
- (C) A-I, B-IV, C-III, D-II
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(A)** A-IV, B-I, C-III, D-II

The search works on many solutions at the same time.

</details>

**Q2.** *One-point crossover.* The parents 101100 and 010011 are cut after bit 2. What is the child that begins like the first parent?

- (A) 011100
- (B) 101111
- (C) 100100
- (D) 100011

<details><summary>Show answer</summary>

**(D)** 100011

10 from the first and 0011 from the second.

</details>

**Q3.** *Encoding.* Which encoding fits the travelling salesman problem best?

- (A) One bit
- (B) Permutation of the towns
- (C) A single real number
- (D) A tree of formulas

<details><summary>Show answer</summary>

**(B)** Permutation of the towns

Each town must occur exactly once. Special crossover keeps this property.

</details>

**Q4.** *Mutation.* Read the assertion and the reason, then choose.

- **Assertion A:** A small amount of mutation is useful.
- **Reason R:** Mutation can bring back genes that the population has lost.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

Crossover alone only mixes what is already there. Too much mutation becomes a blind search.

</details>

## Past papers

12 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 16, 40, 47 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 26 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 39, 83 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 41, 59 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 63 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 64, 65 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 97 |
