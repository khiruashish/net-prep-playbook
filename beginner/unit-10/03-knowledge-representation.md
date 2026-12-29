# Knowledge representation

[Back to Unit 10 lessons](../unit-10.md) · [Detailed notes for this unit](../../paper-2/10-artificial-intelligence.md)

*Storing facts so a machine can reason: logic, semantic networks, frames, production rules*

**In this lesson:** the basics; From English to logic; Resolution with clauses, worked; Semantic networks and frames; Scripts and conceptual dependency; Rules and conflict resolution; Ontologies and expert systems; Handling uncertainty; Models, entailment and logical consequence; Building a knowledge base; Horn clauses; Modal logic and referential opacity; Reading a joint table; building a knowledge base; Generalised modus ponens.

**Exam weight:** 28 questions in 12 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q49.

## From English to logic

| English | Logic |
|---|---|
| All dogs are animals | ∀x Dog(x) → Animal(x) |
| Some birds cannot fly | ∃x Bird(x) ∧ ¬Fly(x) |
| Everyone has a mother | ∀x ∃y Mother(y, x) |
| Nobody likes taxes | ¬∃x Likes(x, taxes) |

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q99; [November 2020](../../previous-papers/sessions/november-2020.md) Q37, Q61; [November 2021](../../previous-papers/sessions/november-2021.md) Q55; [September 2022](../../previous-papers/sessions/september-2022.md) Q99.

## Resolution with clauses, worked

Facts: every student reads. Asha is a student. Show that Asha reads.

1. ¬Student(x) ∨ Reads(x)
2. Student(Asha)
3. Opposite of the goal: ¬Reads(Asha)
4. From 1 and 3 with x = Asha: ¬Student(Asha)
5. From 4 and 2: nothing left. Proved.

**To make clauses:** remove →, push ¬ inside, rename variables, replace ∃ (**Skolemisation**), drop ∀, get CNF. ∃y inside ∀x becomes a function: Mother(f(x), x).

## Semantic networks and frames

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

## Scripts and conceptual dependency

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

## Rules and conflict resolution

A **production system** has rules, a working memory and a control part: **match → choose → act**. If several rules fit, choose by order, most specific, or newest fact. The **Rete** algorithm makes matching quick.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q75.

## Ontologies and expert systems

An **ontology** is a shared list of things and relations in a field: "a course has a teacher". **OWL** and **RDF** are its languages.

```mermaid
flowchart LR
  U[User] --> I[Interface] --> E[Inference engine]
  E --- K[Knowledge base]
  E --- X[Explanation]
  P[Expert + knowledge engineer] --> K
```

**MYCIN** (blood infections) used about 450 rules and certainty factors. **DENDRAL** found chemical structures. An expert system **shell** is one with an empty knowledge base. Getting knowledge out of people is the slow part: the **knowledge acquisition bottleneck**.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q79.

## Handling uncertainty

**Certainty factor** from −1 (surely false) to +1 (surely true). Two rules agree with 0.6 and 0.5: joined = 0.6 + 0.5 × (1 − 0.6) = **0.8**.

**Bayesian network:** arrows show influence. Each node stores its chances given its parents.

**Worked example.** Rain (0.2) and Sprinkler (0.1), independent, both cause Wet. The joint chance: P(R, S, W) = P(R) P(S) P(W given R, S). For three yes/no variables the full table needs 7 numbers; this network needs 1 + 1 + 4 = 6. For large networks the saving is huge.

**Dempster-Shafer** keeps "I do not know" apart from "no". **Fuzzy logic** handles vague words. **Non-monotonic logic** allows taking back a conclusion.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q1.

## Models, entailment and logical consequence

A **model** is a row of the truth table where the sentence is true. **KB ⊨ α** (KB entails α) means: α is true in **every** model of KB.

- False ⊨ anything (there are no models to check). Anything ⊨ True.
- α ⊨ β exactly when α → β is valid, and exactly when α ∧ ¬β can never be true.

**Worked example.** With 4 propositions A, B, C, D, how many models has B ∨ C? 16 rows; it is false when B = C = F (4 rows). So **12**.

**Worked example.** "Asha and Ravi are both here" is Here(Asha) ∧ Here(Ravi). Writing ∨ is a common mistake.

**Sound:** proves only true things. **Complete:** can prove every true thing. Resolution is sound and refutation-complete.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q59; [July 2018](../../previous-papers/july-2018-paper-2.md) Q75, Q76, Q77; [November 2020](../../previous-papers/sessions/november-2020.md) Q62; [December 2024](../../previous-papers/sessions/december-2024.md) Q45.

## Building a knowledge base

1. Choose the task and what is inside the domain.
2. Collect the knowledge.
3. Choose the names: constants, functions, predicates (the **vocabulary**).
4. Decide what each symbol means (**intended interpretation**).
5. Write the general rules (**axiomatise** the domain).
6. Add the facts of the present problem.
7. Ask questions and correct mistakes.

**First-order logic symbols:** **constants** (Asha), **variables** (x), **functions** (motherOf(Asha), gives an object), **predicates** (Tall(Asha), gives true or false), connectives, quantifiers.

**Asked in:** December 2024 Q7, Q23 (from an unofficial copy).

## Horn clauses

A **literal** is a statement or its opposite. A **clause** is literals joined by OR.

| Name | Positive literals | Example |
|---|---|---|
| **Horn clause** | At most one | Any below |
| **Definite clause** | Exactly one | ¬A ∨ ¬B ∨ C, meaning A ∧ B → C |
| **Fact** | Exactly one, nothing else | C |
| **Goal clause** | None | ¬A ∨ ¬B |

With Horn clauses, **forward** and **backward chaining** work in linear time. PROLOG uses definite clauses.

**Worked example.** Facts A, B. Rules A ∧ B → C, C → D. Forward chaining adds C, then D.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q131.

## Modal logic and referential opacity

Ordinary logic lets you replace a name by another name for the same thing. This fails with "knows" and "believes". Superman is Clark Kent, and Lois **knows** that Superman can fly. It does not follow that she knows that Clark can fly. This is **referential opacity**.

**Modal logic** adds signs for "knows", "necessarily" (□) and "possibly" (◇), so it can handle this.

**Good knowledge representation has:** representational adequacy (can say it), inferential adequacy (can conclude from it), inferential efficiency (quickly) and acquisitional efficiency (easy to add to).

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q30; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q120.

## Reading a joint table; building a knowledge base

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q100; [December 2019](../../previous-papers/sessions/december-2019.md) Q58; [November 2021](../../previous-papers/sessions/november-2021.md) Q56, Q57, Q58, Q59, Q60; [December 2024](../../previous-papers/sessions/december-2024.md) Q44, Q45; [June 2025](../../previous-papers/sessions/june-2025.md) Q7.

## Generalised modus ponens

Ordinary modus ponens needs exactly the same sentence. The generalised form first finds a fitting **substitution** and then does everything in one step.

**Worked example.** Rule: King(x) ∧ Greedy(x) → Evil(x). Facts: King(John), Greedy(y) (everyone is greedy). With x = John and y = John both conditions fit, so **Evil(John)** follows.

It works with definite clauses, and it is the heart of forward and backward chaining.

**Sound:** derives only sentences that really follow. **Complete:** derives **every** sentence that follows.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q38.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q59: When is S a logical consequence of S₁ ... Sₙ?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q75: Models of B ∨ C with four propositions.
- Q76: False entails True; α ⊨ β ∧ γ gives α ⊨ β and α ⊨ γ.
- Q77: "Agra and Gwalior are in India" written with ∨.

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/10-knowledge-representation.md), in the style of the exam.

---

[Previous: Problem solving and search](../unit-10/02-problem-solving-and-search.md) · [Next: Planning](../unit-10/04-planning.md)
