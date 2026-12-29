# Unit 10: Artificial Intelligence

[Paper 2](README.md)

## Topics

| Topic | Practice questions | Asked in past papers |
|---|---|---|
| [1. Approaches to AI](unit-10/01-approaches-to-ai.md) | 4 | 15 |
| [2. Problem solving and search](unit-10/02-problem-solving-and-search.md) | 8 | 29 |
| [3. Knowledge representation](unit-10/03-knowledge-representation.md) | 11 | 28 |
| [4. Planning](unit-10/04-planning.md) | 5 | 6 |
| [5. Natural language processing](unit-10/05-natural-language-processing.md) | 4 | 4 |
| [6. Multi-agent systems](unit-10/06-multi-agent-systems.md) | 5 | 2 |
| [7. Fuzzy sets](unit-10/07-fuzzy-sets.md) | 7 | 11 |
| [8. Genetic algorithms](unit-10/08-genetic-algorithms.md) | 4 | 12 |
| [9. Artificial neural networks](unit-10/09-artificial-neural-networks.md) | 10 | 34 |

The last column counts questions in 19 papers, December 2016 to June 2026.

## Revision notes

The whole unit in short form. Use it after 1 day, 7 days and 30 days.

### Syllabus checklist

- [ ] Approaches to AI: Turing test, rational agents, state space, heuristic search, game playing, min-max, alpha-beta
- [ ] Knowledge representation: logic, semantic networks, frames, scripts, conceptual dependency, ontologies, expert systems, uncertain knowledge
- [ ] Planning: components, goal stack, STRIPS, hierarchical
- [ ] Natural language processing: grammar, parsing, semantic analysis, pragmatics
- [ ] Multi-agent systems: agents, architectures, communication, ontology
- [ ] Fuzzy sets: membership, operations, relations, defuzzification
- [ ] Genetic algorithms: encoding, operators, fitness, cycle, convergence
- [ ] Artificial neural networks: supervised, unsupervised, reinforcement; perceptron, self-organising maps, Hopfield
- [ ] Further topics named in the official syllabus

Compared with the official UGC NET syllabus PDF (code 87) on 26 December 2026.

### Concept notes

#### Approaches and agents

Four views of AI: thinking humanly, acting humanly (**Turing test**, 1950), thinking rationally (logic), acting rationally (**rational agents**). The term *Artificial Intelligence* is linked with John McCarthy and the Dartmouth workshop (1956).

**Chinese Room** (Searle) argues that symbol manipulation is not understanding.

**Agent:** perceives through sensors, acts through actuators. **PEAS:** performance measure, environment, actuators, sensors.

| Agent | Uses |
|---|---|
| Simple reflex | Current percept and condition-action rules |
| Model-based | Internal state |
| Goal-based | Goals, search, planning |
| Utility-based | Degree of satisfaction |
| Learning | Improves from experience |

**Environments:** fully/partially observable, deterministic/stochastic, episodic/sequential, static/dynamic, discrete/continuous, single/multi-agent.

#### Uninformed search

b = branching factor, d = depth of the shallowest goal, m = maximum depth.

| Search | Complete? | Optimal? | Time | Space |
|---|---|---|---|---|
| BFS | Yes (finite b) | Yes, if step costs are equal | O(bᵈ) | O(bᵈ) |
| Uniform cost | Yes (positive costs) | Yes | By path cost | Large |
| DFS | No (infinite depth) | No | O(bᵐ) | **O(bm)** |
| Depth-limited (l) | Only if l ≥ d | No | O(bˡ) | O(bl) |
| **Iterative deepening** | Yes | Yes, equal costs | O(bᵈ) | **O(bd)** |
| Bidirectional | Yes (with BFS) | Yes, equal costs | O(b^(d/2)) | O(b^(d/2)) |

#### Informed search

- g(n): cost so far. h(n): estimated cost to the goal.
- **Greedy best-first:** f = h. Not optimal.
- **A\*:** f = g + h. Optimal in tree search if h is **admissible** (never overestimates); in graph search without re-opening nodes, h should be **consistent**: h(n) ≤ c(n, n') + h(n').
- Consistent ⟹ admissible. If h₂ ≥ h₁ and both are admissible, h₂ **dominates** and expands no more nodes (apart from ties).
- h = 0 makes A* uniform cost search. For the 8-puzzle, Manhattan distance dominates misplaced tiles.
- **AO\*** is for AND-OR graphs. **IDA\*** saves memory.

**Hill climbing** problems: local maximum, plateau, ridge. Remedies: random restart, sideways moves. **Simulated annealing** accepts a worse move with probability e^(ΔE/T) (ΔE negative), T slowly falling. **Tabu search**, **beam search** (keeps k states).

**CSP:** variables, domains, constraints. Backtracking with **MRV** (fewest legal values), degree heuristic, least constraining value, forward checking, arc consistency (AC-3).

#### Games

**Minimax:** MAX chooses the largest, MIN the smallest; time O(bᵐ).

**Alpha-beta pruning:** α = best for MAX so far, β = best for MIN so far. **Prune when α ≥ β.** The result is the *same* as minimax. With perfect ordering: O(b^(m/2)).

#### Knowledge representation

| Scheme | Idea |
|---|---|
| Propositional and predicate logic | Precise, inference by resolution |
| Semantic network | Nodes and links (is-a, has-a); inheritance |
| Frame (Minsky) | Slots and fillers, defaults, procedures |
| Script (Schank and Abelson) | Typical sequence of events, such as a restaurant visit |
| Conceptual dependency (Schank) | Meaning by primitive acts: ATRANS (possession), PTRANS (place), MTRANS (information), INGEST, PROPEL |
| Production rules | IF condition THEN action |
| Ontology | Shared concepts and relations (OWL, RDF) |

**Resolution steps:** convert to CNF (remove →, move ¬ inward, standardise variables, Skolemise, drop ∀, distribute), negate the goal, derive the empty clause.

**Unification** finds a substitution making terms the same; the *occurs check* forbids x with f(x).

| Forward chaining | Backward chaining |
|---|---|
| Data-driven | Goal-driven |
| From facts to conclusions | From goal to facts |
| CLIPS, OPS5 | Prolog, MYCIN |

**Expert system:** knowledge base, inference engine, working memory, explanation facility, user interface, knowledge acquisition. MYCIN (blood infections, certainty factors), DENDRAL (chemistry), PROSPECTOR (geology).

**Uncertainty:** Bayesian networks (DAG with conditional probability tables; a node is independent of non-descendants given its parents), certainty factors, Dempster-Shafer (belief and plausibility), fuzzy logic.

#### Planning

**STRIPS action:** preconditions, add list, delete list. **Goal stack planning** may fail to give a short plan because of the **Sussman anomaly** (interacting subgoals). **Partial-order (non-linear) planning** uses *least commitment*. **Hierarchical (HTN)** splits tasks. **Frame problem:** describing what does *not* change.

#### Natural language processing

**Levels:** phonology, morphology, lexical, **syntax** (structure), **semantics** (meaning), discourse, **pragmatics** (use in context).

**Ambiguity:** lexical ("bank"), syntactic ("old men and women"), referential ("it").

**Steps:** tokenising, stop-word removal, stemming (crude cutting) or lemmatisation (dictionary form), POS tagging, parsing, named-entity recognition. **TF-IDF** = tf × log(N/df). **n-gram** models predict from the previous n − 1 words. Transition networks: RTN, ATN. **CYK** parsing. Modern systems use word embeddings and **transformers** (attention).

#### Multi-agent systems

**Agent properties:** autonomy, reactivity, pro-activeness, social ability. **Architectures:** deliberative (**BDI**: belief, desire, intention), reactive (subsumption, Brooks), hybrid. **Communication:** KQML, FIPA-ACL, based on speech acts. **Coordination:** contract net, auctions, negotiation, blackboard.

#### Fuzzy sets

A membership μ(x) is between 0 and 1. It is a **degree of truth**, not a probability.

| Operation | Formula |
|---|---|
| Union | max(μA, μB) |
| Intersection | min(μA, μB) |
| Complement | 1 − μA |
| Algebraic product / sum | ab; a + b − ab |
| Bounded sum | min(1, a + b) |
| Concentration ("very") | μ² |
| Dilation ("more or less") | √μ |

- **Support:** μ > 0. **Core:** μ = 1. **α-cut:** μ ≥ α. **Height:** the largest μ. **Normal:** height 1. **Crossover:** μ = 0.5. **Scalar cardinality:** sum of memberships.
- The laws of excluded middle and contradiction **fail**: A ∪ A' need not be the universe. De Morgan's laws hold.
- **Relation composition:** max-min: T(x, z) = max over y of min(R(x, y), S(y, z)); or max-product.

**Fuzzy controller:** fuzzification, rule base, inference, **defuzzification** (centroid, bisector, mean of maxima, weighted average). **Mamdani:** fuzzy output. **Sugeno:** output is a function or constant.

#### Genetic algorithms

John Holland; based on natural selection.

```mermaid
flowchart LR
  I[Initial population] --> F[Fitness]
  F --> S[Selection]
  S --> C[Crossover]
  C --> M[Mutation]
  M --> F
```

- **Encoding:** binary, permutation (TSP), value, tree (genetic programming).
- **Selection:** roulette wheel (probability = fᵢ/Σf), rank, tournament; **elitism** keeps the best.
- **Crossover** (probability about 0.6 to 0.9): single-point, two-point, uniform. Exploits known material.
- **Mutation** (small probability): keeps diversity, avoids premature convergence.
- **Schema** (0, 1, *): *order* = fixed positions; *defining length* = distance between the first and last fixed positions. The schema theorem says short, low-order, above-average schemata grow.

#### Neural networks

Neuron: net = Σwᵢxᵢ + b, y = f(net).

| Activation | Formula | Range |
|---|---|---|
| Step | 1 if net ≥ θ | {0, 1} |
| Sigmoid | 1/(1 + e^(−x)); derivative f(1 − f) | (0, 1) |
| tanh | derivative 1 − f² | (−1, 1) |
| ReLU | max(0, x) | [0, ∞) |
| Softmax | eˣⁱ/Σeˣʲ | Probabilities |

**A single perceptron** learns only **linearly separable** functions: AND, OR yes; **XOR no**. It needs a hidden layer.

| Learning rule | Δw |
|---|---|
| Hebbian | η x y |
| Perceptron | η(t − y)x |
| Delta (Widrow-Hoff/LMS, ADALINE) | η(t − net)x |
| Backpropagation | Gradient descent through layers |

| Learning | Data | Example |
|---|---|---|
| Supervised | Labelled | Perceptron, backpropagation |
| Unsupervised | Unlabelled | **Kohonen SOM**, k-means |
| Reinforcement | Reward | Q-learning |

- **SOM:** competitive learning; winner and its neighbours are updated; preserves topology.
- **Hopfield:** recurrent, symmetric weights, zero self-weights, associative memory; energy never increases under asynchronous updates; capacity about **0.138 n** patterns.
- **RBF, ART (stability-plasticity), BAM, Boltzmann machine.**
- **CNN:** images; output size (W − F + 2P)/S + 1. **RNN/LSTM:** sequences.
- **Overfitting:** good on training data, poor on new data. Remedies: more data, regularisation, dropout, early stopping, cross-validation.

**Evaluation:** precision = TP/(TP + FP); recall = TP/(TP + FN); F1 = 2PR/(P + R); accuracy = (TP + TN)/all.

#### Further topics named in the official syllabus

**State space representation:** (states, initial state, operators, goal test, path cost). *Example, water jugs* of 4 and 3 litres, goal 2 litres in the larger: (0,0), (0,3), (3,0), (3,3), (4,2), (0,2), **(2,0)**: six steps.

**Planning system components:** choose a rule, apply it, detect a solution, detect dead ends, repair an almost correct plan. **Linear planning** solves goals one after another (goal stack). **Non-linear planning** interleaves subgoals. **Partial-order plan:** actions, ordering constraints, *causal links* and open preconditions. A **threat** to a causal link is removed by *promotion* or *demotion*.

**Handling uncertainty:** *Bayesian network example:* P(Rain) = 0.2, P(Wet|Rain) = 0.9, P(Wet|no Rain) = 0.1. P(Wet) = 0.18 + 0.08 = 0.26; P(Rain|Wet) = 0.18/0.26 = **0.69**. *Non-monotonic reasoning* lets new facts withdraw earlier conclusions; a truth maintenance system records the reasons.

**Agents compared**

| Object | Agent | Expert system |
|---|---|---|
| Runs a method when called | Decides whether to act | Advises from rules |
| Passive | Autonomous, may be proactive | Usually no direct contact with the environment |
| One thread of control in the simple case | Own thread of control | Normally does not cooperate socially |

**Generic multi-agent system:** agents, environment, interaction protocol, organisation, directory services. FIPA platforms have an agent management system, a *directory facilitator* (yellow pages) and a message transport.

**Agent message:** a *performative* (ask, tell, inform, request), sender, receiver, content, language, **ontology**. A common ontology gives the terms the same meaning for both agents. **Development tools:** JADE, Jason, NetLogo, Repast.

**Semantic Web:** data with machine-readable meaning. Layers: URI, XML, **RDF** (subject, predicate, object triples), RDFS, **OWL** (ontologies), rules, proof, trust. Query language: **SPARQL**.

**Fuzzy additions**

- **Membership functions:** triangular (a, b, c), trapezoidal, Gaussian, sigmoid. Triangular at x between a and b: (x − a)/(b − a). *Example:* (10, 20, 40): μ(15) = **0.5**, μ(30) = (40 − 30)/20 = **0.5**.
- **Linguistic variable:** a variable whose values are words, such as temperature = {cold, warm, hot}. *Hedges:* very, more or less.
- **Rule:** IF temperature is high AND humidity is low THEN fan is fast. AND is min, OR is max; the *firing strength* cuts (Mamdani) the output set; the cut sets are joined by max.
- **Implication:** Mamdani min(a, b); Zadeh max(min(a, b), 1 − a); Lukasiewicz min(1, 1 − a + b).
- **Extension principle** carries an ordinary function over to fuzzy inputs: if several x give the same y, take the maximum membership.
- **Fuzzy relation properties:** reflexive μ(x, x) = 1; symmetric; max-min transitive. All three: *similarity* relation.

**Solving a problem with a GA:** maximise f(x) = x² for x from 0 to 31. Encode x in 5 bits. Population 01101 (13), 11000 (24), 01000 (8), 10011 (19). Fitness 169, 576, 64, 361, total 1170. Selection probability of 24: 576/1170 = **0.49**. Crossover after bit 4 of 01101 and 11000 gives 01100 (12) and **11001 (25)**, better than both parents.

**Multi-layer perceptron:** input, one or more hidden layers with non-linear activation, output. **Backpropagation:** forward pass, error, backward pass, update. For an output sigmoid unit δ = (t − y)y(1 − y); for a hidden unit δ = h(1 − h)Σδw. *Momentum* smooths updates. Without non-linear activation, many layers equal a single linear layer. *Vanishing gradients* slow learning in deep sigmoid networks.

**XOR with a hidden layer:** h₁ = OR(x₁, x₂), h₂ = AND(x₁, x₂), y = h₁ AND NOT h₂.

**Hopfield example.** Store (1, −1, 1): w₁₂ = −1, w₁₃ = 1, w₂₃ = −1, zero diagonal. Start at (1, 1, 1) and update unit 2: net = −1 − 1 = −2, so it becomes −1 and the stored pattern is recalled.

### Comparison to remember

| Fuzzy membership | Probability |
|---|---|
| Degree of belonging | Chance of an event |
| Need not sum to 1 | Sums to 1 |

### Formulas

- A*: f(n) = g(n) + h(n)
- Q-learning: Q(s,a) ← Q(s,a) + α[r + γ max Q(s',a') − Q(s,a)]
- MYCIN, both positive: CF = CF₁ + CF₂(1 − CF₁)
- Centroid (discrete): Σxμ(x)/Σμ(x)
- Bayes: P(H|E) = P(E|H)P(H)/P(E)

### Solved examples

**1. A\*.** S→A 1, S→B 4, A→B 2, A→G 12, B→G 5; h(A) = 7, h(B) = 5. f(A) = 8, f(B) = 9. Expand A: B with g = 3, f = 8; G with f = 13. Expand B: G with g = **8**. Path **S-A-B-G**.

**2. Minimax.** MIN nodes with leaves (3, 12, 8), (2, 4, 6), (14, 5, 2): values 3, 2, 2. MAX = **3**. Alpha-beta (left to right) prunes **4 and 6** in the second node, because 2 ≤ α = 3.

**3. Fuzzy sets.** A = {0.2/a, 0.7/b, 1/c}, B = {0.5/a, 0.4/b, 0.3/c}. Union {0.5, 0.7, 1}; intersection {0.2, 0.4, 0.3}; A' = {0.8, 0.3, 0}.

**4. Max-min.** R = [0.6 0.3], S = [0.5, 0.8]ᵀ: max(min(0.6,0.5), min(0.3,0.8)) = max(0.5, 0.3) = **0.5**.

**5. Centroid.** Points 10, 20, 30 with μ 0.2, 0.6, 0.2: (2 + 12 + 6)/1 = **20**.

**6. Roulette.** Fitness 20, 30, 50: probabilities 0.2, 0.3, **0.5**. In a population of 4, expected copies 0.8, 1.2, 2.

**7. Crossover** after bit 3 of 110|101 and 001|011: **110011** and **001101**.

**8. Schema** 1**0*1: order **3**, defining length 6 − 1 = **5**.

**9. Perceptron.** w = (0.5, 0.5), threshold 0.8. Inputs 00, 01, 10 give 0, 0.5, 0.5 (off); 11 gives 1 (on). It is **AND**.

**10. Metrics.** TP 40, FP 10, FN 20, TN 30: precision 0.8, recall 0.667, F1 = **0.727**, accuracy 0.7.

**11. CNN.** 32 × 32 input, 5 × 5 filter, padding 0, stride 1: (32 − 5)/1 + 1 = **28**.

### Common traps

- Admissible = never *over*estimates.
- Alpha-beta changes the work, not the answer.
- Greedy best-first is not the same as A*.
- Fuzzy is not probabilistic.
- Mutation in a GA is rare; a high rate makes it random search.
- The delta rule uses the net input before thresholding; the perceptron rule uses the final output.

### Memory aids

- **PEAS** for agents. **BDI** for deliberative agents.
- **F**orward: from **F**acts. **B**ackward: from the goal **B**ack.

### Quick revision

- IDDFS: BFS completeness with DFS memory.
- A* with admissible h: optimal (tree search).
- Prune when α ≥ β.
- STRIPS: preconditions, add, delete.
- Fuzzy union max, intersection min.
- XOR needs a hidden layer.
- SOM unsupervised; Hopfield associative memory.
- GA: selection, crossover, mutation.

## Unit test

25 original questions on the whole unit. Give yourself 30 minutes. They are not previous-year questions.

**Q1.** A heuristic h is admissible if, for every node, it

- (A) Equals zero only at the start
- (B) Always equals the true cost
- (C) Never overestimates the true cost to the goal
- (D) Never underestimates the true cost to the goal

**Q2.** Which search combines memory use proportional to depth with completeness for a finite branching factor?

- (A) Breadth-first search
- (B) Iterative deepening depth-first search
- (C) Uniform cost search
- (D) Depth-first search

**Q3.** In A\* search, h(n) = 0 for all nodes makes it behave as

- (A) Depth-first search
- (B) Greedy best-first search
- (C) Uniform cost search
- (D) Hill climbing

**Q4.** A MAX node has three MIN children with leaf values (5, 9), (4, 7) and (8, 6). The minimax value is

- (A) 5
- (B) 9
- (C) 4
- (D) 6

**Q5.** In alpha-beta pruning, a branch is cut when

- (A) α = 0 only
- (B) α + β = 0
- (C) α < β
- (D) α ≥ β

**Q6.** **Assertion (A):** Alpha-beta pruning returns the same root value as minimax.<br>
**Reason (R):** It ignores only those branches that cannot influence the final decision.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

**Q7.** **Assertion (A):** A single-layer perceptron can learn the XOR function.<br>
**Reason (R):** A single-layer perceptron can represent only linearly separable functions.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

**Q8.** Match the knowledge representation with its feature.<br>
I. Frame, II. Script, III. Semantic network, IV. Production rule<br>
a. IF-THEN, b. Slots and fillers, c. Stereotyped sequence of events, d. Nodes and labelled links

- (A) I-d, II-c, III-b, IV-a
- (B) I-b, II-c, III-a, IV-d
- (C) I-c, II-b, III-d, IV-a
- (D) I-b, II-c, III-d, IV-a

**Q9.** Memberships of x in fuzzy sets A and B are 0.3 and 0.8. The membership in A ∩ B' (standard operations) is

- (A) 0.24
- (B) 0.3
- (C) 0.8
- (D) 0.2

**Q10.** For a fuzzy set, the set of elements with membership exactly 1 is the

- (A) Support
- (B) Core
- (C) Boundary
- (D) Crossover set

**Q11.** R = [0.4 0.9] and S = [0.7; 0.6] (a column). The max-min composition R∘S is

- (A) 0.7
- (B) 0.4
- (C) 0.6
- (D) 0.54

**Q12.** Four chromosomes have fitness 10, 30, 40 and 20. In roulette-wheel selection, the probability of the third is

- (A) 0.4
- (B) 0.04
- (C) 0.3
- (D) 0.25

**Q13.** The order and defining length of the schema \*1\*0\*1\* are

- (A) 7 and 4
- (B) 3 and 5
- (C) 3 and 4
- (D) 4 and 3

**Q14.** The main purpose of mutation in a genetic algorithm is to

- (A) Compute fitness
- (B) Sort the population
- (C) Remove the best individual
- (D) Maintain diversity

**Q15.** Kohonen's self-organising map uses

- (A) Supervised error correction
- (B) Rule-based inference
- (C) Unsupervised competitive learning
- (D) Reinforcement by reward

**Q16.** The derivative of the sigmoid function f(x) can be written as

- (A) 1 if x > 0, otherwise 0
- (B) f(x)(1 - f(x))
- (C) 1 - f(x)²
- (D) f(x)²

**Q17.** A classifier has TP = 30, FP = 20, FN = 10. Precision and recall are

- (A) 0.60 and 0.75
- (B) 0.50 and 0.75
- (C) 0.60 and 0.67
- (D) 0.75 and 0.60

**Q18.** In a STRIPS action, facts that become false after the action are in the

- (A) Add list
- (B) Delete list
- (C) Precondition list
- (D) Goal stack

**Q19.** The Sussman anomaly shows a weakness of

- (A) Alpha-beta pruning
- (B) Perceptron learning
- (C) Planning that treats interacting subgoals one after another
- (D) Fuzzy defuzzification

**Q20.** Working out that "Can you pass the salt?" is a request and not a question about ability belongs to

- (A) Pragmatics
- (B) Phonology
- (C) Morphology
- (D) Syntax

**Q21.** Inference that starts from a hypothesis and searches for supporting facts is

- (A) Unification
- (B) Backward chaining
- (C) Forward chaining
- (D) Hill climbing

**Q22.** Arrange the steps of a basic genetic algorithm.<br>
A. Crossover, B. Fitness evaluation, C. Initial population, D. Mutation, E. Selection

- (A) C, B, E, A, D
- (B) C, B, A, E, D
- (C) B, C, E, A, D
- (D) C, E, B, A, D

**Q23.** Which statements about a Hopfield network are correct?<br>
I. The weights are symmetric.<br>
II. It can act as an associative memory.<br>
III. It is trained with labelled outputs by backpropagation.

- (A) I and III only
- (B) II and III only
- (C) I, II and III
- (D) I and II only

**Q24.** Two rules support a conclusion with certainty factors 0.6 and 0.5. The combined MYCIN certainty factor is

- (A) 0.30
- (B) 0.55
- (C) 1.10
- (D) 0.80

**Q25.** The BDI agent architecture is based on

- (A) Bias, data and inputs
- (B) Behaviour, decision and imitation
- (C) Beliefs, desires and intentions
- (D) Branch, depth and iteration

### Answer key

<details>
<summary>Show answers</summary>

1. **(C)** Overestimation may hide the optimal path. An exact heuristic is admissible, but equality is not required.
2. **(B)** BFS and uniform cost need much memory; plain DFS may never end in an infinite branch.
3. **(C)** f reduces to g. Greedy search uses only h.
4. **(D)** MIN values are 5, 4 and 6; MAX selects 6.
5. **(D)** At that point the opponent already has a better alternative, so the rest cannot matter.
6. **(A)** R is exactly the reason the value remains unchanged.
7. **(D)** XOR is not linearly separable, so A is false and R explains why.
8. **(D)** Frames hold structured objects and scripts describe event sequences.
9. **(D)** B' = 0.2 and min(0.3, 0.2) = 0.2.
10. **(B)** Support includes every element with membership above 0. Crossover is at 0.5.
11. **(C)** max(min(0.4,0.7), min(0.9,0.6)) = max(0.4, 0.6) = 0.6. Max-product gives 0.54.
12. **(A)** 40/100. The value 0.25 would be uniform selection.
13. **(C)** Fixed positions are 2, 4 and 6, so the order is 3 and the defining length 6-2 = 4.
14. **(D)** It introduces new material and helps escape local optima.
15. **(C)** The winning neuron and neighbours are updated without target outputs.
16. **(B)** 1 - f² is for tanh and the 0/1 step is for ReLU.
17. **(A)** 30/50 and 30/40. Interchanging the denominators reverses them.
18. **(B)** The add list contains the facts that become true.
19. **(C)** Achieving one subgoal undoes another, so interleaving is required.
20. **(A)** Pragmatics studies meaning in context of use. Syntax concerns structure.
21. **(B)** Forward chaining starts from known facts.
22. **(A)** Fitness must be known before selection, and crossover precedes mutation.
23. **(D)** It commonly stores patterns with a Hebbian rule, not by backpropagation.
24. **(D)** 0.6 + 0.5(1-0.6) = 0.8. Simple addition gives an impossible 1.1.
25. **(C)** Beliefs are information, desires goals and intentions committed plans.

</details>
