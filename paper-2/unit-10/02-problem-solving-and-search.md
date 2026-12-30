# Problem solving and search

[Unit 10: Artificial Intelligence](../10-artificial-intelligence.md)

*Finding a route to the goal: state space, heuristics, A\*, hill climbing, min-max, alpha-beta*

**Exam weight:** 29 questions in 11 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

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

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q92; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q82.

### State space representation, worked

**Water jugs:** a 4-litre and a 3-litre jug; get exactly 2 litres. A state is (x, y).

(0,0) → fill 3: (0,3) → pour: (3,0) → fill 3: (3,3) → pour until full: (4,2). The small jug holds **2 litres** after 4 steps.

**A problem has five parts:** start state, actions, result of actions, goal test, path cost.

**Worked example.** The 8-puzzle has 9! = 362,880 arrangements, but only half, 181,440, can be reached.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q35.

### Blind search compared

```mermaid
flowchart LR
  R["Blind search"] --> N0["BFS: level by level"]
  R --> N1["DFS: deep first"]
  R --> N2["Iterative deepening: DFS with a growing limit"]
  R --> N3["Uniform cost: cheapest first"]
```

| | BFS | DFS | Depth-limited | Iterative deepening | Uniform cost |
|---|---|---|---|---|---|
| Always finds an answer | Yes | No | No | Yes | Yes |
| Best answer | If steps cost the same | No | No | If steps cost the same | Yes |
| Memory | b^d | bm | bl | bd | Large |

**Bidirectional search** starts from both ends and meets in the middle: about 2 × b^(d/2).

**Worked example.** b = 10, d = 6: BFS makes about 1.1 million nodes; bidirectional about 2200.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q93; [November 2021](../../previous-papers/2021.md?id=november-2021) Q52; [December 2023](../../previous-papers/2023.md?id=december-2023) Q75.

### Heuristics, worked with the 8-puzzle

- **h1:** number of tiles in the wrong place.
- **h2 (Manhattan):** total steps each tile is from home.

Neither guesses too high, so both are admissible. h2 is never smaller than h1, so it is better informed (**dominates**).

### A\* step by step

Edges: S–A 1, S–B 4, A–B 2, A–G 12, B–G 5. Guesses h: S 7, A 6, B 4, G 0.

| Open | f = g + h | Note |
|---|---|---|
| S | 0 + 7 = 7 | Adds A (1 + 6 = 7), B (4 + 4 = 8) |
| A | 7 | Improves B: 3 + 4 = 7. Adds G: 13 |
| B | 7 | Improves G: 3 + 5 = 8 |
| G | 8 | Done |

Best path **S-A-B-G**, cost 8.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q94; [November 2020](../../previous-papers/2020.md?id=november-2020) Q73; [November 2021](../../previous-papers/2021.md?id=november-2021) Q54; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q37; [December 2023](../../previous-papers/2023.md?id=december-2023) Q73.

### Joining heuristics, and what A\* expands

If you have several admissible heuristics and none is always best, use **h(n) = max(h₁(n), h₂(n), …)**. It never guesses too high and is at least as good as each. (Adding them may guess too high.)

Let C\* be the best cost. A\* expands **all** nodes with f &lt; C\*, **some** with f = C\*, and **none** with f > C\*.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q73, Q74; [December 2018](../../previous-papers/2018.md?id=december-2018) Q95; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q37.

### AND-OR graphs, worked

Node A can be solved by B **alone**, or by C **and** D **together**. Costs to finish: B 12, C 4, D 5. Each arrow costs 1.

- Through B: 12 + 1 = 13.
- Through C and D: (4 + 1) + (5 + 1) = 11.

Choose C and D: **11**. **AO\*** repeats this, updating costs upwards whenever a node is opened.

**For game playing** use min-max with alpha-beta; not hill climbing or plain best-first search.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q56, Q58; [December 2018](../../previous-papers/2018.md?id=december-2018) Q96; [November 2020](../../previous-papers/2020.md?id=november-2020) Q90.

### Local search and its traps

```mermaid
flowchart TD
  N0["Start anywhere"] --> N1
  N1["Look at the neighbours"] --> N2
  N2["Move to a better one"] --> N3
  N3["No better one? Stop: it may be a local maximum"]
```

| Trap | Meaning | Cure |
|---|---|---|
| Local maximum | Top of a small hill | Random restart |
| Plateau | Flat ground | Jump further |
| Ridge | Narrow rising edge | Move in several directions together |

**Simulated annealing:** accept a worse step with chance e^(−Δ/T). The "temperature" T falls slowly, so it wanders at first and settles later.

**Worked example.** Δ = 2, T = 10: e^(−0.2) ≈ 0.82. T = 1: e^(−2) ≈ 0.14.

**Beam search** keeps the best k states only.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q80.

### Constraint satisfaction and means-ends analysis

**Constraint satisfaction:** give values to variables without breaking rules: Sudoku, map colouring, timetables. Helpful tricks: choose the variable with the fewest options (**MRV**), and remove impossible values early (**forward checking**, **arc consistency**).

**Means-ends analysis:** find the biggest difference between now and the goal, and choose an action that reduces it.

**AO\*:** for problems that split into parts that must **all** be solved.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q69.

### Min-max with alpha-beta, worked

Max to move; leaves from left to right: [3, 12, 8], [2, 4, 6], [14, 5, 2].

1. First group: Min takes 3. So alpha = 3.
2. Second group: sees 2. Min will give at most 2, less than 3. **Skip 4 and 6.**
3. Third group: 14, then 5, then 2. Min gives 2.

Max chooses **3**. Two leaves were never looked at.

**Alpha:** best so far for Max. **Beta:** best so far for Min. Cut when alpha ≥ beta. Real games stop at some depth and use an **evaluation function**.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q97; [June 2019](../../previous-papers/2019.md?id=june-2019) Q91; [December 2019](../../previous-papers/2019.md?id=december-2019) Q60; [November 2020](../../previous-papers/2020.md?id=november-2020) Q63; [November 2021](../../previous-papers/2021.md?id=november-2021) Q53; [September 2022](../../previous-papers/2022.md?id=september-2022) Q70; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q39; [December 2023](../../previous-papers/2023.md?id=december-2023) Q65.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### State space

**Start here.** Many puzzles are journeys. Describe the start, the allowed moves and the goal, and the problem becomes finding a path in a graph.

**Water jugs** of 4 and 3 litres; goal: 2 litres in the 4-litre jug.

(0, 0) → (0, 3) → (3, 0) → (3, 3) → (4, 2) → (0, 2) → **(2, 0)**: 6 moves.

The 8-puzzle has 9! = 362,880 arrangements, but only **half** (181,440) can be reached from a given start.

**Production system:** rules + working memory + control strategy.

### Uninformed search

b = branching, d = depth of the goal, m = greatest depth.

| | Complete | Finds the cheapest | Time | Space |
|---|---|---|---|---|
| Breadth-first | Yes | If step costs are equal | bᵈ | **bᵈ** |
| Uniform cost | Yes, if costs > 0 | **Yes** | – | – |
| Depth-first | No | No | bᵐ | **bm** |
| **Iterative deepening** | Yes | If step costs are equal | bᵈ | **bd** |
| Bidirectional | Yes | If step costs are equal | b^(d/2) | b^(d/2) |

Iterative deepening repeats the upper levels, but these are few. For b = 10, d = 5 it makes 123,456 nodes against 111,111.

### Heuristic search

**Start here.** A heuristic is a good guess of the distance that remains, as the straight line on a map.

| Method | Chooses the least | Note |
|---|---|---|
| Greedy best-first | h(n) | Fast, may be wrong |
| **A\*** | **g(n) + h(n)** | Cost so far + guess |
| AO\* | – | For AND-OR graphs |

**Admissible:** h never **over**estimates. Then A* tree search finds the cheapest path. **Consistent:** h(n) ≤ cost(n, n′) + h(n′); it implies admissible, and is what graph search needs.

```mermaid
flowchart LR
  S["S (h 6)"] ---|1| A["A (h 5)"]
  S ---|4| B["B (h 3)"]
  A ---|2| B
  A ---|5| C["C (h 2)"]
  B ---|1| C
  C ---|3| G["G (h 0)"]
```

| Expanded | Open list with f = g + h |
|---|---|
| S | A: 1 + 5 = 6, B: 4 + 3 = 7 |
| A | B: **3** + 3 = 6 (better), C: 6 + 2 = 8 |
| B | C: **4** + 2 = 6 (better) |
| C | G: 7 + 0 = 7 |
| G | Path S, A, B, C, G with cost **7** |

- h = 0 turns A* into uniform cost. If h is exact, it goes straight to the goal.
- **Dominance:** if h₂ ≥ h₁ and both are admissible, h₂ is better. For the 8-puzzle, *Manhattan distance* beats *misplaced tiles*.
- A* keeps all nodes in memory; **IDA\*** needs little.

#### Local search

| Method | Idea |
|---|---|
| Hill climbing | Always step up; stuck at a *local maximum*, *plateau* or *ridge* |
| **Simulated annealing** | Sometimes accept a worse step, with probability e^(−ΔE/T); T falls slowly |
| Beam search | Keep the best k |
| Tabu | Remember recent moves |

*Example.* Worse by 2 at T = 4: e^(−0.5) = **0.61**.

**Constraint satisfaction** (map colouring, sudoku): choose the variable with the *fewest* values left; *forward checking*; arc consistency (AC-3). **Means-ends analysis** (GPS): find the difference between now and the goal, and reduce it.

### Games

**Start here.** In a game the opponent wants the opposite. **MAX** (you) wants a high score, **MIN** a low one. Assume that both play their best.

```mermaid
flowchart TD
  R["MAX: 3"] --> A["MIN: 3"]
  R --> B["MIN: ≤ 2"]
  R --> C["MIN: ≤ 0"]
  A --> A1[3]
  A --> A2[5]
  B --> B1[2]
  B --> B2["9, cut"]
  C --> C1[0]
  C --> C2["7, cut"]
```

**Minimax:** values travel up; MIN takes the least, MAX the greatest. Time bᵐ, space bm.

#### Alpha-beta

- **α** = the best already sure for MAX. **β** = the best already sure for MIN.
- **Cut if α ≥ β.**

In the tree above, after A we have α = 3. At B the first leaf is 2, so B ≤ 2 < 3, and MAX will never choose B: the leaf 9 is not looked at. In the same way 7 is cut. **2 leaves** are saved.

- The result is **the same** as with minimax.
- Best order: O(b^(m/2)), so twice the depth in the same time. Worst order: nothing is saved.

**In practice:** stop at a depth and use an *evaluation function*. *Horizon effect:* a danger just beyond the depth is not seen; *quiescence search* helps. Games with dice use **expectiminimax**. Go programs use *Monte Carlo tree search* with neural networks.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. Which search has the memory of depth-first but the completeness of breadth-first?
2. h₁(n) = 4 and h₂(n) = 6; the true cost is 7. Which is better for A*?
3. b = 30, depth 4. How many leaves does minimax see, and alpha-beta at best (about)?
4. Is hill climbing complete?

<details>
<summary>Show answers</summary>

1. **Iterative deepening**.
2. **h₂**: admissible and larger.
3. **810,000** and about 2 × 30² = **1,800**.
4. **No**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *A-star search.* Node P has g = 6, h = 5. Q has g = 9, h = 1. R has g = 4, h = 8. Which node does A\* open next?

- (A) R
- (B) P
- (C) P and Q together
- (D) Q

<details><summary>Show answer</summary>

**(D)** Q

f = g + h: P 11, Q 10, R 12. The smallest is Q.

</details>

**Q2.** *Minimax.* MAX moves first. Three MIN nodes have leaves (4, 9), (6, 7) and (2, 12). What is the value of the root?

- (A) 6
- (B) 9
- (C) 12
- (D) 4

<details><summary>Show answer</summary>

**(A)** 6

MIN gives 4, 6 and 2. MAX takes the largest: 6.

</details>

**Q3.** *Alpha-beta.* In the tree of leaves (4, 9), (6, 7), (2, 12), read from left to right, which leaf is never looked at?

- (A) 9
- (B) 12
- (C) 7
- (D) 2

<details><summary>Show answer</summary>

**(B)** 12

After the second MIN node, MAX already has 6. The third shows 2, so it cannot be better, and 12 is skipped.

</details>

**Q4.** *Space of DFS.* Branching factor 3, largest depth 10. How does the memory of depth-first **tree** search grow?

- (A) With 3 + 10¹⁰
- (B) With 3¹⁰
- (C) With 10³
- (D) With 3 × 10

<details><summary>Show answer</summary>

**(D)** With 3 × 10

DFS stores one path and the brothers along it: O(bm). BFS would need O(bᵈ).

</details>

**Q5.** *Searches.* Match each search with the node it opens next.

| | List I | | List II |
|---|---|---|---|
| **A** | Breadth-first | **I** | The smallest g(n) + h(n) |
| **B** | Uniform cost | **II** | The shallowest |
| **C** | Greedy best-first | **III** | The smallest h(n) |
| **D** | A\* | **IV** | The smallest g(n) |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-III, B-II, C-IV, D-I
- (C) A-II, B-IV, C-III, D-I
- (D) A-II, B-IV, C-I, D-III

<details><summary>Show answer</summary>

**(C)** A-II, B-IV, C-III, D-I

g is the cost so far and h is the guess for the rest.

</details>

**Q6.** *A-star facts.* Which statements are true?

- **A.** An admissible h never guesses too much
- **B.** Every consistent h is admissible
- **C.** A\* never needs much memory
- **D.** With h = 0, A\* works like uniform cost search

Options:

- (A) A and D only
- (B) A, B and D only
- (C) A only
- (D) A and B only

<details><summary>Show answer</summary>

**(B)** A, B and D only

A\* keeps all opened nodes, so memory is often its weak point. (Consistent h has h(goal) = 0.)

</details>

**Q7.** *Hill climbing trouble.* Match each problem with its picture.

| | List I | | List II |
|---|---|---|---|
| **A** | Local maximum | **I** | A narrow high path that single steps miss |
| **B** | Plateau | **II** | Flat ground, no direction looks better |
| **C** | Ridge | **III** | A small hill, not the highest one |
| **D** | Random restart | **IV** | Begin again from another place |

Options:

- (A) A-III, B-II, C-I, D-IV
- (B) A-IV, B-III, C-I, D-II
- (C) A-III, B-IV, C-I, D-II
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(A)** A-III, B-II, C-I, D-IV

The last one is a cure, not a problem.

</details>

**Q8.** *Iterative deepening.* Read the assertion and the reason, then choose.

- **Assertion A:** Iterative deepening needs as much memory as breadth-first search.
- **Reason R:** It runs depth-first search again and again with a growing depth limit.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

Because it works depth-first, it stores only one path and the brothers along it.

</details>

## Past papers

25 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 65, 73, 75 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 37, 39 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 37, 82 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 70 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 52, 53, 54 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 35, 63, 69, 73, 90 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 60, 80 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 91, 92 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 93, 94, 95, 96, 97 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q56: AO\* graph with an OR arc and an AND arc.
- Q58: Best method for game playing.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q73: Several admissible heuristics, none dominating. Which to use?
- Q74: Statements about A* and C*.
