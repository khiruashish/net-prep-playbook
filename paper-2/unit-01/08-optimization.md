# Optimization

[Unit 1: Discrete Structures and Optimization](../01-discrete-structures-optimization.md)

*Finding the best plan within limits: linear programming, simplex, transportation, assignment, PERT-CPM*

**Exam weight:** 26 questions in 15 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

**Optimization** means finding the best plan within limits: the most profit or the least cost.

**Linear programming (LPP)** has three parts: decision variables (how many tables and chairs?), an objective (maximise profit), and constraints (limited wood and time). With two variables you can draw it. The allowed area is the **feasible region**, and if a best answer exists, it is found at a corner.

**Worked example.** Maximise 3x + 2y with x + y ≤ 4, x ≤ 2, and x, y ≥ 0. Corners: (0,0) gives 0, (2,0) gives 6, (2,2) gives 10, (0,4) gives 8. Best: x = 2, y = 2, profit 10.

- **Simplex method:** walks from corner to better corner, for problems with many variables. A **slack variable** stands for the unused amount of a limit.
- **Duality:** every maximum problem has a matching minimum problem with the same best value.
- **Transportation problem:** send goods from factories to shops at least cost. Starting plans: north-west corner, least cost, Vogel's method. A basic plan uses m + n − 1 cells.
- **Assignment problem:** give n workers n jobs at least cost, using the **Hungarian method**.

**PERT and CPM** plan projects. The **critical path** is the longest chain of tasks. It sets the shortest finish time, and any delay on it delays the project. PERT expected time = (optimistic + 4 × likely + pessimistic) / 6.

**Worked example.** Optimistic 2, likely 5, pessimistic 8 days: (2 + 20 + 8) / 6 = 5 days.

**Exam tip.** PERT is for uncertain times (three guesses). CPM is for known times. PERT variance is ((pessimistic − optimistic) / 6)².

**Quick check.** Does a task on the critical path have spare time?

<details>
<summary>Show the answer</summary>

No. Its slack is zero.

</details>

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q2; [November 2020](../../previous-papers/2020.md?id=november-2020) Q4; [November 2021](../../previous-papers/2021.md?id=november-2021) Q30; [December 2024](../../previous-papers/2024.md?id=december-2024) Q62.

### Writing the mathematical model

Turning words into maths is half the work.

**Worked example.** A workshop makes tables and chairs. A table needs 4 hours of cutting and 2 of polishing and earns ₹700. A chair needs 3 and 1 and earns ₹500. There are 240 cutting hours and 100 polishing hours. Let x = tables and y = chairs. Maximise 700x + 500y with 4x + 3y ≤ 240, 2x + y ≤ 100 and x, y ≥ 0.

**Solve by corners:** (0,0) gives 0. (50,0) gives 35,000. (0,80) gives 40,000. The two lines meet at x = 30, y = 40, which gives 21,000 + 20,000 = **41,000**, the best.

**Special cases:** **infeasible** (no point fits all limits), **unbounded** (profit can grow for ever), **many best answers** (the profit line runs along an edge), **degenerate** (more than two lines meet at a corner).

**Asked in:** [December 2023](../../previous-papers/2023.md?id=december-2023) Q91, Q92, Q93, Q95.

### Convex sets and functions

A set is **convex** if the straight line between any two of its points stays inside. A circle is convex; a crescent is not. The feasible region of an LPP is always convex.

A **convex function** curves up like a bowl. Every local minimum is then a **global** minimum, and the set of minima is convex. If it is strictly convex there is at most one.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q82.

### Standard form and basic feasible solutions

**Standard form:** all limits are equations, all variables ≥ 0, all right sides ≥ 0.

- x + y ≤ 4 becomes x + y + s = 4 (slack).
- x + y ≥ 2 becomes x + y − s = 2 (surplus).
- A variable that may be negative becomes x = x′ − x″.
- Minimise z is the same as maximise −z.

With m equations and n variables, set n − m of them to 0 and solve. That is a **basic solution**. If nothing is negative it is **feasible**, and it is a corner of the region. There are at most nCm of them.

**Worked example.** 2 equations and 4 variables: at most 4C2 = 6 basic solutions.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q70; [July 2018](../../previous-papers/july-2018-paper-2.md) Q83.

### The simplex method in plain steps

```mermaid
flowchart TD
  N0["Write with slack variables"] --> N1
  N1["Start at a corner"] --> N2
  N2["Pick the entering variable"] --> N3
  N3["Ratio test: pick the leaving one"] --> N4
  N4["Pivot"] --> N5
  N5["Any improvement left? Repeat, else stop"]
```

1. Add a **slack variable** to each ≤ limit to make it an equation.
2. Put the numbers in a table. Start at the corner where x = y = 0.
3. **Entering variable:** the one that improves the profit most.
4. **Leaving variable:** the row with the smallest non-negative ratio (right side ÷ entering column).
5. Change the table (pivot) and repeat until nothing improves.

For ≥ limits subtract a **surplus** variable and add an **artificial** one. The **Big-M** or **two-phase** method then removes the artificial ones.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q10.

### Duality and the dual simplex method

Every "maximise" problem (**primal**) has a "minimise" partner (**dual**). A limit in one becomes a variable in the other.

| Primal | Dual |
|---|---|
| Maximise cx | Minimise by |
| Ax ≤ b, x ≥ 0 | Aᵀy ≥ c, y ≥ 0 |

If both have a best answer, the values are equal. The dual values are called **shadow prices**: how much more you would earn with one more unit of a resource.

The **dual simplex method** is for a table that looks best but has a negative right side (not feasible). It picks the **leaving** row first and then the entering column. The ordinary method does it the other way round.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q9; [December 2019](../../previous-papers/2019.md?id=december-2019) Q67; [September 2022](../../previous-papers/2022.md?id=september-2022) Q10; [December 2023](../../previous-papers/2023.md?id=december-2023) Q94.

### Sensitivity analysis

After finding the best plan, ask "what if the numbers change a little?". What if chairs earn ₹520? What if 10 more cutting hours are available? **Sensitivity analysis** gives the range in which the present plan stays best, so you need not solve everything again.

A resource that is not fully used has shadow price 0: buying more of it brings nothing.

### Integer programming

Sometimes answers must be whole numbers: you cannot buy 2.6 buses. Rounding may break a limit or miss the best answer.

- **Branch and bound:** solve without the whole-number rule. If x = 2.6, make two problems, x ≤ 2 and x ≥ 3, and continue. Drop a branch that cannot beat the best answer so far.
- **Gomory's cutting plane:** add a new limit that cuts off the fractional answer but no whole-number answer.

**0-1 programming** allows only yes (1) or no (0).

### Transportation problem, worked

```mermaid
flowchart TD
  N0["Balance supply and demand"] --> N1
  N1["First solution: North-West, least cost or Vogel"] --> N2
  N2["Test with MODI"] --> N3
  N3["Improve along a loop"] --> N4
  N4["Optimal"]
```

Two factories have supplies 20 and 30. Two shops need 25 and 25. Costs per unit:

| | Shop 1 | Shop 2 | Supply |
|---|---|---|---|
| **F1** | 4 | 6 | 20 |
| **F2** | 5 | 3 | 30 |

**North-west corner:** fill from the top left. F1→S1 20, F2→S1 5, F2→S2 25. Cost = 80 + 25 + 75 = **180**.

**Least cost:** begin with the cheapest cell, F2→S2 at 3: 25. Then F1→S1 20 and F2→S1 5. The cost is again 180.

Check for the best answer with the **MODI (u-v)** or **stepping-stone** method. If supply and demand differ, add a **dummy** row or column with cost 0.

### Transportation: loops and degeneracy

A plan with m factories and n shops should use **m + n − 1** independent cells. With fewer it is **degenerate**: put a tiny amount ε in an empty cell to go on.

A **loop** joins used cells with right-angle turns and returns to the start. It has an **even** number of cells, at least 4, with at most two in any row or column.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q68, Q69; [December 2019](../../previous-papers/2019.md?id=december-2019) Q1.

### Assignment problem: the Hungarian method

```mermaid
flowchart TD
  N0["Subtract row minimums"] --> N1
  N1["Subtract column minimums"] --> N2
  N2["Cover zeros with fewest lines"] --> N3
  N3["Lines = n? Then assign"] --> N4
  N4["Else adjust and cover again"]
```

Three workers and three jobs with these costs:

| | J1 | J2 | J3 |
|---|---|---|---|
| **W1** | 9 | 2 | 7 |
| **W2** | 6 | 4 | 3 |
| **W3** | 5 | 8 | 1 |

1. Subtract the smallest number of each row from that row.
2. Subtract the smallest number of each column from that column.
3. Cover all zeros with the fewest lines. If you need n lines, choose one zero in each row and column. If fewer, take the smallest uncovered number, subtract it from the uncovered cells, add it where lines cross, and repeat.

Best here: W1→J2 (2), W2→J1 (6), W3→J3 (1). Total **9**.

### PERT and CPM, worked

| Task | Needs | Days |
|---|---|---|
| A | None | 3 |
| B | A | 4 |
| C | A | 2 |
| D | B, C | 5 |

```mermaid
flowchart LR
  S((Start)) --> A[A 3] --> B[B 4] --> D[D 5] --> E((End))
  A --> C[C 2] --> D
```

Paths: A-B-D = 12 and A-C-D = 10. The **critical path** is A-B-D, so the project takes **12 days**. C can be 2 days late without harm; this is its **slack (float)**.

**Crashing** spends extra money to shorten tasks. Only critical tasks are worth crashing, starting with the lowest **cost slope** = (crash cost − normal cost) ÷ (normal time − crash time). **Resource levelling** moves tasks within their slack, so that workers are used evenly.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q5.

### Merge and burst events, and basic solutions

**Merge event:** several activities **end** there. **Burst event:** several activities **start** there. PERT mainly looks at time, with three guesses for each activity.

**Basic solution:** with m equations and n unknowns, set n − m unknowns to 0 and solve the rest. An answer with more non-zero unknowns than equations is not basic.

**Worked example.** x + y + z = 6, x − y = 2: with z = 0: x = 4, y = 2 (basic). x = 3, y = 1, z = 2 also solves it, but three non-zero values for two equations: not basic.

**Transportation, m sources and n places:** a non-degenerate basic answer fills exactly **m + n − 1** boxes, in independent positions.

**Diet problem:** make the cost small, with "at least" limits. Its dual makes a profit large, with "at most" limits.

**Integer linear programming** has no known quick method; ordinary linear programming has.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q8; [December 2019](../../previous-papers/2019.md?id=december-2019) Q1; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q76; [December 2023](../../previous-papers/2023.md?id=december-2023) Q91, Q94; [December 2024](../../previous-papers/2024.md?id=december-2024) Q7.

### Which method for which problem?

| Problem | Method |
|---|---|
| Linear, two variables | Graph |
| Linear, many variables | Simplex |
| Whole-number answers | Branch and bound, Gomory cuts |
| Transportation | North-west corner, least cost, Vogel, then MODI |
| Assignment | Hungarian |
| Non-linear with equations as limits | **Lagrange multipliers** |
| **Quadratic programming** (squares in the objective, linear limits) | **Wolfe's modified simplex** |

**Lagrange, worked:** make xy largest with x + y = 10. Write L = xy − λ(x + y − 10). Set the slopes to 0: y = λ, x = λ, so x = y = 5 and xy = **25**.

**Dual when variables have no sign limit:** for max cx with Ax ≤ b and x free, the dual is min by with Aᵀy **= c**, y ≥ 0. If x ≥ 0 is given, it is Aᵀy **≥ c**.

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q66; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q60; [June 2026](../../previous-papers/2026.md?id=june-2026) Q65.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Which model?

```mermaid
flowchart TD
  P[Best use of limited resources] --> L{What is being decided?}
  L -->|Amounts, fractions allowed| A[Linear programming]
  L -->|Whole numbers or yes and no| B[Integer programming]
  L -->|Goods from sources to places| C[Transportation]
  L -->|One worker for one job| D[Assignment]
  L -->|When to do each task| E[PERT-CPM]
```

### Linear programming: the model

**Start here.** You want the largest profit or the smallest cost, but resources are limited. If all the rules are straight-line formulas, it is a linear programme (LP).

**Story.** A workshop makes tables (x) and chairs (y). Profit is ₹4 and ₹3 (hundreds). Wood: 2x + y ≤ 10. Labour: x + 3y ≤ 15.

- **Decision variables:** x, y ≥ 0.
- **Objective:** maximise z = 4x + 3y.
- **Constraints:** the two limits.

### Graphical solution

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

### Simplex method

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

### Duality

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

### Dual simplex method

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

### Sensitivity analysis

**Start here.** How much can the numbers change before the plan changes?

| Change | Workshop example | Result |
|---|---|---|
| Profit of a table | Best corner stays (3, 4) | while it is from **1 to 6** |
| Wood available | The same products are made | while it is from **5 to 30** |
| One more unit of wood | Shadow price | z rises by **1.8** |

**Why 1 to 6?** The slope ratio c₁/3 must stay between those of the two limits, 1/3 and 2.

### Integer programming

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

### Transportation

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

### Assignment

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

### PERT and CPM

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

#### Resource levelling

Suppose C and D need the same engineer. C runs on days 4 to 8 and D on days 5 and 6, so they clash. D can wait at most 3 days without a delay, which moves it only to days 8 and 9, and day 8 still clashes. D must start on day 9, so F ends on day 13. The project now takes **13 days**.

- **Levelling:** resources are limited, so the end date *may* move.
- **Smoothing:** the end date is fixed, and only float is used.

#### Time and cost (crashing)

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

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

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

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Graph method.* Maximise 5x + 4y with x + y ≤ 6, 2x + y ≤ 8 and x, y ≥ 0. What is the largest value?

- (A) 20
- (B) 30
- (C) 24
- (D) 26

<details><summary>Show answer</summary>

**(D)** 26

Corners: (0, 6) 24, (4, 0) 20, (2, 4) 26.

</details>

**Q2.** *PERT time.* The optimistic, likely and pessimistic times are 4, 7 and 16 days. What is the expected time?

- (A) 9 days
- (B) 10 days
- (C) 8 days
- (D) 7 days

<details><summary>Show answer</summary>

**(C)** 8 days

(4 + 4 × 7 + 16)/6 = 48/6 = 8.

</details>

**Q3.** *Methods.* Match each problem with its usual method.

| | List I | | List II |
|---|---|---|---|
| **A** | Assignment | **I** | Simplex method |
| **B** | First solution of a transportation problem | **II** | Vogel's method |
| **C** | Whole-number solution | **III** | Hungarian method |
| **D** | Linear problem with many variables | **IV** | Branch and bound |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-IV, B-II, C-I, D-III
- (C) A-III, B-I, C-IV, D-II
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(D)** A-III, B-II, C-IV, D-I

The MODI method then improves the first transportation solution.

</details>

**Q4.** *Critical path.* A (3 days) comes first. B (5) and C (2) follow A. D (4) follows B and C. How long does the project take, and what is the slack of C?

- (A) 12 days, 3 days
- (B) 12 days, 2 days
- (C) 9 days, 3 days
- (D) 14 days, 0 days

<details><summary>Show answer</summary>

**(A)** 12 days, 3 days

A–B–D takes 3 + 5 + 4 = 12. C needs 2 days in a gap of 5.

</details>

**Q5.** *Dual simplex.* In the dual simplex method, which choice is made first at each step?

- (A) The entering variable, from the largest right side
- (B) An artificial variable to be removed
- (C) The leaving variable, from the most negative right side
- (D) The entering variable, from the smallest ratio of right sides

<details><summary>Show answer</summary>

**(C)** Dual simplex starts from an infeasible table that already meets the optimality test. The leaving row is chosen first and the entering column by a ratio test.

</details>

**Q6.** *Sensitivity analysis.* At the optimum of a linear program, a resource constraint has slack 7. Its shadow price is

- (A) 1/7
- (B) 1
- (C) 0
- (D) 7

<details><summary>Show answer</summary>

**(C)** One more unit of a resource that is not fully used adds nothing to the objective. This is complementary slackness.

</details>

**Q7.** *Crashing a project.* A project has one critical path. Two of its activities can be shortened: P at ₹300 a day and Q at ₹200 a day (Q by up to 3 days). Indirect cost is ₹250 a day. No other path becomes critical. If the project is shortened by 2 days at the least cost, total cost

- (A) Falls by ₹100
- (B) Falls by ₹500
- (C) Rises by ₹100
- (D) Rises by ₹400

<details><summary>Show answer</summary>

**(A)** Shorten the cheaper activity Q: extra direct cost 2 × 200 = ₹400. Indirect cost saved 2 × 250 = ₹500. Net saving ₹100.

</details>

**Q8.** *Resource levelling.* Resource levelling in a project network mainly works by

- (A) Shifting non-critical activities within their float
- (B) Shortening every critical activity
- (C) Raising the number of workers each day
- (D) Removing dummy activities

<details><summary>Show answer</summary>

**(A)** Moving activities that have float smooths the daily demand without changing the project time.

</details>

## Past papers

21 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 65 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 60 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 7, 62 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 91, 92, 93, 94, 95 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 5 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 76 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 66 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 10 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 30 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 4 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 1, 2, 67 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 10 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 8, 9 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q68: Which is wrong about a loop in the transportation table?
- Q69: Where does degeneracy *not* occur?
- Q70: Standard form of an LPP.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q82: Which is false for convex minimisation?
- Q83: LPP with three constraints and x ≥ 0.
