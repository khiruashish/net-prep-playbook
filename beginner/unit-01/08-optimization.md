# Optimization

[Back to Unit 1 lessons](../unit-01.md) · [Detailed notes for this unit](../../paper-2/01-discrete-structures-optimization.md)

*Finding the best plan within limits: linear programming, simplex, transportation, assignment, PERT-CPM*

**In this lesson:** the basics; Writing the mathematical model; The simplex method in plain steps; Duality and the dual simplex method; Sensitivity analysis; Integer programming; Transportation problem, worked; Assignment problem: the Hungarian method; PERT and CPM, worked; Standard form and basic feasible solutions; Transportation: loops and degeneracy; Convex sets and functions; Which method for which problem?; Merge and burst events, and basic solutions.

**Exam weight:** 26 questions in 15 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q2; [November 2020](../../previous-papers/sessions/november-2020.md) Q4; [November 2021](../../previous-papers/sessions/november-2021.md) Q30; [December 2024](../../previous-papers/sessions/december-2024.md) Q62.

## Writing the mathematical model

Turning words into maths is half the work.

**Worked example.** A workshop makes tables and chairs. A table needs 4 hours of cutting and 2 of polishing and earns ₹700. A chair needs 3 and 1 and earns ₹500. There are 240 cutting hours and 100 polishing hours. Let x = tables and y = chairs. Maximise 700x + 500y with 4x + 3y ≤ 240, 2x + y ≤ 100 and x, y ≥ 0.

**Solve by corners:** (0,0) gives 0. (50,0) gives 35,000. (0,80) gives 40,000. The two lines meet at x = 30, y = 40, which gives 21,000 + 20,000 = **41,000**, the best.

**Special cases:** **infeasible** (no point fits all limits), **unbounded** (profit can grow for ever), **many best answers** (the profit line runs along an edge), **degenerate** (more than two lines meet at a corner).

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q91, Q92, Q93, Q95.

## The simplex method in plain steps

1. Add a **slack variable** to each ≤ limit to make it an equation.
2. Put the numbers in a table. Start at the corner where x = y = 0.
3. **Entering variable:** the one that improves the profit most.
4. **Leaving variable:** the row with the smallest non-negative ratio (right side ÷ entering column).
5. Change the table (pivot) and repeat until nothing improves.

For ≥ limits subtract a **surplus** variable and add an **artificial** one. The **Big-M** or **two-phase** method then removes the artificial ones.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q10.

## Duality and the dual simplex method

Every "maximise" problem (**primal**) has a "minimise" partner (**dual**). A limit in one becomes a variable in the other.

| Primal | Dual |
|---|---|
| Maximise cx | Minimise by |
| Ax ≤ b, x ≥ 0 | Aᵀy ≥ c, y ≥ 0 |

If both have a best answer, the values are equal. The dual values are called **shadow prices**: how much more you would earn with one more unit of a resource.

The **dual simplex method** is for a table that looks best but has a negative right side (not feasible). It picks the **leaving** row first and then the entering column. The ordinary method does it the other way round.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q9; [December 2019](../../previous-papers/sessions/december-2019.md) Q67; [September 2022](../../previous-papers/sessions/september-2022.md) Q10; [December 2023](../../previous-papers/sessions/december-2023.md) Q94.

## Sensitivity analysis

After finding the best plan, ask "what if the numbers change a little?". What if chairs earn ₹520? What if 10 more cutting hours are available? **Sensitivity analysis** gives the range in which the present plan stays best, so you need not solve everything again.

A resource that is not fully used has shadow price 0: buying more of it brings nothing.

## Integer programming

Sometimes answers must be whole numbers: you cannot buy 2.6 buses. Rounding may break a limit or miss the best answer.

- **Branch and bound:** solve without the whole-number rule. If x = 2.6, make two problems, x ≤ 2 and x ≥ 3, and continue. Drop a branch that cannot beat the best answer so far.
- **Gomory's cutting plane:** add a new limit that cuts off the fractional answer but no whole-number answer.

**0-1 programming** allows only yes (1) or no (0).

## Transportation problem, worked

Two factories have supplies 20 and 30. Two shops need 25 and 25. Costs per unit:

| | Shop 1 | Shop 2 | Supply |
|---|---|---|---|
| **F1** | 4 | 6 | 20 |
| **F2** | 5 | 3 | 30 |

**North-west corner:** fill from the top left. F1→S1 20, F2→S1 5, F2→S2 25. Cost = 80 + 25 + 75 = **180**.

**Least cost:** begin with the cheapest cell, F2→S2 at 3: 25. Then F1→S1 20 and F2→S1 5. The cost is again 180.

Check for the best answer with the **MODI (u-v)** or **stepping-stone** method. If supply and demand differ, add a **dummy** row or column with cost 0.

## Assignment problem: the Hungarian method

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

## PERT and CPM, worked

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

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q5.

## Standard form and basic feasible solutions

**Standard form:** all limits are equations, all variables ≥ 0, all right sides ≥ 0.

- x + y ≤ 4 becomes x + y + s = 4 (slack).
- x + y ≥ 2 becomes x + y − s = 2 (surplus).
- A variable that may be negative becomes x = x′ − x″.
- Minimise z is the same as maximise −z.

With m equations and n variables, set n − m of them to 0 and solve. That is a **basic solution**. If nothing is negative it is **feasible**, and it is a corner of the region. There are at most nCm of them.

**Worked example.** 2 equations and 4 variables: at most 4C2 = 6 basic solutions.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q70; [July 2018](../../previous-papers/july-2018-paper-2.md) Q83.

## Transportation: loops and degeneracy

A plan with m factories and n shops should use **m + n − 1** independent cells. With fewer it is **degenerate**: put a tiny amount ε in an empty cell to go on.

A **loop** joins used cells with right-angle turns and returns to the start. It has an **even** number of cells, at least 4, with at most two in any row or column.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q68, Q69; [December 2019](../../previous-papers/sessions/december-2019.md) Q1.

## Convex sets and functions

A set is **convex** if the straight line between any two of its points stays inside. A circle is convex; a crescent is not. The feasible region of an LPP is always convex.

A **convex function** curves up like a bowl. Every local minimum is then a **global** minimum, and the set of minima is convex. If it is strictly convex there is at most one.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q82.

## Which method for which problem?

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

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q66; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q60; [June 2026](../../previous-papers/sessions/june-2026.md) Q65.

## Merge and burst events, and basic solutions

**Merge event:** several activities **end** there. **Burst event:** several activities **start** there. PERT mainly looks at time, with three guesses for each activity.

**Basic solution:** with m equations and n unknowns, set n − m unknowns to 0 and solve the rest. An answer with more non-zero unknowns than equations is not basic.

**Worked example.** x + y + z = 6, x − y = 2: with z = 0: x = 4, y = 2 (basic). x = 3, y = 1, z = 2 also solves it, but three non-zero values for two equations: not basic.

**Transportation, m sources and n places:** a non-degenerate basic answer fills exactly **m + n − 1** boxes, in independent positions.

**Diet problem:** make the cost small, with "at least" limits. Its dual makes a profit large, with "at most" limits.

**Integer linear programming** has no known quick method; ordinary linear programming has.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q8; [December 2019](../../previous-papers/sessions/december-2019.md) Q1; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q76; [December 2023](../../previous-papers/sessions/december-2023.md) Q91, Q94; [December 2024](../../previous-papers/sessions/december-2024.md) Q7.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q68: Which is wrong about a loop in the transportation table?
- Q69: Where does degeneracy *not* occur?
- Q70: Standard form of an LPP.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q82: Which is false for convex minimisation?
- Q83: LPP with three constraints and x ≥ 0.

---

[Previous: Boolean algebra](../unit-01/07-boolean-algebra.md) · [Next: Logic gates and Boolean algebra](../unit-02/01-logic-gates-and-boolean-algebra.md)
