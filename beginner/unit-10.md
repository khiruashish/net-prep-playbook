# Unit 10 from zero: Artificial Intelligence

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/10-artificial-intelligence.md)

## Approaches to AI

*What it means for a machine to be intelligent: Turing test, agents*

**Artificial intelligence (AI)** makes machines do things that need intelligence in people: seeing, planning, understanding language.

**Four views:** thinking like people, acting like people, thinking logically, acting logically. Modern AI mostly follows the last: a **rational agent** does what is expected to give the best result.

**Turing test (1950):** if a judge chatting by text cannot tell the machine from a person, the machine passes.

**Weak (narrow) AI** does one job, such as chess. **Strong (general) AI** would do anything a person can; it does not exist yet as an agreed fact.

An **agent** senses its surroundings and acts. A robot vacuum senses dirt and moves.

**PEAS** describes the job: performance measure, environment, actuators, sensors.

**Worked example.** Self-driving taxi. Performance: safe, quick, legal. Environment: roads, people. Actuators: steering, brakes. Sensors: cameras, GPS.

**Kinds of agents, simple to advanced:**

- **Simple reflex:** if this, do that.
- **Model-based:** remembers what it cannot see now.
- **Goal-based:** plans to reach a goal.
- **Utility-based:** chooses the best among many ways.
- **Learning:** improves with experience.

**Kinds of environments:** fully or partly **observable**, **deterministic** or **stochastic** (chance), **static** or **dynamic**, **discrete** or **continuous**, **single** or **multi-agent**. Chess without a clock is observable, deterministic, static and multi-agent.

**Exam tip.** "Rational" does not mean "perfect". It means best given what is known.

**Quick check.** A thermostat that turns on below 20° is which agent?

<details>
<summary>Show the answer</summary>

Simple reflex.

</details>

## Problem solving and search

*Finding a route to the goal: state space, heuristics, A\*, hill climbing, min-max, alpha-beta*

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

## Knowledge representation

*Storing facts so a machine can reason: logic, semantic networks, frames, production rules*

To reason, a machine must store facts in a useful form.

- **Propositional logic:** whole statements, true or false.
- **Predicate (first-order) logic:** objects, properties and "for all / there exists". ∀x Human(x) → Mortal(x).
- **Semantic network:** dots and arrows: Canary —is-a→ Bird —can→ Fly. Properties are inherited.
- **Frame:** a form with slots. Car: wheels = 4, colour = red. Slots may have default values.
- **Script:** the usual order of events, such as eating at a restaurant.
- **Conceptual dependency:** the meaning of sentences using a few basic acts (ATRANS = give, PTRANS = move).
- **Production rules:** IF fever AND cough THEN maybe flu.

**Reasoning:** **forward chaining** goes from facts to conclusions (data-driven). **Backward chaining** starts from the goal and looks for support (goal-driven; Prolog).

**Resolution:** a single rule for proof by contradiction. Turn everything into OR clauses, add the opposite of what you want, and look for an empty clause.

**Worked example.** Prove Q from P and P → Q. Clauses: P, ¬P ∨ Q, and the opposite ¬Q. P with ¬P ∨ Q gives Q. Q with ¬Q gives nothing left: proved.

**Unification** makes two expressions equal: Loves(x, Ravi) and Loves(Sita, y) match with x = Sita, y = Ravi.

**Uncertain knowledge:** **Bayesian networks** (chances between linked facts), certainty factors, **non-monotonic logic** (a new fact can cancel an old conclusion: birds fly, but penguins do not).

**Expert system:** knowledge base + inference engine + explanation part.

**Exam tip.** "Is-a" links classes; "instance-of" links one object to its class.

**Quick check.** A doctor checks symptoms to confirm a suspected illness. Which chaining?

<details>
<summary>Show the answer</summary>

Backward.

</details>

## Planning

*Choosing a series of actions to reach a goal*

**Planning** finds a list of actions that leads from the present to a goal. Search looks at whole states; planning looks at what each action needs and changes.

**STRIPS** describes an action in three parts:

- **Preconditions:** what must be true first.
- **Add list:** what becomes true.
- **Delete list:** what stops being true.

**Worked example.** Blocks world, action Stack(A, B). Preconditions: holding A, B is clear. Add: A on B, hand empty, A clear. Delete: holding A, B clear.

**Worked example.** Goal: A on B. Start: both on the table, hand empty. Plan: PickUp(A), Stack(A, B).

**Ways to plan:**

- **Forward (progression):** begin at the start and apply actions.
- **Backward (regression):** begin at the goal and ask what is needed.
- **Goal stack planning:** keep unfinished goals on a stack.
- **Partial-order (non-linear) planning:** fix the order only where necessary. Socks before shoes, but left or right first does not matter. This is the **least commitment** idea.
- **Hierarchical planning:** first the big steps, then the details.
- **Reactive planning:** decide while acting, when the world keeps changing.

**Sussman anomaly:** a blocks problem in which finishing one goal undoes the other. It shows why goals cannot always be handled one after another.

**Threat:** an action that spoils something another action needs. Fix by moving it earlier (**demotion**) or later (**promotion**).

**Frame problem:** how to state everything that does **not** change. STRIPS handles it by assuming only listed things change.

**Conditional planning** prepares for "if it rains". **Replanning** makes a new plan when something goes wrong.

**Exam tip.** STRIPS: Stanford Research Institute Problem Solver. PDDL is the common planning language.

**Quick check.** Getting dressed with socks and shoes in any left/right order suits which planning?

<details>
<summary>Show the answer</summary>

Partial-order.

</details>

## Natural language processing

*Working with human language: grammar, parsing, meaning*

**Natural language processing (NLP)** helps computers work with human language: translation, chatbots, voice assistants. **NLU** is understanding, **NLG** is producing.

**It is hard because of ambiguity.** "I saw the man with the telescope": who has the telescope?

**Levels:**

- **Phonology:** sounds.
- **Morphology:** parts of words: un + happy + ness.
- **Lexical:** word meaning and type (noun, verb).
- **Syntactic:** grammar and sentence structure.
- **Semantic:** meaning of the sentence.
- **Discourse:** links between sentences. In "Ravi came. He sat", who is he?
- **Pragmatic:** real intention. "Can you pass the salt?" is a request.

**Grammar for language:** S → NP VP, NP → Det N, VP → V NP. A **parser** builds the tree.

**Worked example.** "The boy ate the apple": NP (the boy) + VP (ate + NP (the apple)).

**Common steps:** **tokenization** (split into words), **stop-word removal** (the, is), **stemming** (studies → studi) or **lemmatization** (studies → study), **part-of-speech tagging**, **named entity recognition**.

**Kinds of grammar and parsing:** context-free, **transition networks (ATN)**, **case grammar** (who did what to whom), top-down and bottom-up, **chart parsing** (stores partial results).

**Language model:** guesses the next word. A **bigram** looks at one word before: P(tea | drink) = count(drink tea) ÷ count(drink).

**Worked example.** "drink" appears 20 times and "drink tea" 8 times: P = 0.4.

**TF-IDF** marks words that are frequent in one document but rare in others.

**Exam tip.** Bank (river or money) is lexical ambiguity. The telescope sentence is syntactic ambiguity.

**Quick check.** Deciding that "Can you open the window?" is a request belongs to which level?

<details>
<summary>Show the answer</summary>

Pragmatic.

</details>

## Multi-agent systems

*Several agents that talk, bargain and cooperate*

A **multi-agent system** has several agents that each decide for themselves and work, or compete, in one place. Examples: delivery robots in a warehouse, or buyers and sellers in an online auction.

**An intelligent agent is:** **autonomous** (acts by itself), **reactive** (answers changes), **proactive** (follows goals) and **social** (talks to others).

**Why several?** The work is spread out, faster, and continues if one fails.

**Talking:** agents use a common language. **KQML** and **FIPA-ACL** have message types such as inform, request, propose, accept, refuse. An **ontology** gives shared meaning to the words, so both mean the same by "price".

**Working together:**

- **Contract net:** a manager announces a task, agents make offers, the best gets the work. Like calling for quotations.
- **Blackboard:** everyone writes and reads on one shared board.
- **Voting** and **coalitions.**

**Bargaining and competing:**

- **Auctions:** **English** (price rises), **Dutch** (price falls), **first-price sealed**, **Vickrey** (highest wins but pays the second price, so telling the truth is best).
- **Nash equilibrium:** nobody gains by changing alone.

**Worked example.** Vickrey auction with bids 100, 90, 70: the first bidder wins and pays 90.

**Worked example.** Prisoner's dilemma: both staying silent is better together, but each gains by confessing whatever the other does. So both confess, and that is the Nash equilibrium.

**Agent designs:** **deliberative** (thinks with a model), **reactive** (simple rules, no model), **hybrid**. **BDI** means beliefs (what I know), desires (what I want), intentions (what I decided to do).

**Semantic web:** web data with meaning for machines, using RDF and OWL.

**Exam tip.** Agents differ from objects: an object does what it is told; an agent may refuse.

**Quick check.** In BDI, "I have decided to take the 5 pm bus" is which part?

<details>
<summary>Show the answer</summary>

Intention.

</details>

## Fuzzy sets

*Truth in between, like “fairly tall”: membership, operations, fuzzy rules, defuzzification*

In ordinary sets, you are in or out. Life is softer: is 5′9″ tall? **Fuzzy sets** give a **membership** between 0 and 1. A person may be "tall" to the degree 0.7.

**It is not probability.** A 0.7 membership says how well the word fits, not how likely it is.

**Operations** (Zadeh):

- **Union (OR):** take the larger.
- **Intersection (AND):** take the smaller.
- **Complement (NOT):** 1 − value.

**Worked example.** A = {0.2/x, 0.7/y}, B = {0.5/x, 0.4/y}. A ∪ B = {0.5/x, 0.7/y}. A ∩ B = {0.2/x, 0.4/y}. A′ = {0.8/x, 0.3/y}.

Here A ∪ A′ is not everything: 0.7 OR 0.3 is 0.7, not 1. The "in or out" law fails.

**Words to know:**

- **Support:** items with membership above 0. **Core:** membership exactly 1. **Height:** the largest membership; if it is 1, the set is **normal**.
- **α-cut:** items with membership at least α. A **strong** α-cut needs more than α.

**Worked example.** C = {0.1/a, 0.5/b, 0.8/c, 1/d}. The 0.5-cut is {b, c, d}. The strong 0.5-cut is {c, d}.

**Hedges:** "very" squares the value (0.8 becomes 0.64). "Somewhat" takes the square root.

**Membership shapes:** triangle, trapezium, bell.

**Fuzzy system, as in a washing machine or AC:** **fuzzify** (28° is 0.6 warm) → **apply rules** (IF warm THEN fan medium) → combine → **defuzzify** to one number. Common method: **centroid** (centre of the area); also mean of maxima.

**Mamdani** has fuzzy outputs; **Sugeno** has formula outputs.

**Fuzzy relation composition (max-min):** for each path take the smaller, then choose the largest.

**Exam tip.** De Morgan's laws still hold for fuzzy sets. A ∩ A′ = ∅ does not.

**Quick check.** Membership of "tall" is 0.6. What is "very tall"?

<details>
<summary>Show the answer</summary>

0.36.

</details>

## Genetic algorithms

*Improving answers as nature does: encoding, fitness, selection, crossover, mutation*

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

## Artificial neural networks

*Simple units that learn from examples: perceptron, layers, supervised and unsupervised learning*

An **artificial neural network (ANN)** is inspired by brain cells. It is made of simple units that learn from examples.

**One neuron:** multiply each input by a **weight** (importance), add them and a **bias**, then pass through an **activation function**.

**Worked example.** Inputs 1 and 0, weights 0.6 and 0.4, bias −0.5: total = 0.6 − 0.5 = 0.1. A step function gives 1, because 0.1 is above 0.

**Activation functions:** **step** (0 or 1), **sigmoid** 1/(1 + e⁻ˣ) (between 0 and 1), **tanh** (−1 to 1), **ReLU** (0 for negatives, otherwise x).

**Perceptron:** a single neuron. It can learn AND and OR, but **not XOR**, because one straight line cannot separate XOR's answers (it is not **linearly separable**).

**Worked example.** Perceptron rule: new w = old w + η × (target − output) × input. With w = 0.3, η = 0.1, target 1, output 0, input 1: new w = 0.4.

**Multilayer network:** input layer, **hidden** layers, output layer. It can learn XOR. It is trained by **backpropagation**: find the error at the output, send it backwards, and adjust the weights by **gradient descent**.

**Worked example.** Layers of 3, 4 and 2: weights = 3 × 4 + 4 × 2 = 20, biases = 4 + 2 = 6, total 26.

**Ways of learning:**

- **Supervised:** examples with answers.
- **Unsupervised:** no answers; find groups. **Kohonen's self-organising map**, competitive learning.
- **Reinforcement:** rewards and penalties.

**Hebbian learning:** units that fire together strengthen their link.

**Network kinds:** **feedforward**, **recurrent** (has loops and memory), **Hopfield** (stores patterns; symmetric weights), **CNN** (pictures).

**Overfitting:** learns the examples by heart and does badly on new ones. Use more data, stop early, or simplify the network.

**Exam tip.** A Hopfield network of n units reliably stores about 0.138 n patterns.

**Quick check.** Can a single-layer perceptron learn XOR?

<details>
<summary>Show the answer</summary>

No. It needs a hidden layer.

</details>

[Previous unit](unit-09.md)
