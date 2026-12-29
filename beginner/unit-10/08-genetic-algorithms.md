# Genetic algorithms

[Back to Unit 10 lessons](../unit-10.md) · [Detailed notes for this unit](../../paper-2/10-artificial-intelligence.md)

*Improving answers as nature does: encoding, fitness, selection, crossover, mutation*

**In this lesson:** the basics; The GA cycle; Encoding strategies; One full generation, worked; Genetic operators in detail; Fitness functions and limits; Schema theorem, worked; Problems solved with GA; Choosing parents, and when to stop.

**Exam weight:** 12 questions in 7 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

A **genetic algorithm (GA)** finds good answers by copying evolution: the fitter ones survive, mix, and sometimes change a little.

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

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q97; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q63.

## The GA cycle

```mermaid
flowchart TD
  A[Random population] --> B[Measure fitness] --> C{Good enough?}
  C -->|Yes| D[Stop]
  C -->|No| E[Select] --> F[Crossover] --> G[Mutate] --> B
```

## Encoding strategies

| Encoding | Example | Suits |
|---|---|---|
| Binary | 10110 | Yes/no choices, knapsack |
| Integer or value | 3.2, 7.1 | Numbers |
| Permutation | 4 2 1 3 | Order of cities |
| Tree | (+ x (\* 2 y)) | Programs |

**Worked example.** To cover 0 to 10 with steps of 0.01 you need 1001 values, so 10 bits (1024).

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q59; [December 2023](../../previous-papers/sessions/december-2023.md) Q83.

## One full generation, worked

Maximise x² for x from 0 to 31.

| | String | x | Fitness | Share | Expected copies |
|---|---|---|---|---|---|
| 1 | 01101 | 13 | 169 | 14% | 0.58 |
| 2 | 11000 | 24 | 576 | 49% | 1.97 |
| 3 | 01000 | 8 | 64 | 5% | 0.22 |
| 4 | 10011 | 19 | 361 | 31% | 1.23 |

Total 1170, average 292.5. String 3 will probably vanish and string 2 be copied twice.

Cross 0110∣1 with 1100∣0: 01100 (12) and 11001 (25). Cross 11∣000 with 10∣011: 11011 (27) and 10000 (16). New fitness: 144, 625, 729, 256. The average is now **438.5**, up from 292.5, and the best is 729.

## Genetic operators in detail

- **One-point, two-point, uniform crossover** for bits.
- **For orders:** ordinary crossover may repeat a city. **PMX**, **order crossover (OX)** and **cycle crossover** keep each city once.
- **Mutation:** bit flip; for orders, **swap** two places or **reverse** a part.
- **Inversion:** turn a part round.

**Selection:** roulette wheel, rank, tournament, **stochastic universal sampling**, steady state, elitism.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q41.

## Fitness functions and limits

Fitness must be higher for better answers and quick to compute. For "least cost" use 1/(1 + cost). For broken limits, take away points (**penalty**).

**Worked example.** Knapsack, capacity 10: a string that weighs 12 may get fitness 0 or a value minus a penalty.

**Scaling** stops one very good string from taking over too soon.

## Schema theorem, worked

A schema is a pattern with \* for "anything". 1\*\*0 stands for 2² = 4 strings. A string of length 5 belongs to 2⁵ = 32 schemas. There are 3⁵ = 243 schemas in all.

**Worked example.** Schema \*1\*\*0 (length 5): order 2, defining length 5 − 2 = 3. The chance that one-point crossover breaks it is at most p_c × 3/4.

**Building block idea:** short good pieces join into longer good ones.

## Problems solved with GA

Timetables, routes (travelling salesman), aircraft parts, choosing features, training networks. **Use it when** the search space is huge and there is no exact quick method. **Do not** when a direct method exists. It does not promise the best answer.

**Relatives:** evolution strategies, genetic programming, **particle swarm** and **ant colony** optimisation.

## Choosing parents, and when to stop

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

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q64, Q65; [December 2023](../../previous-papers/sessions/december-2023.md) Q39; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q26; [June 2025](../../previous-papers/sessions/june-2025.md) Q16, Q40, Q47.

---

[Previous: Fuzzy sets](../unit-10/07-fuzzy-sets.md) · [Next: Artificial neural networks](../unit-10/09-artificial-neural-networks.md)
