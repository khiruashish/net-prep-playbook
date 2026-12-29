# Problem solving and search

[Back to Unit 10 lessons](../unit-10.md) · [Detailed notes for this unit](../../paper-2/10-artificial-intelligence.md)

*Finding a route to the goal: state space, heuristics, A\*, hill climbing, min-max, alpha-beta*

**In this lesson:** the basics; State space representation, worked; Blind search compared; Heuristics, worked with the 8-puzzle; A\* step by step; Local search and its traps; Constraint satisfaction and means-ends analysis; Min-max with alpha-beta, worked; Joining heuristics, and what A\* expands; AND-OR graphs, worked.

**Exam weight:** 29 questions in 11 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

Many AI problems are a **search**: start here, reach the goal, choose steps between. A **state space** is all possible situations.

**Blind (uninformed) search** has no hint. b = choices per step, d = depth of the goal, m = greatest depth.

- **BFS:** level by level. Finds the shortest number of steps. Uses much memory, O(b^d).
- **DFS:** goes deep first. Little memory, O(bm), but may miss the best answer.
- **Iterative deepening:** DFS with a slowly growing limit. Has the good points of both.
- **Uniform cost:** cheapest path so far first.

**Informed search** uses a **heuristic h(n)**: a guess of the remaining cost, like straight-line distance to a city.

- **Greedy best-first:** smallest h.
- **A\*:** smallest **f(n) = g(n) + h(n)**, cost so far + guess.

**Worked example.** From S: A has g = 1, h = 5, f = 6. B has g = 4, h = 1, f = 5. A\* opens B first.

A\* finds the best answer if h never guesses too high (**admissible**). For repeated states, h should also be **consistent**. **AO\*** is for AND-OR graphs.

**Local search:** **hill climbing** always steps up; it can get stuck on a **local maximum**, **plateau** or **ridge**. **Simulated annealing** sometimes steps down to escape.

**Games:** **min-max:** I choose the largest, my opponent the smallest. **Alpha-beta pruning** skips branches that cannot matter, with the same answer.

**Worked example.** Max has two moves; Min replies. Left leaves 3, 5 → 3. Right leaves 2, 9 → 2. Max takes 3. After seeing 2 on the right, 9 can be skipped.

**Exam tip.** Alpha-beta with perfect ordering looks at about b^(d/2) leaves instead of b^d.

**Quick check.** If h(n) = 0 for all n, A\* becomes which search?

<details>
<summary>Show the answer</summary>

Uniform cost.

</details>

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q92; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q82.

## State space representation, worked

**Water jugs:** a 4-litre and a 3-litre jug; get exactly 2 litres. A state is (x, y).

(0,0) → fill 3: (0,3) → pour: (3,0) → fill 3: (3,3) → pour until full: (4,2). The small jug holds **2 litres** after 4 steps.

**A problem has five parts:** start state, actions, result of actions, goal test, path cost.

**Worked example.** The 8-puzzle has 9! = 362,880 arrangements, but only half, 181,440, can be reached.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q35.

## Blind search compared

| | BFS | DFS | Depth-limited | Iterative deepening | Uniform cost |
|---|---|---|---|---|---|
| Always finds an answer | Yes | No | No | Yes | Yes |
| Best answer | If steps cost the same | No | No | If steps cost the same | Yes |
| Memory | b^d | bm | bl | bd | Large |

**Bidirectional search** starts from both ends and meets in the middle: about 2 × b^(d/2).

**Worked example.** b = 10, d = 6: BFS makes about 1.1 million nodes; bidirectional about 2200.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q93; [November 2021](../../previous-papers/sessions/november-2021.md) Q52; [December 2023](../../previous-papers/sessions/december-2023.md) Q75.

## Heuristics, worked with the 8-puzzle

- **h1:** number of tiles in the wrong place.
- **h2 (Manhattan):** total steps each tile is from home.

Neither guesses too high, so both are admissible. h2 is never smaller than h1, so it is better informed (**dominates**).

## A\* step by step

Edges: S–A 1, S–B 4, A–B 2, A–G 12, B–G 5. Guesses h: S 7, A 6, B 4, G 0.

| Open | f = g + h | Note |
|---|---|---|
| S | 0 + 7 = 7 | Adds A (1 + 6 = 7), B (4 + 4 = 8) |
| A | 7 | Improves B: 3 + 4 = 7. Adds G: 13 |
| B | 7 | Improves G: 3 + 5 = 8 |
| G | 8 | Done |

Best path **S-A-B-G**, cost 8.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q94; [November 2020](../../previous-papers/sessions/november-2020.md) Q73; [November 2021](../../previous-papers/sessions/november-2021.md) Q54; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q37; [December 2023](../../previous-papers/sessions/december-2023.md) Q73.

## Local search and its traps

| Trap | Meaning | Cure |
|---|---|---|
| Local maximum | Top of a small hill | Random restart |
| Plateau | Flat ground | Jump further |
| Ridge | Narrow rising edge | Move in several directions together |

**Simulated annealing:** accept a worse step with chance e^(−Δ/T). The "temperature" T falls slowly, so it wanders at first and settles later.

**Worked example.** Δ = 2, T = 10: e^(−0.2) ≈ 0.82. T = 1: e^(−2) ≈ 0.14.

**Beam search** keeps the best k states only.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q80.

## Constraint satisfaction and means-ends analysis

**Constraint satisfaction:** give values to variables without breaking rules: Sudoku, map colouring, timetables. Helpful tricks: choose the variable with the fewest options (**MRV**), and remove impossible values early (**forward checking**, **arc consistency**).

**Means-ends analysis:** find the biggest difference between now and the goal, and choose an action that reduces it.

**AO\*:** for problems that split into parts that must **all** be solved.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q69.

## Min-max with alpha-beta, worked

Max to move; leaves from left to right: [3, 12, 8], [2, 4, 6], [14, 5, 2].

1. First group: Min takes 3. So alpha = 3.
2. Second group: sees 2. Min will give at most 2, less than 3. **Skip 4 and 6.**
3. Third group: 14, then 5, then 2. Min gives 2.

Max chooses **3**. Two leaves were never looked at.

**Alpha:** best so far for Max. **Beta:** best so far for Min. Cut when alpha ≥ beta. Real games stop at some depth and use an **evaluation function**.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q97; [June 2019](../../previous-papers/sessions/june-2019.md) Q91; [December 2019](../../previous-papers/sessions/december-2019.md) Q60; [November 2020](../../previous-papers/sessions/november-2020.md) Q63; [November 2021](../../previous-papers/sessions/november-2021.md) Q53; [September 2022](../../previous-papers/sessions/september-2022.md) Q70; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q39; [December 2023](../../previous-papers/sessions/december-2023.md) Q65.

## Joining heuristics, and what A\* expands

If you have several admissible heuristics and none is always best, use **h(n) = max(h₁(n), h₂(n), …)**. It never guesses too high and is at least as good as each. (Adding them may guess too high.)

Let C\* be the best cost. A\* expands **all** nodes with f &lt; C\*, **some** with f = C\*, and **none** with f > C\*.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q73, Q74; [December 2018](../../previous-papers/sessions/december-2018.md) Q95; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q37.

## AND-OR graphs, worked

Node A can be solved by B **alone**, or by C **and** D **together**. Costs to finish: B 12, C 4, D 5. Each arrow costs 1.

- Through B: 12 + 1 = 13.
- Through C and D: (4 + 1) + (5 + 1) = 11.

Choose C and D: **11**. **AO\*** repeats this, updating costs upwards whenever a node is opened.

**For game playing** use min-max with alpha-beta; not hill climbing or plain best-first search.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q56, Q58; [December 2018](../../previous-papers/sessions/december-2018.md) Q96; [November 2020](../../previous-papers/sessions/november-2020.md) Q90.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q56: AO\* graph with an OR arc and an AND arc.
- Q58: Best method for game playing.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q73: Several admissible heuristics, none dominating. Which to use?
- Q74: Statements about A* and C*.

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/10-problem-solving-and-search.md), in the style of the exam.

---

[Previous: Approaches to AI](../unit-10/01-approaches-to-ai.md) · [Next: Knowledge representation](../unit-10/03-knowledge-representation.md)
