# AI approaches, search and game playing

[Back to Unit 10](../10-artificial-intelligence.md)

**Syllabus covered:** Turing test and rational agent approaches; state space representation; heuristic search; game playing; minimax; alpha-beta cut-off.

## What is AI?

| | Like humans | Rational (do the right thing) |
|---|---|---|
| **Thinking** | Cognitive modelling | Laws of thought (logic) |
| **Acting** | **Turing test** | **Rational agent** |

**Turing test (1950).** A judge chats by text with a human and a machine. If the judge cannot tell which is which, the machine passes. It needs language, knowledge, reasoning and learning. The *total* test adds vision and movement. **Searle's Chinese room** objects: following rules is not understanding.

**Agent:** senses its environment and acts on it. A *rational* agent chooses the action with the best *expected* result, from what it knows. Rational does not mean all-knowing.

```mermaid
flowchart LR
  E[Environment] -->|sensors| A[Agent] -->|actuators| E
```

**PEAS** for a taxi: *performance* (safe, fast), *environment* (roads), *actuators* (wheel, brake), *sensors* (camera, GPS).

| Agent | Uses |
|---|---|
| Simple reflex | Only the present view: if–then |
| Model-based | Also an inner picture of the world |
| Goal-based | A goal: needs search and planning |
| Utility-based | A measure of happiness: how good? |
| Learning | Improves with experience |

**Environments:** fully or partly observable; deterministic or not; episodic or sequential; static or dynamic; discrete or continuous; one or many agents. Chess (without a clock) is fully observable, deterministic, sequential, static, discrete, with two agents.

## State space

**Start here.** Many puzzles are journeys. Describe the start, the allowed moves and the goal, and the problem becomes finding a path in a graph.

**Water jugs** of 4 and 3 litres; goal: 2 litres in the 4-litre jug.

(0, 0) → (0, 3) → (3, 0) → (3, 3) → (4, 2) → (0, 2) → **(2, 0)**: 6 moves.

The 8-puzzle has 9! = 362,880 arrangements, but only **half** (181,440) can be reached from a given start.

**Production system:** rules + working memory + control strategy.

## Uninformed search

b = branching, d = depth of the goal, m = greatest depth.

| | Complete | Finds the cheapest | Time | Space |
|---|---|---|---|---|
| Breadth-first | Yes | If step costs are equal | bᵈ | **bᵈ** |
| Uniform cost | Yes, if costs > 0 | **Yes** | – | – |
| Depth-first | No | No | bᵐ | **bm** |
| **Iterative deepening** | Yes | If step costs are equal | bᵈ | **bd** |
| Bidirectional | Yes | If step costs are equal | b^(d/2) | b^(d/2) |

Iterative deepening repeats the upper levels, but these are few. For b = 10, d = 5 it makes 123,456 nodes against 111,111.

## Heuristic search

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

### Local search

| Method | Idea |
|---|---|
| Hill climbing | Always step up; stuck at a *local maximum*, *plateau* or *ridge* |
| **Simulated annealing** | Sometimes accept a worse step, with probability e^(−ΔE/T); T falls slowly |
| Beam search | Keep the best k |
| Tabu | Remember recent moves |

*Example.* Worse by 2 at T = 4: e^(−0.5) = **0.61**.

**Constraint satisfaction** (map colouring, sudoku): choose the variable with the *fewest* values left; *forward checking*; arc consistency (AC-3). **Means-ends analysis** (GPS): find the difference between now and the goal, and reduce it.

## Games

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

### Alpha-beta

- **α** = the best already sure for MAX. **β** = the best already sure for MIN.
- **Cut if α ≥ β.**

In the tree above, after A we have α = 3. At B the first leaf is 2, so B ≤ 2 < 3, and MAX will never choose B: the leaf 9 is not looked at. In the same way 7 is cut. **2 leaves** are saved.

- The result is **the same** as with minimax.
- Best order: O(b^(m/2)), so twice the depth in the same time. Worst order: nothing is saved.

**In practice:** stop at a depth and use an *evaluation function*. *Horizon effect:* a danger just beyond the depth is not seen; *quiescence search* helps. Games with dice use **expectiminimax**. Go programs use *Monte Carlo tree search* with neural networks.

## Check yourself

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
