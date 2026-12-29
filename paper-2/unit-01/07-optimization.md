# Optimization

[Back to Unit 1](../01-discrete-structures-optimization.md)

**Syllabus covered:** linear programming (model, graphical solution, simplex and dual simplex, sensitivity analysis); integer programming; transportation and assignment models; PERT-CPM (diagram, critical path, resource levelling, cost).

## Which model?

```mermaid
flowchart TD
  P[Best use of limited resources] --> L{What is being decided?}
  L -->|Amounts, fractions allowed| A[Linear programming]
  L -->|Whole numbers or yes and no| B[Integer programming]
  L -->|Goods from sources to places| C[Transportation]
  L -->|One worker for one job| D[Assignment]
  L -->|When to do each task| E[PERT-CPM]
```

## Linear programming: the model

**Start here.** You want the largest profit or the smallest cost, but resources are limited. If all the rules are straight-line formulas, it is a linear programme (LP).

**Story.** A workshop makes tables (x) and chairs (y). Profit is ₹4 and ₹3 (hundreds). Wood: 2x + y ≤ 10. Labour: x + 3y ≤ 15.

- **Decision variables:** x, y ≥ 0.
- **Objective:** maximise z = 4x + 3y.
- **Constraints:** the two limits.

## Graphical solution

Draw each limit as a line. The area that satisfies all of them is the **feasible region**.

![Feasible region with corners (0,0), (5,0), (3,4) and (0,5)](../../assets/diagrams/lp-feasible-region.svg)

> If an LP has a best solution, at least one **corner** gives it.

The best corner is (3, 4), with **z = 24**.

| Special case | On the graph | In simplex |
|---|---|---|
| Many best solutions | Objective is parallel to an edge | A non-basic variable has 0 in the final z-row |
| Unbounded | z can grow for ever | Entering column has no positive entry |
| Infeasible | No common area | An artificial variable stays positive |
| Degenerate | Extra line through a corner | A basic variable is 0 |

**Trap.** An unbounded *region* need not mean an unbounded *solution*. Minimising over it may be fine.

## Simplex method

**Start here.** Simplex walks from corner to corner and improves z each time.

First change ≤ into = by adding a **slack** (unused amount): 2x + y + s₁ = 10 and x + 3y + s₂ = 15. For ≥, subtract a *surplus* and add an *artificial* variable (Big-M or two-phase method).

**Start:** x = y = 0

| Basis | x | y | s₁ | s₂ | Value | Ratio |
|---|---|---|---|---|---|---|
| s₁ | **2** | 1 | 1 | 0 | 10 | 5 ← leaves |
| s₂ | 1 | 3 | 0 | 1 | 15 | 15 |
| z | **−4** | −3 | 0 | 0 | 0 | |

1. **Entering:** the most negative number in the z-row (−4), so x.
2. **Leaving:** the smallest ratio value ÷ *positive* entry (5), so s₁.
3. Make the pivot 1 and the rest of its column 0.

| Basis | x | y | s₁ | s₂ | Value | Ratio |
|---|---|---|---|---|---|---|
| x | 1 | 0.5 | 0.5 | 0 | 5 | 10 |
| s₂ | 0 | **2.5** | −0.5 | 1 | 10 | 4 ← leaves |
| z | 0 | **−1** | 2 | 0 | 20 | |

| Basis | x | y | s₁ | s₂ | Value |
|---|---|---|---|---|---|
| x | 1 | 0 | 0.6 | −0.2 | **3** |
| y | 0 | 1 | −0.2 | 0.4 | **4** |
| z | 0 | 0 | 1.8 | 0.4 | **24** |

There is no negative number in the z-row, so this is the best. It matches the graph.

**Exam facts.** With n variables and m equations there are at most C(n, m) basic solutions. The smallest ratio keeps the solution feasible. **Bland's rule** stops cycling.

## Duality

**Start here.** Every LP has a partner. The first asks "what should I make?" The dual asks "what is each unit of resource worth?"

| Primal (max) | Dual (min) |
|---|---|
| max 4x + 3y | min 10u + 15v |
| 2x + y ≤ 10 | u ≥ 0 |
| x + 3y ≤ 15 | v ≥ 0 |
| x ≥ 0 | 2u + v ≥ 4 |
| y ≥ 0 | u + 3v ≥ 3 |

- The dual solution is under the slacks in the final table: u = 1.8, v = 0.4. Check: 18 + 6 = **24**.
- **Weak duality:** each feasible dual value ≥ each feasible primal value (for a max primal). **Strong duality:** the best values are equal.
- **Complementary slackness:** a limit that is not fully used has price 0.
- An unbounded primal means an infeasible dual. The reverse is not always true, as both can be infeasible.
- The dual of the dual is the primal. An *equality* in one is an *unrestricted* variable in the other.

## Dual simplex method

Use it when the z-row is already fine but some **value is negative**. No artificial variables are needed.

**Example.** Minimise 2x + 3y with x + y ≥ 4 and x + 3y ≥ 6. Multiply the limits by −1:

| Basis | x | y | s₁ | s₂ | Value |
|---|---|---|---|---|---|
| s₁ | −1 | −1 | 1 | 0 | −4 |
| s₂ | −1 | **−3** | 0 | 1 | **−6** ← leaves |
| Cost | 2 | 3 | 0 | 0 | |

1. **Leaving first:** the most negative value, s₂.
2. **Entering:** the smallest ∣cost ÷ negative entry∣: 2/1 = 2, 3/3 = 1, so y.
3. After this pivot s₁ = −2, so s₁ leaves. Then x enters (ratios 1.5 and 3).

Result: x = 3, y = 1, cost **9**.

| | Simplex | Dual simplex |
|---|---|---|
| Keeps | Feasible values | Optimal z-row |
| Works towards | Optimal z-row | Feasible values |
| Chooses first | Entering variable | Leaving variable |

## Sensitivity analysis

**Start here.** How much can the numbers change before the plan changes?

| Change | Workshop example | Result |
|---|---|---|
| Profit of a table | Best corner stays (3, 4) | while it is from **1 to 6** |
| Wood available | The same products are made | while it is from **5 to 30** |
| One more unit of wood | Shadow price | z rises by **1.8** |

**Why 1 to 6?** The slope ratio c₁/3 must stay between those of the two limits, 1/3 and 2.

## Integer programming

**Start here.** You cannot build 3.75 machines. Rounding the LP answer may break a limit or miss the best one.

**Branch and bound.** Maximise 5x + 4y with x + y ≤ 5 and 10x + 6y ≤ 45, whole numbers only.

```mermaid
flowchart TD
  A["LP: x = 3.75, y = 1.25, z = 23.75"] -->|x ≤ 3| B["x = 3, y = 2, z = 23: whole"]
  A -->|x ≥ 4| C["x = 4, y = 0.83, z = 23.33"]
  C -->|y ≤ 0| D["x = 4.5, z = 22.5: worse, stop"]
  C -->|y ≥ 1| E[Infeasible]
```

The answer is x = 3, y = 2, **z = 23**. For a maximum, the LP value is an **upper bound**. Since all profits here are whole numbers, 23.33 already shows that nothing beats 23.

**Gomory's cutting plane** adds a limit that removes the fraction but no whole-number point. **0-1 programming** is for yes/no choices. Integer programming is NP-hard.

## Transportation

**Start here.** Send goods from factories to shops at the least cost. Balanced means total supply = total demand. If not, add a **dummy** row or column with cost 0.

| | D1 | D2 | D3 | Supply |
|---|---|---|---|---|
| S1 | 4 | 6 | 8 | 20 |
| S2 | 5 | 3 | 7 | 30 |
| S3 | 6 | 5 | 4 | 25 |
| Demand | 10 | 25 | 40 | 75 |

**Step 1: a first plan**

| Method | Idea | Cost here |
|---|---|---|
| North-west corner | Fill from the top left; ignores cost | 350 |
| Least cost | Cheapest cell first | 330 |
| Vogel (VAM) | Largest penalty (second lowest − lowest) first | 330 |

The least-cost plan: S2–D2 25, S1–D1 10, S3–D3 25, S2–D3 5, S1–D3 10.

**Step 2: test it (MODI).** For used cells, uᵢ + vⱼ = cᵢⱼ. With u₁ = 0: v₁ = 4, v₃ = 8, u₂ = −1, v₂ = 4, u₃ = −4. For unused cells find cᵢⱼ − uᵢ − vⱼ:

| Cell | Value |
|---|---|
| S1–D2 | 6 − 0 − 4 = 2 |
| S2–D1 | 5 + 1 − 4 = 2 |
| S3–D1 | 6 + 4 − 4 = 6 |
| S3–D2 | 5 + 4 − 4 = 5 |

None is negative, so **330 is the best**. If one were negative, shift goods along a closed loop.

**Exam fact.** A non-degenerate plan uses **m + n − 1** cells (here 5). Fewer means *degenerate*: put a tiny ε in an empty cell.

## Assignment

**Start here.** n workers, n jobs, one each. It is a transportation problem in which every supply and demand is 1. There are n! ways, so use the **Hungarian method**.

| | J1 | J2 | J3 |
|---|---|---|---|
| W1 | 9 | 2 | 7 |
| W2 | 6 | 4 | 3 |
| W3 | 5 | 8 | 1 |

1. Subtract the smallest number of each row: (7, 0, 5), (3, 1, 0), (4, 7, 0).
2. Subtract the smallest number of each column (3, 0, 0): (4, 0, 5), (0, 1, 0), (1, 7, 0).
3. Choose one zero in each row and column: W1–J2, W2–J1, W3–J3.

Cost = 2 + 6 + 1 = **9**.

If fewer than n lines cover all zeros, subtract the smallest uncovered number from the uncovered cells, add it where two lines cross, and try again. **To maximise,** subtract every entry from the largest first.

## PERT and CPM

**Start here.** Some tasks must wait for others. The *longest* chain decides when the project ends.

| Task | After | Days |
|---|---|---|
| A | – | 3 |
| B | – | 4 |
| C | A | 5 |
| D | A, B | 2 |
| E | C | 4 |
| F | D | 3 |

```mermaid
flowchart LR
  S([Start]) --> A["A: 3"]
  S --> B["B: 4"]
  A --> C["C: 5"]
  A --> D["D: 2"]
  B --> D
  C --> E["E: 4"]
  D --> F["F: 3"]
  E --> Z([End])
  F --> Z
  style A fill:#f9d5b8
  style C fill:#f9d5b8
  style E fill:#f9d5b8
```

This is *activity on node*. In *activity on arrow*, tasks are arrows, and a dotted **dummy** arrow of 0 days shows a pure dependency.

- **Forward pass:** earliest start ES = largest EF before it; EF = ES + time.
- **Backward pass:** latest finish LF = smallest LS after it; LS = LF − time.

| Task | ES | EF | LS | LF | Total float | Free float |
|---|---|---|---|---|---|---|
| **A** | 0 | 3 | 0 | 3 | **0** | 0 |
| B | 0 | 4 | 3 | 7 | 3 | 0 |
| **C** | 3 | 8 | 3 | 8 | **0** | 0 |
| D | 4 | 6 | 7 | 9 | 3 | 0 |
| **E** | 8 | 12 | 8 | 12 | **0** | 0 |
| F | 6 | 9 | 9 | 12 | 3 | 3 |

The **critical path** is A, C, E with **12 days**. Its float is 0.

- **Total float** = LS − ES: delay without delaying the *project*.
- **Free float** = ES of the next task − EF: delay without delaying the *next task*. Free ≤ total.

| | CPM | PERT |
|---|---|---|
| Time | One known value | Three estimates |
| Suits | Construction, repeated work | Research, new work |
| Centred on | Activities, cost | Events, probability |

**PERT formulas.** Expected time = (a + 4m + b)/6. Variance = ((b − a)/6)². For a = 2, m = 5, b = 14: expected 36/6 = **6**, variance **4**. *Add variances* along the critical path, not standard deviations. Then z = (target − expected)/σ.

### Resource levelling

Suppose C and D need the same engineer. C runs on days 4 to 8 and D on days 5 and 6, so they clash. D can wait at most 3 days without a delay, which moves it only to days 8 and 9, and day 8 still clashes. D must start on day 9, so F ends on day 13. The project now takes **13 days**.

- **Levelling:** resources are limited, so the end date *may* move.
- **Smoothing:** the end date is fixed, and only float is used.

### Time and cost (crashing)

Direct cost rises when a task is hurried. Indirect cost (rent, supervision) falls when the project is shorter.

> Cost slope = (crash cost − normal cost) ÷ (normal time − crash time)

**Rule:** shorten the **cheapest critical** task first, and check for new critical paths after each day.

**Worked example.** The slopes per day are C ₹250 (up to 2 days), E ₹300 (1 day), A ₹400 (1 day). Indirect cost is ₹350 a day.

| Step | Extra cost | Saved | Project |
|---|---|---|---|
| C by 1 day | 250 | 350 | 11 days |
| C by 1 more | 250 | 350 | 10 days |
| E by 1 day | 300 | 350 | 9 days |
| A by 1 day | 400 | 350 | Not worth it |

The best length is **9 days**, with a net saving of ₹250. Now B, D, F is critical too, so any further cut must shorten both paths.

## Check yourself

1. An LP has a corner solution of (2, 3) and an equally good one at (4, 1). How many best solutions are there?
2. A balanced 4 × 5 transportation plan uses 7 cells. Is it degenerate?
3. For a = 4, m = 7, b = 16, find the PERT time and variance.
4. A constraint is not fully used at the best solution. What is its shadow price?

<details>
<summary>Show answers</summary>

1. **Infinitely many**: every point on the line between them.
2. **Yes**. It needs 4 + 5 − 1 = 8.
3. **8 and 4**. (4 + 28 + 16)/6 = 8 and (12/6)² = 4.
4. **0**, by complementary slackness.

</details>
