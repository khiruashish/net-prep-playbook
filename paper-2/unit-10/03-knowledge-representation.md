# Knowledge representation

[Unit 10: Artificial Intelligence](../10-artificial-intelligence.md)

*Storing facts so a machine can reason: logic, semantic networks, frames, production rules*

**Exam weight:** 28 questions in 12 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

How would you tell a computer that birds usually fly but penguins do not? Facts must be put into a form with which it can think. That is knowledge representation.

### Words you need first

| Word | Meaning |
|---|---|
| **Fact** | a statement about the world |
| **Rule** | if ... then |
| **Inference** | getting new facts |
| **Inheritance** | taking properties from above |
| **Ontology** | agreed words and their relations |

### The whole picture

```mermaid
flowchart BT
T[Tweety] -->|is a| C[Canary]
C -->|is a| B[Bird]
B -->|is an| A[Animal]
B -.->|can| F[Fly]
```

### Logic: the basics

Facts as formulas: Bird(tweety).

**Advantages**

- Exact; safe conclusions

**Disadvantages and limits**

- Poor with "usually" and "perhaps"

### Semantic networks

A picture of things and links such as "is a" and "has".

**Advantages**

- Natural, easy to see

**Disadvantages and limits**

- Meaning of links is not fixed
- Exceptions are difficult

### Frames

A form with slots: Bird: wings = 2, flies = yes (unless told otherwise).

**Advantages**

- Default values, everything in one place

**Disadvantages and limits**

- No standard way of reasoning

### Rules

IF fever AND cough THEN perhaps flu. Forward chaining: from facts to conclusion. Backward chaining: from a question to the facts.

**Advantages**

- Easy to add and to explain

**Disadvantages and limits**

- Many rules may conflict

### Scripts

The usual order of events: restaurant: enter, order, eat, pay, leave.

**Advantages**

- Fills in what was not said

**Disadvantages and limits**

- Fits only standard situations

### Conceptual dependency

Reduces sentences to a few basic actions, so different words with one meaning look alike.

**Example:** "Give", "sell" and "present" are all a transfer of possession (ATRANS).

**Disadvantages and limits**

- Much work even for simple sentences

### Ontologies

A shared dictionary with classes, properties and relations.

**Where it is used**

- Medicine, Semantic Web, agents

### Expert systems: the basics

A program with the knowledge of an expert: knowledge base, inference engine, explanation, user interface.

```mermaid
flowchart LR
U[User] <--> I[User interface] <--> E[Inference engine] <--> K[(Knowledge base)]
X[Expert] --> K
```

**Advantages**

- Always there, never tired, explains itself

**Disadvantages and limits**

- Narrow; knowledge is hard to collect
- No common sense

**Where it is used**

- Diagnosis (MYCIN), repair, loans

### Handling uncertainty: the basics

Probability and Bayes, certainty factors, fuzzy logic, Dempster-Shafer.

**Example:** "80% sure that it is flu."

**Advantages**

- Useful advice from incomplete facts

**Disadvantages and limits**

- The numbers are hard to get

**Where it is used**

- Diagnosis, weather, fault finding

## Learn

### The basics

To reason, a machine must store facts in a useful form.

```mermaid
flowchart LR
  R["Knowledge forms"] --> N0["Logic"]
  R --> N1["Rules: if, then"]
  R --> N2["Semantic network"]
  R --> N3["Frames and scripts"]
```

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

**Asked in:** [December 2024](../../previous-papers/2024.md?id=december-2024) Q49.

### From English to logic

| English | Logic |
|---|---|
| All dogs are animals | ∀x Dog(x) → Animal(x) |
| Some birds cannot fly | ∃x Bird(x) ∧ ¬Fly(x) |
| Everyone has a mother | ∀x ∃y Mother(y, x) |
| Nobody likes taxes | ¬∃x Likes(x, taxes) |

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q99; [November 2020](../../previous-papers/2020.md?id=november-2020) Q37, Q61; [November 2021](../../previous-papers/2021.md?id=november-2021) Q55; [September 2022](../../previous-papers/2022.md?id=september-2022) Q99.

### Models, entailment and logical consequence

A **model** is a row of the truth table where the sentence is true. **KB ⊨ α** (KB entails α) means: α is true in **every** model of KB.

- False ⊨ anything (there are no models to check). Anything ⊨ True.
- α ⊨ β exactly when α → β is valid, and exactly when α ∧ ¬β can never be true.

**Worked example.** With 4 propositions A, B, C, D, how many models has B ∨ C? 16 rows; it is false when B = C = F (4 rows). So **12**.

**Worked example.** "Asha and Ravi are both here" is Here(Asha) ∧ Here(Ravi). Writing ∨ is a common mistake.

**Sound:** proves only true things. **Complete:** can prove every true thing. Resolution is sound and refutation-complete.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q59; [July 2018](../../previous-papers/july-2018-paper-2.md) Q75, Q76, Q77; [November 2020](../../previous-papers/2020.md?id=november-2020) Q62; [December 2024](../../previous-papers/2024.md?id=december-2024) Q45.

### Resolution with clauses, worked

Facts: every student reads. Asha is a student. Show that Asha reads.

1. ¬Student(x) ∨ Reads(x)
2. Student(Asha)
3. Opposite of the goal: ¬Reads(Asha)
4. From 1 and 3 with x = Asha: ¬Student(Asha)
5. From 4 and 2: nothing left. Proved.

**To make clauses:** remove →, push ¬ inside, rename variables, replace ∃ (**Skolemisation**), drop ∀, get CNF. ∃y inside ∀x becomes a function: Mother(f(x), x).

### Horn clauses

A **literal** is a statement or its opposite. A **clause** is literals joined by OR.

| Name | Positive literals | Example |
|---|---|---|
| **Horn clause** | At most one | Any below |
| **Definite clause** | Exactly one | ¬A ∨ ¬B ∨ C, meaning A ∧ B → C |
| **Fact** | Exactly one, nothing else | C |
| **Goal clause** | None | ¬A ∨ ¬B |

With Horn clauses, **forward** and **backward chaining** work in linear time. PROLOG uses definite clauses.

**Worked example.** Facts A, B. Rules A ∧ B → C, C → D. Forward chaining adds C, then D.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q131.

### Generalised modus ponens

Ordinary modus ponens needs exactly the same sentence. The generalised form first finds a fitting **substitution** and then does everything in one step.

**Worked example.** Rule: King(x) ∧ Greedy(x) → Evil(x). Facts: King(John), Greedy(y) (everyone is greedy). With x = John and y = John both conditions fit, so **Evil(John)** follows.

It works with definite clauses, and it is the heart of forward and backward chaining.

**Sound:** derives only sentences that really follow. **Complete:** derives **every** sentence that follows.

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q38.

### Modal logic and referential opacity

Ordinary logic lets you replace a name by another name for the same thing. This fails with "knows" and "believes". Superman is Clark Kent, and Lois **knows** that Superman can fly. It does not follow that she knows that Clark can fly. This is **referential opacity**.

**Modal logic** adds signs for "knows", "necessarily" (□) and "possibly" (◇), so it can handle this.

**Good knowledge representation has:** representational adequacy (can say it), inferential adequacy (can conclude from it), inferential efficiency (quickly) and acquisitional efficiency (easy to add to).

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q30; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q120.

### Building a knowledge base

1. Choose the task and what is inside the domain.
2. Collect the knowledge.
3. Choose the names: constants, functions, predicates (the **vocabulary**).
4. Decide what each symbol means (**intended interpretation**).
5. Write the general rules (**axiomatise** the domain).
6. Add the facts of the present problem.
7. Ask questions and correct mistakes.

**First-order logic symbols:** **constants** (Asha), **variables** (x), **functions** (motherOf(Asha), gives an object), **predicates** (Tall(Asha), gives true or false), connectives, quantifiers.

**Asked in:** December 2024 Q7, Q23 (from an unofficial copy).

### Semantic networks and frames

```mermaid
flowchart BT
  T[Tweety] -->|instance of| C[Canary] -->|is a| B[Bird] -->|is a| A[Animal]
  B -->|has| W[Wings]
  C -->|colour| Y[Yellow]
```

Does Tweety have wings? Follow the links up: yes. This is **inheritance**.

| Frame: Hotel room | |
|---|---|
| Is a | Room |
| Bed | Default: 1 double |
| Phone | If needed: ask the desk |

**If-needed** and **if-added** actions attached to slots are called **demons**.

### Scripts and conceptual dependency

A **script** is a typical story: restaurant = enter, order, eat, pay, leave. If you hear "Ravi paid the bill", you can guess that he ate.

**Conceptual dependency (Schank):** few basic acts, any language.

| Act | Meaning |
|---|---|
| ATRANS | Give something (ownership) |
| PTRANS | Move from place to place |
| MTRANS | Pass information |
| PROPEL | Push |
| INGEST | Eat, drink |
| MBUILD | Think up something new |

"Asha gave Ravi a book" and "Ravi received a book from Asha" have the same form with ATRANS.

### Rules and conflict resolution

A **production system** has rules, a working memory and a control part: **match → choose → act**. If several rules fit, choose by order, most specific, or newest fact. The **Rete** algorithm makes matching quick.

```mermaid
flowchart TD
  F["Forward chaining: facts"] --> G["to conclusions, data-driven"]
  B["Backward chaining: goal"] --> H["to facts, goal-driven"]
```

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q75.

### Ontologies and expert systems

An **ontology** is a shared list of things and relations in a field: "a course has a teacher". **OWL** and **RDF** are its languages.

```mermaid
flowchart LR
  U[User] --> I[Interface] --> E[Inference engine]
  E --- K[Knowledge base]
  E --- X[Explanation]
  P[Expert + knowledge engineer] --> K
```

**MYCIN** (blood infections) used about 450 rules and certainty factors. **DENDRAL** found chemical structures. An expert system **shell** is one with an empty knowledge base. Getting knowledge out of people is the slow part: the **knowledge acquisition bottleneck**.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q79.

### Handling uncertainty

**Certainty factor** from −1 (surely false) to +1 (surely true). Two rules agree with 0.6 and 0.5: joined = 0.6 + 0.5 × (1 − 0.6) = **0.8**.

**Bayesian network:** arrows show influence. Each node stores its chances given its parents.

**Worked example.** Rain (0.2) and Sprinkler (0.1), independent, both cause Wet. The joint chance: P(R, S, W) = P(R) P(S) P(W given R, S). For three yes/no variables the full table needs 7 numbers; this network needs 1 + 1 + 4 = 6. For large networks the saving is huge.

**Dempster-Shafer** keeps "I do not know" apart from "no". **Fuzzy logic** handles vague words. **Non-monotonic logic** allows taking back a conclusion.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q1.

### Reading a joint table; building a knowledge base

| | Late | Not late |
|---|---|---|
| **Rain** | 0.12 | 0.08 |
| **Dry** | 0.16 | 0.64 |

- P(late) = 0.12 + 0.16 = **0.28** (marginal)
- P(rain or late) = 0.12 + 0.08 + 0.16 = **0.36**
- P(rain given late) = 0.12/0.28 ≈ **0.43**

**Building a knowledge base, in order:** choose the task domain → choose atoms for its facts → tell the system what is true (axioms) → ask questions about the intended meaning.

**α ⊨ β** means α **entails** β: β is true in every model of α.

**Dempster-Shafer:** belief in A and belief in not A need not add to 1: Bel(A) + Bel(¬A) **≤ 1**. The rest is "we do not know".

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q100; [December 2019](../../previous-papers/2019.md?id=december-2019) Q58; [November 2021](../../previous-papers/2021.md?id=november-2021) Q56, Q57, Q58, Q59, Q60; [December 2024](../../previous-papers/2024.md?id=december-2024) Q44, Q45; [June 2025](../../previous-papers/2025.md?id=june-2025) Q7.

## Examples

Try each one on paper first, then tap **Show the working**. 40 examples in 2 sets. They are original, not from past papers.

### 20 examples: Does the conclusion follow?

Look for one case where all the known facts are true and the conclusion is false. If there is none, it follows.

**1.** We know: p → q; p. Does q follow?

<details><summary>Show the working</summary>

- Modus ponens.
- In every case where all that we know is true, the conclusion is also true.
- **Yes, it follows**

</details>

**2.** We know: p → q; q. Does p follow?

<details><summary>Show the working</summary>

- Affirming the consequent (a mistake).
- **No.** All that we know is true, but the conclusion is false, when p is false, q is true.

</details>

**3.** We know: p → q; ¬q. Does ¬p follow?

<details><summary>Show the working</summary>

- Modus tollens.
- In every case where all that we know is true, the conclusion is also true.
- **Yes, it follows**

</details>

**4.** We know: p → q; ¬p. Does ¬q follow?

<details><summary>Show the working</summary>

- Denying the antecedent (a mistake).
- **No.** All that we know is true, but the conclusion is false, when p is false, q is true.

</details>

**5.** We know: p ∨ q; ¬p. Does q follow?

<details><summary>Show the working</summary>

- Disjunctive syllogism.
- In every case where all that we know is true, the conclusion is also true.
- **Yes, it follows**

</details>

**6.** We know: p → q; q → r. Does p → r follow?

<details><summary>Show the working</summary>

- Hypothetical syllogism.
- In every case where all that we know is true, the conclusion is also true.
- **Yes, it follows**

</details>

**7.** We know: p ∧ q. Does p follow?

<details><summary>Show the working</summary>

- Simplification.
- In every case where all that we know is true, the conclusion is also true.
- **Yes, it follows**

</details>

**8.** We know: p ∨ q. Does p follow?

<details><summary>Show the working</summary>

- **No.** All that we know is true, but the conclusion is false, when p is false, q is true.

</details>

**9.** We know: p ∨ q; p → r; q → r. Does r follow?

<details><summary>Show the working</summary>

- Proof by cases.
- In every case where all that we know is true, the conclusion is also true.
- **Yes, it follows**

</details>

**10.** We know: p ↔ q; ¬p. Does ¬q follow?

<details><summary>Show the working</summary>

- In every case where all that we know is true, the conclusion is also true.
- **Yes, it follows**

</details>

**11.** We know: p → q; r → q. Does p → r follow?

<details><summary>Show the working</summary>

- **No.** All that we know is true, but the conclusion is false, when p is true, q is true, r is false.

</details>

**12.** We know: p; ¬p. Does q follow?

<details><summary>Show the working</summary>

- Anything follows from facts that contradict each other.
- In every case where all that we know is true, the conclusion is also true.
- **Yes, it follows**

</details>

**13.** We know: ¬(p ∧ q); p. Does ¬q follow?

<details><summary>Show the working</summary>

- In every case where all that we know is true, the conclusion is also true.
- **Yes, it follows**

</details>

**14.** We know: p → (q → r); p; q. Does r follow?

<details><summary>Show the working</summary>

- In every case where all that we know is true, the conclusion is also true.
- **Yes, it follows**

</details>

**15.** We know: p → q; r → s; p ∨ r. Does q ∨ s follow?

<details><summary>Show the working</summary>

- Constructive dilemma.
- In every case where all that we know is true, the conclusion is also true.
- **Yes, it follows**

</details>

**16.** We know: p ∨ q; ¬q ∨ r. Does p ∨ r follow?

<details><summary>Show the working</summary>

- Resolution.
- In every case where all that we know is true, the conclusion is also true.
- **Yes, it follows**

</details>

**17.** We know: p → q. Does ¬p → ¬q follow?

<details><summary>Show the working</summary>

- **No.** All that we know is true, but the conclusion is false, when p is false, q is true.

</details>

**18.** We know: ¬(p ∨ q). Does ¬p follow?

<details><summary>Show the working</summary>

- In every case where all that we know is true, the conclusion is also true.
- **Yes, it follows**

</details>

**19.** We know: p → r; q → r. Does (p ∧ q) → r follow?

<details><summary>Show the working</summary>

- In every case where all that we know is true, the conclusion is also true.
- **Yes, it follows**

</details>

**20.** We know: (p ∧ q) → r. Does p → r follow?

<details><summary>Show the working</summary>

- **No.** All that we know is true, but the conclusion is false, when p is true, q is false, r is false.

</details>

### 20 examples: Unification

Small letters x, y, z, u are variables. Words with a capital letter are fixed. A variable gets the same value everywhere.

**1.** Unify P(x) and P(Asha).

<details><summary>Show the working</summary>

- Use x = Asha
- **Both become P(Asha)**

</details>

**2.** Unify Likes(x, Tea) and Likes(Ravi, y).

<details><summary>Show the working</summary>

- Use x = Ravi, y = Tea
- **Both become Likes(Ravi, Tea)**

</details>

**3.** Unify P(x, x) and P(A, B).

<details><summary>Show the working</summary>

- A and B are different, and neither is a variable.
- **They cannot be unified**

</details>

**4.** Unify P(x, y) and P(y, A).

<details><summary>Show the working</summary>

- Use x = A, y = A
- **Both become P(A, A)**

</details>

**5.** Unify Knows(John, x) and Knows(y, Mother(y)).

<details><summary>Show the working</summary>

- Use y = John, x = Mother(John)
- **Both become Knows(John, Mother(John))**

</details>

**6.** Unify P(x) and P(F(x)).

<details><summary>Show the working</summary>

- x would have to stand for F(x), which has x inside it (occurs check).
- **They cannot be unified**

</details>

**7.** Unify P(F(x), y) and P(F(A), B).

<details><summary>Show the working</summary>

- Use x = A, y = B
- **Both become P(F(A), B)**

</details>

**8.** Unify Q(x, G(x)) and Q(A, y).

<details><summary>Show the working</summary>

- Use x = A, y = G(A)
- **Both become Q(A, G(A))**

</details>

**9.** Unify P(x) and Q(x).

<details><summary>Show the working</summary>

- P(x) and Q(x) are different, and neither is a variable.
- **They cannot be unified**

</details>

**10.** Unify P(x, A) and P(B, y).

<details><summary>Show the working</summary>

- Use x = B, y = A
- **Both become P(B, A)**

</details>

**11.** Unify P(A, x) and P(B, y).

<details><summary>Show the working</summary>

- A and B are different, and neither is a variable.
- **They cannot be unified**

</details>

**12.** Unify P(x, F(y)) and P(G(z), F(A)).

<details><summary>Show the working</summary>

- Use x = G(z), y = A
- **Both become P(G(z), F(A))**

</details>

**13.** Unify Older(Father(y), y) and Older(Father(x), John).

<details><summary>Show the working</summary>

- Use y = John, x = John
- **Both become Older(Father(John), John)**

</details>

**14.** Unify P(x, y, z) and P(A, x, y).

<details><summary>Show the working</summary>

- Use x = A, y = A, z = A
- **Both become P(A, A, A)**

</details>

**15.** Unify P(F(x), x) and P(y, A).

<details><summary>Show the working</summary>

- Use y = F(A), x = A
- **Both become P(F(A), A)**

</details>

**16.** Unify P(x, F(x)) and P(y, y).

<details><summary>Show the working</summary>

- y would have to stand for F(y), which has y inside it (occurs check).
- **They cannot be unified**

</details>

**17.** Unify P(x) and P(x).

<details><summary>Show the working</summary>

- They are already the same, so nothing has to change.
- **Both become P(x)**

</details>

**18.** Unify P(F(G(x))) and P(F(y)).

<details><summary>Show the working</summary>

- Use y = G(x)
- **Both become P(F(G(x)))**

</details>

**19.** Unify R(x, B) and R(A, x).

<details><summary>Show the working</summary>

- B and A are different, and neither is a variable.
- **They cannot be unified**

</details>

**20.** Unify P(A, y, F(y)) and P(z, z, u).

<details><summary>Show the working</summary>

- Use z = A, y = A, u = F(A)
- **Both become P(A, A, F(A))**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Ways to store knowledge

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

#### Logic

Prove by **resolution**: negate the goal, change to clauses, resolve until nothing is left. See [Logic](../unit-01/01-mathematical-logic.md).

**Unification** makes two expressions equal: Knows(Asha, x) and Knows(y, Ravi) with {y/Asha, x/Ravi}. Knows(x, x) with Knows(Asha, Ravi) fails.

#### Semantic network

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

#### Frame, script, conceptual dependency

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

### Rules and chaining

| | Forward chaining | Backward chaining |
|---|---|---|
| Starts from | Facts (*data-driven*) | Goal (*goal-driven*) |
| Good for | Monitoring, planning | Diagnosis |
| Example | CLIPS, Drools | **Prolog**, MYCIN |

**Worked example.** R1: A ∧ B → C. R2: C → D. R3: E → F. Facts A, B.

- Forward: R1 gives C, R2 gives D. All possible results appear.
- Backward for D: needs C (R2); C needs A and B (R1); both are facts. R3 is never looked at.

**Conflict resolution** when several rules fit: priority, the most specific, the most recent. The **Rete** algorithm makes matching fast.

### Expert systems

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

### Uncertainty

#### Probability and Bayesian networks

Bayes' theorem is in [Unit 1](../unit-01/03-counting-and-induction.md). A **Bayesian network** is a graph *without cycles*. Each node depends only on its parents.

```mermaid
flowchart TD
  R["Rain 0.2"] --> W[Wet grass]
  S["Sprinkler 0.1"] --> W
```

> P(R, S, W) = P(R) · P(S) · P(W given R, S)

**Numbers to store** (true/false nodes): 2^(parents) for each. Here 1 + 1 + 4 = **6**, against 2³ − 1 = 7 for the full table. For 30 nodes with up to 5 parents: 960 against more than a thousand million.

#### Certainty factors (MYCIN)

From −1 (surely false) to +1 (surely true).

- A rule's result: CF(condition) × CF(rule). AND = minimum, OR = maximum.
- Two rules for the same result, both positive: CF₁ + CF₂(1 − CF₁).

*Example.* 0.6 and 0.5: 0.6 + 0.5 × 0.4 = **0.8**.

#### Dempster-Shafer

It separates "not known" from "false". **Belief** ≤ probability ≤ **plausibility**, and Pl(A) = 1 − Bel(not A). If a witness who is 70% reliable says "yes", Bel(yes) = 0.7 and Bel(no) = **0**, not 0.3.

**Fuzzy logic** deals with *vague* words, not with chance: see [Fuzzy sets](07-fuzzy-sets.md).

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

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

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Certainty factors.* A rule has the certainty 0.8. Its condition is known with the certainty 0.5. How certain is the conclusion?

- (A) 0.80
- (B) 0.50
- (C) 0.90
- (D) 0.40

<details><summary>Show answer</summary>

**(D)** 0.40

The factor of the condition is multiplied by the factor of the rule: 0.5 × 0.8.

</details>

**Q2.** *Two rules agree.* Two rules support the same conclusion with certainty factors 0.6 and 0.5. What is the combined factor?

- (A) 1.10
- (B) 0.30
- (C) 0.80
- (D) 0.55

<details><summary>Show answer</summary>

**(C)** 0.80

For two positive factors: a + b(1 − a) = 0.6 + 0.5 × 0.4 = 0.8. It never goes above 1.

</details>

**Q3.** *Joint table.* P(cold and cough) = 0.06, P(cold, no cough) = 0.02, P(no cold, cough) = 0.09. What is P(cold given cough)?

- (A) 0.75
- (B) 0.06
- (C) 0.40
- (D) 0.15

<details><summary>Show answer</summary>

**(C)** 0.40

P(cough) = 0.06 + 0.09 = 0.15 and 0.06/0.15 = 0.4.

</details>

**Q4.** *English to logic.* Which formula says "Every student likes some subject"?

- (A) ∀x (Student(x) → ∃y (Subject(y) ∧ Likes(x, y)))
- (B) ∃y (Subject(y) ∧ ∀x (Student(x) → Likes(x, y)))
- (C) ∀x (Student(x) ∧ ∃y (Subject(y) → Likes(x, y)))
- (D) ∃x (Student(x) → ∀y (Subject(y) ∧ Likes(x, y)))

<details><summary>Show answer</summary>

**(A)** ∀x (Student(x) → ∃y (Subject(y) ∧ Likes(x, y)))

With ∃y in front, **one** subject would have to be liked by all. With ∧ after ∀x, everything in the world would be a student.

</details>

**Q5.** *Reasoning.* Match each kind with its direction.

| | List I | | List II |
|---|---|---|---|
| **A** | Forward chaining | **I** | Add the opposite and look for a contradiction |
| **B** | Backward chaining | **II** | From an effect to a likely cause |
| **C** | Resolution | **III** | From known facts to new facts |
| **D** | Abduction | **IV** | From the goal back to facts |

Options:

- (A) A-III, B-II, C-I, D-IV
- (B) A-III, B-IV, C-II, D-I
- (C) A-III, B-I, C-II, D-IV
- (D) A-III, B-IV, C-I, D-II

<details><summary>Show answer</summary>

**(D)** A-III, B-IV, C-I, D-II

Doctors often use abduction: fever could mean an infection. It is useful but not certain.

</details>

**Q6.** *Clauses.* Which of these are Horn clauses?

- **A.** ¬A ∨ ¬B ∨ C
- **B.** A ∨ B ∨ ¬C
- **C.** ¬A ∨ ¬B
- **D.** A

Options:

- (A) D only
- (B) A, C and D only
- (C) All of them
- (D) C and D only

<details><summary>Show answer</summary>

**(B)** A, C and D only

A Horn clause has at most one positive literal. A ∨ B ∨ ¬C has two.

</details>

**Q7.** *Resolution proof.* Put the steps in order.

- **A.** Write everything in logic
- **B.** Add the opposite of the goal
- **C.** Resolve until the empty clause appears
- **D.** Change it to clauses

Options:

- (A) A, D, C, B
- (B) C, A, B, D
- (C) D, B, A, C
- (D) A, D, B, C

<details><summary>Show answer</summary>

**(D)** A, D, B, C

The empty clause is a contradiction, so the goal must be true.

</details>

**Q8.** *Semantic networks.* Read the assertion and the reason, then choose.

- **Assertion A:** In a semantic network a sparrow can inherit "has wings" from bird.
- **Reason R:** The arrow "is a" passes properties from the general thing to the special one.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

Exceptions, such as a penguin that cannot fly, are stored directly at the special thing.

</details>

**Q9.** *Semantic Web.* An RDF statement consists of

- (A) Entity, table, key
- (B) Header, body, footer
- (C) Class, method, message
- (D) Subject, predicate, object

<details><summary>Show answer</summary>

**(D)** Each triple states one relation, for example (Delhi, isCapitalOf, India).

</details>

**Q10.** *Semantic Web.* Which language is used to query RDF data?

- (A) SPARQL
- (B) OWL
- (C) KQML
- (D) XSLT

<details><summary>Show answer</summary>

**(A)** OWL describes ontologies, XSLT transforms XML and KQML is an agent communication language.

</details>

**Q11.** *Conceptual dependency.* In conceptual dependency theory, "Ravi gave Meera a book" is represented mainly by the primitive act

- (A) ATRANS
- (B) PTRANS
- (C) MTRANS
- (D) INGEST

<details><summary>Show answer</summary>

**(A)** ATRANS is transfer of possession. PTRANS is change of place, MTRANS is transfer of information and INGEST is taking into the body.

</details>

## Past papers

24 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 120, 131 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 7 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 44, 45, 49 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 30, 75 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 38 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 1, 79, 99 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 55, 56, 57, 58, 59, 60 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 37, 61, 62 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 58 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 99, 100 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q59: When is S a logical consequence of S₁ ... Sₙ?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q75: Models of B ∨ C with four propositions.
- Q76: False entails True; α ⊨ β ∧ γ gives α ⊨ β and α ⊨ γ.
- Q77: "Agra and Gwalior are in India" written with ∨.
