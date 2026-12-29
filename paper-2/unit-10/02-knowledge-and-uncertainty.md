# Knowledge representation and uncertainty

[Back to Unit 10](../10-artificial-intelligence.md)

**Syllabus covered:** logic; semantic networks; frames; rules; scripts; conceptual dependency; ontologies; expert systems; handling uncertainty.

## Ways to store knowledge

**Start here.** Data: 39. Information: body temperature 39 °C. Knowledge: above 38 is fever, so check for infection. A program needs a form in which it can *reason* with such knowledge.

| Form | Looks like | Good for |
|---|---|---|
| Logic | ∀x (Bird(x) → Flies(x)) | Exact proof |
| Rules | IF fever AND rash THEN measles | Experts' know-how |
| Semantic network | Nodes and links | Inheritance |
| Frame | Slots and values | Typical objects |
| Script | A usual series of events | Stories |
| Conceptual dependency | A few basic acts | Meaning of sentences |
| Ontology | Shared vocabulary with relations | Exchange between systems |

### Logic

Prove by **resolution**: negate the goal, change to clauses, resolve until nothing is left. See [Logic](../unit-01/01-mathematical-logic.md).

**Unification** makes two expressions equal: Knows(Asha, x) and Knows(y, Ravi) with {y/Asha, x/Ravi}. Knows(x, x) with Knows(Asha, Ravi) fails.

### Semantic network

```mermaid
flowchart LR
  T[Tweety] -->|is a| C[Canary]
  C -->|kind of| B[Bird]
  B -->|has| W[Wings]
  B -->|can| F[Fly]
  P[Penguin] -->|kind of| B
  P -->|cannot| F
```

Tweety *inherits* wings from Bird. Penguin **overrides** "can fly". This is *non-monotonic* reasoning: a new fact can withdraw an old conclusion.

### Frame, script, conceptual dependency

| Frame: Hotel room | Value |
|---|---|
| is a | Room |
| Bed | default 1 |
| Rent | *if needed:* look up the season |

A frame resembles a Java class with default values and getters. *If-needed* and *if-added* procedures are called **demons**.

**Script: restaurant** (Schank and Abelson). *Props* table, menu; *roles* customer, waiter; *entry conditions* hungry, has money; *scenes* enter, order, eat, pay; *results* not hungry, less money. So a program can answer "Did he pay?" though the story did not say it.

**Conceptual dependency** (Schank): sentences with one meaning get one form.

| Act | Meaning |
|---|---|
| ATRANS | Transfer of ownership: give, buy |
| PTRANS | Change of place: go |
| MTRANS | Transfer of information: tell |
| PROPEL | Push |
| INGEST | Eat, drink |
| MBUILD | Make a new thought |

"Asha gave Ravi a book" and "Ravi received a book from Asha" are both **ATRANS**.

**Ontology:** classes, properties, relations and rules that a field agrees on. Languages: RDF, OWL.

## Rules and chaining

| | Forward chaining | Backward chaining |
|---|---|---|
| Starts from | Facts (*data-driven*) | Goal (*goal-driven*) |
| Good for | Monitoring, planning | Diagnosis |
| Example | CLIPS, Drools | **Prolog**, MYCIN |

**Worked example.** R1: A ∧ B → C. R2: C → D. R3: E → F. Facts A, B.

- Forward: R1 gives C, R2 gives D. All possible results appear.
- Backward for D: needs C (R2); C needs A and B (R1); both are facts. R3 is never looked at.

**Conflict resolution** when several rules fit: priority, the most specific, the most recent. The **Rete** algorithm makes matching fast.

## Expert systems

```mermaid
flowchart LR
  E[Expert] --> K[Knowledge engineer] --> KB[(Knowledge base)]
  KB <--> I[Inference engine]
  I <--> W[(Working memory)]
  I <--> U[User interface] <--> P[User]
  I --> X[Explanation: why and how]
```

| System | Field |
|---|---|
| DENDRAL | Chemical structure |
| **MYCIN** | Blood infections |
| PROSPECTOR | Minerals |
| XCON (R1) | Computer configuration |

A **shell** is an expert system without knowledge (EMYCIN). Gathering the knowledge is the *bottleneck*.

## Uncertainty

### Probability and Bayesian networks

Bayes' theorem is in [Unit 1](../unit-01/03-counting-induction-probability.md). A **Bayesian network** is a graph *without cycles*. Each node depends only on its parents.

```mermaid
flowchart TD
  R["Rain 0.2"] --> W[Wet grass]
  S["Sprinkler 0.1"] --> W
```

> P(R, S, W) = P(R) · P(S) · P(W given R, S)

**Numbers to store** (true/false nodes): 2^(parents) for each. Here 1 + 1 + 4 = **6**, against 2³ − 1 = 7 for the full table. For 30 nodes with up to 5 parents: 960 against more than a thousand million.

### Certainty factors (MYCIN)

From −1 (surely false) to +1 (surely true).

- A rule's result: CF(condition) × CF(rule). AND = minimum, OR = maximum.
- Two rules for the same result, both positive: CF₁ + CF₂(1 − CF₁).

*Example.* 0.6 and 0.5: 0.6 + 0.5 × 0.4 = **0.8**.

### Dempster-Shafer

It separates "not known" from "false". **Belief** ≤ probability ≤ **plausibility**, and Pl(A) = 1 − Bel(not A). If a witness who is 70% reliable says "yes", Bel(yes) = 0.7 and Bel(no) = **0**, not 0.3.

**Fuzzy logic** deals with *vague* words, not with chance: see [Fuzzy sets](04-fuzzy-and-genetic.md).

## Check yourself

1. Which act stands for "He told her the news"?
2. Combine certainty factors 0.4 and 0.5.
3. Which chaining does Prolog use?
4. A Boolean node has 3 Boolean parents. How many numbers does its table need?

<details>
<summary>Show answers</summary>

1. **MTRANS**.
2. **0.7**.
3. **Backward**.
4. **8**.

</details>
