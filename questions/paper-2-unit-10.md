# Paper 2, Unit 10 questions: Artificial Intelligence

[All question pages](README.md)

58 original practice questions, topic by topic in syllabus order. They are not previous-year questions. Then take the [25-question unit test](../paper-2/10-artificial-intelligence.md?id=unit-test).

## 1. Approaches to AI

[Read this topic](../paper-2/unit-10/01-approaches-to-ai.md) before you try questions 1 to 4.

**Q1.** *Agents.* Match each kind of agent with its way of deciding.

| | List I | | List II |
|---|---|---|---|
| **A** | Simple reflex | **I** | Asks: does this lead to my aim? |
| **B** | Model-based | **II** | Only by what it sees now |
| **C** | Goal-based | **III** | Compares how good the results are |
| **D** | Utility-based | **IV** | Keeps a picture of the world |

Options:

- (A) A-I, B-IV, C-II, D-III
- (B) A-II, B-IV, C-I, D-III
- (C) A-IV, B-III, C-I, D-II
- (D) A-IV, B-I, C-II, D-III

<details><summary>Show answer</summary>

**(B)** A-II, B-IV, C-I, D-III

A learning agent improves any of these.

</details>

**Q2.** *Turing test.* In the Turing test, a machine passes if

- (A) it wins a game of chess
- (B) it calculates faster than a human
- (C) a person cannot tell it from a human in conversation
- (D) it knows all facts

<details><summary>Show answer</summary>

**(C)** a person cannot tell it from a human in conversation

It tests behaviour, not consciousness.

</details>

**Q3.** *Environment of chess.* Chess (without a clock) is

- **A.** Deterministic
- **B.** Fully observable
- **C.** Continuous
- **D.** Static while a player thinks

Options:

- (A) A, B and D only
- (B) A, B and C only
- (C) D only
- (D) A only

<details><summary>Show answer</summary>

**(A)** A, B and D only

It is discrete, because there is a countable number of positions.

</details>

**Q4.** *Rational agent.* Read the assertion and the reason, then choose.

- **Assertion A:** A rational agent always reaches the best result.
- **Reason R:** A rational agent does what is expected to be best with its present knowledge.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

Bad luck or hidden facts can still spoil the result.

</details>

## 2. Problem solving and search

[Read this topic](../paper-2/unit-10/02-problem-solving-and-search.md) before you try questions 5 to 12.

**Q5.** *A-star search.* Node P has g = 6, h = 5. Q has g = 9, h = 1. R has g = 4, h = 8. Which node does A\* open next?

- (A) R
- (B) P
- (C) P and Q together
- (D) Q

<details><summary>Show answer</summary>

**(D)** Q

f = g + h: P 11, Q 10, R 12. The smallest is Q.

</details>

**Q6.** *Minimax.* MAX moves first. Three MIN nodes have leaves (4, 9), (6, 7) and (2, 12). What is the value of the root?

- (A) 6
- (B) 9
- (C) 12
- (D) 4

<details><summary>Show answer</summary>

**(A)** 6

MIN gives 4, 6 and 2. MAX takes the largest: 6.

</details>

**Q7.** *Alpha-beta.* In the tree of leaves (4, 9), (6, 7), (2, 12), read from left to right, which leaf is never looked at?

- (A) 9
- (B) 12
- (C) 7
- (D) 2

<details><summary>Show answer</summary>

**(B)** 12

After the second MIN node, MAX already has 6. The third shows 2, so it cannot be better, and 12 is skipped.

</details>

**Q8.** *Space of DFS.* Branching factor 3, largest depth 10. How does the memory of depth-first **tree** search grow?

- (A) With 3 + 10¹⁰
- (B) With 3¹⁰
- (C) With 10³
- (D) With 3 × 10

<details><summary>Show answer</summary>

**(D)** With 3 × 10

DFS stores one path and the brothers along it: O(bm). BFS would need O(bᵈ).

</details>

**Q9.** *Searches.* Match each search with the node it opens next.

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

**Q10.** *A-star facts.* Which statements are true?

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

**Q11.** *Hill climbing trouble.* Match each problem with its picture.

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

**Q12.** *Iterative deepening.* Read the assertion and the reason, then choose.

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

## 3. Knowledge representation

[Read this topic](../paper-2/unit-10/03-knowledge-representation.md) before you try questions 13 to 23.

**Q13.** *Certainty factors.* A rule has the certainty 0.8. Its condition is known with the certainty 0.5. How certain is the conclusion?

- (A) 0.80
- (B) 0.50
- (C) 0.90
- (D) 0.40

<details><summary>Show answer</summary>

**(D)** 0.40

The factor of the condition is multiplied by the factor of the rule: 0.5 × 0.8.

</details>

**Q14.** *Two rules agree.* Two rules support the same conclusion with certainty factors 0.6 and 0.5. What is the combined factor?

- (A) 1.10
- (B) 0.30
- (C) 0.80
- (D) 0.55

<details><summary>Show answer</summary>

**(C)** 0.80

For two positive factors: a + b(1 − a) = 0.6 + 0.5 × 0.4 = 0.8. It never goes above 1.

</details>

**Q15.** *Joint table.* P(cold and cough) = 0.06, P(cold, no cough) = 0.02, P(no cold, cough) = 0.09. What is P(cold given cough)?

- (A) 0.75
- (B) 0.06
- (C) 0.40
- (D) 0.15

<details><summary>Show answer</summary>

**(C)** 0.40

P(cough) = 0.06 + 0.09 = 0.15 and 0.06/0.15 = 0.4.

</details>

**Q16.** *English to logic.* Which formula says "Every student likes some subject"?

- (A) ∀x (Student(x) → ∃y (Subject(y) ∧ Likes(x, y)))
- (B) ∃y (Subject(y) ∧ ∀x (Student(x) → Likes(x, y)))
- (C) ∀x (Student(x) ∧ ∃y (Subject(y) → Likes(x, y)))
- (D) ∃x (Student(x) → ∀y (Subject(y) ∧ Likes(x, y)))

<details><summary>Show answer</summary>

**(A)** ∀x (Student(x) → ∃y (Subject(y) ∧ Likes(x, y)))

With ∃y in front, **one** subject would have to be liked by all. With ∧ after ∀x, everything in the world would be a student.

</details>

**Q17.** *Reasoning.* Match each kind with its direction.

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

**Q18.** *Clauses.* Which of these are Horn clauses?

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

**Q19.** *Resolution proof.* Put the steps in order.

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

**Q20.** *Semantic networks.* Read the assertion and the reason, then choose.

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

**Q21.** *Semantic Web.* An RDF statement consists of

- (A) Entity, table, key
- (B) Header, body, footer
- (C) Class, method, message
- (D) Subject, predicate, object

<details><summary>Show answer</summary>

**(D)** Each triple states one relation, for example (Delhi, isCapitalOf, India).

</details>

**Q22.** *Semantic Web.* Which language is used to query RDF data?

- (A) SPARQL
- (B) OWL
- (C) KQML
- (D) XSLT

<details><summary>Show answer</summary>

**(A)** OWL describes ontologies, XSLT transforms XML and KQML is an agent communication language.

</details>

**Q23.** *Conceptual dependency.* In conceptual dependency theory, "Ravi gave Meera a book" is represented mainly by the primitive act

- (A) ATRANS
- (B) PTRANS
- (C) MTRANS
- (D) INGEST

<details><summary>Show answer</summary>

**(A)** ATRANS is transfer of possession. PTRANS is change of place, MTRANS is transfer of information and INGEST is taking into the body.

</details>

## 4. Planning

[Read this topic](../paper-2/unit-10/04-planning.md) before you try questions 24 to 28.

**Q24.** *Planning words.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Precondition | **I** | Must be true before the action |
| **B** | Add list | **II** | Becomes true by the action |
| **C** | Delete list | **III** | State that we want |
| **D** | Goal | **IV** | Is no longer true afterwards |

Options:

- (A) A-III, B-II, C-I, D-IV
- (B) A-I, B-II, C-IV, D-III
- (C) A-IV, B-II, C-III, D-I
- (D) A-II, B-III, C-IV, D-I

<details><summary>Show answer</summary>

**(B)** A-I, B-II, C-IV, D-III

These are the parts of a STRIPS description.

</details>

**Q25.** *STRIPS.* The state is {At(home), Raining}. The action Go has the delete list {At(home)} and the add list {At(work)}. What is the new state?

- (A) {At(work), Raining}
- (B) {At(work)}
- (C) {At(home), At(work), Raining}
- (D) {Raining}

<details><summary>Show answer</summary>

**(A)** {At(work), Raining}

Facts that are not named, such as the rain, stay as they are.

</details>

**Q26.** *Partial order.* In a partial-order plan, "put on the left sock" and "put on the right sock"

- (A) must be done at exactly the same moment
- (B) are the same action
- (C) need no fixed order
- (D) can never be in one plan

<details><summary>Show answer</summary>

**(C)** need no fixed order

Only necessary orders are fixed: each sock before its shoe.

</details>

**Q27.** *Hierarchical planning.* Order these from the most general to the most exact.

- **A.** Travel to the hotel
- **B.** Take the train at nine
- **C.** Go on holiday
- **D.** Buy a ticket at the machine

Options:

- (A) B, A, D, C
- (B) C, A, B, D
- (C) A, B, C, D
- (D) C, B, D, A

<details><summary>Show answer</summary>

**(B)** C, A, B, D

Big steps are planned first and then split up.

</details>

**Q28.** *Partial-order planning.* An action threatens a causal link. The planner removes the threat by

- (A) Placing the action before or after the link
- (B) Making every action run at the same time
- (C) Deleting the goal
- (D) Adding a second goal state

<details><summary>Show answer</summary>

**(A)** Placing it before is demotion and placing it after is promotion.

</details>

## 5. Natural language processing

[Read this topic](../paper-2/unit-10/05-natural-language-processing.md) before you try questions 29 to 32.

**Q29.** *Levels of language.* Match each level with its question.

| | List I | | List II |
|---|---|---|---|
| **A** | Morphology | **I** | How is the word built? |
| **B** | Syntax | **II** | What does it mean? |
| **C** | Semantics | **III** | Is the sentence built correctly? |
| **D** | Pragmatics | **IV** | What does the speaker want? |

Options:

- (A) A-I, B-III, C-II, D-IV
- (B) A-III, B-II, C-I, D-IV
- (C) A-II, B-I, C-III, D-IV
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(A)** A-I, B-III, C-II, D-IV

"Can you open the window?" is a request, not a question about ability.

</details>

**Q30.** *Kinds of ambiguity.* "I saw the man with the telescope." The sentence is an example of

- (A) a spelling mistake
- (B) lexical ambiguity only
- (C) a false statement
- (D) structural ambiguity

<details><summary>Show answer</summary>

**(D)** structural ambiguity

It is unclear who has the telescope. Two parse trees are possible.

</details>

**Q31.** *Bigram.* "tea" occurs 40 times and "tea shop" 10 times in a text. What is P(shop given tea)?

- (A) 0.40
- (B) 0.10
- (C) 0.25
- (D) 4

<details><summary>Show answer</summary>

**(C)** 0.25

10/40.

</details>

**Q32.** *Tasks.* Which are tasks of language processing?

- **A.** Translation
- **B.** Finding names in a text
- **C.** Compressing pictures
- **D.** Judging whether a review is positive

Options:

- (A) A, B and C only
- (B) B only
- (C) A, C and D only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

The last one is called sentiment analysis.

</details>

## 6. Multi-agent systems

[Read this topic](../paper-2/unit-10/06-multi-agent-systems.md) before you try questions 33 to 37.

**Q33.** *Agents.* Which are typical of an agent?

- **A.** It acts by itself
- **B.** It reacts to its surroundings
- **C.** It must have a body
- **D.** It can talk to other agents

Options:

- (A) All of them
- (B) A, B and D only
- (C) B only
- (D) B and D only

<details><summary>Show answer</summary>

**(B)** A, B and D only

Many agents are only programs.

</details>

**Q34.** *Object or agent?.* What is the main difference between an object and an agent?

- (A) An agent decides itself whether to do what it is asked
- (B) An agent never sends messages
- (C) An object can hold data and an agent cannot
- (D) There is no difference

<details><summary>Show answer</summary>

**(A)** An agent decides itself whether to do what it is asked

"Objects do it for free; agents do it because they want to" is a well-known saying.

</details>

**Q35.** *Contract net.* Put the steps of the contract net in order.

- **A.** The manager chooses one offer
- **B.** The chosen agent works and reports
- **C.** Agents make offers
- **D.** The manager announces a task

Options:

- (A) A, D, C, B
- (B) D, A, B, C
- (C) D, C, A, B
- (D) B, D, A, C

<details><summary>Show answer</summary>

**(C)** D, C, A, B

It works like a call for tenders.

</details>

**Q36.** *Knowledge sharing.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Ontology | **I** | Shared meaning of terms |
| **B** | KQML | **II** | Brings agents together |
| **C** | RDF | **III** | Language for messages between agents |
| **D** | Broker | **IV** | Facts as subject, predicate and object |

Options:

- (A) A-III, B-I, C-IV, D-II
- (B) A-I, B-III, C-IV, D-II
- (C) A-II, B-III, C-I, D-IV
- (D) A-I, B-II, C-III, D-IV

<details><summary>Show answer</summary>

**(B)** A-I, B-III, C-IV, D-II

FIPA ACL is another language for messages.

</details>

**Q37.** *Agent communication.* In an agent communication language, the performative of a message states

- (A) The meaning of the terms used
- (B) The network address of the receiver
- (C) The size of the message
- (D) The purpose of the message, such as ask or tell

<details><summary>Show answer</summary>

**(D)** The meaning of the terms comes from the shared ontology.

</details>

## 7. Fuzzy sets

[Read this topic](../paper-2/unit-10/07-fuzzy-sets.md) before you try questions 38 to 44.

**Q38.** *Union and complement.* x has the membership 0.4 in A and 0.7 in B. What is its membership in (A ∪ B)′ with the standard operations?

- (A) 0.4
- (B) 0.6
- (C) 0.3
- (D) 0.7

<details><summary>Show answer</summary>

**(C)** 0.3

max(0.4, 0.7) = 0.7, and 1 − 0.7 = 0.3.

</details>

**Q39.** *Triangle.* A triangular membership function has the corners 10, 20 and 40. What is the membership of 25?

- (A) 0.75
- (B) 0.80
- (C) 0.25
- (D) 0.50

<details><summary>Show answer</summary>

**(A)** 0.75

On the falling side: (40 − 25)/(40 − 20) = 15/20.

</details>

**Q40.** *Fuzzy controller.* Put the steps in order.

- **A.** Turn the result into one number
- **B.** Use the IF–THEN rules
- **C.** Turn numbers into fuzzy values
- **D.** Join the results of the rules

Options:

- (A) B, A, D, C
- (B) C, D, A, B
- (C) C, A, B, D
- (D) C, B, D, A

<details><summary>Show answer</summary>

**(D)** C, B, D, A

The first step is fuzzification and the last one defuzzification.

</details>

**Q41.** *Fuzzy sets.* Which are true?

- **A.** The membership can be any number from 0 to 1
- **B.** A ∩ A′ is always empty
- **C.** Classic sets are a special case
- **D.** "Very" can be modelled by squaring the membership

Options:

- (A) A, B and D only
- (B) D only
- (C) A, C and D only
- (D) A and C only

<details><summary>Show answer</summary>

**(C)** A, C and D only

With membership 0.5, x belongs to A and to A′ to the degree 0.5.

</details>

**Q42.** *Membership function.* A triangular fuzzy set is given by (20, 30, 50). The membership of 44 is

- (A) 0.8
- (B) 0.7
- (C) 0.6
- (D) 0.3

<details><summary>Show answer</summary>

**(D)** 44 is on the falling side: (50 − 44)/(50 − 30) = 6/20 = 0.3.

</details>

**Q43.** *Fuzzy implication.* With the Lukasiewicz implication, a = 0.8 and b = 0.5 give a → b equal to

- (A) 0.7
- (B) 0.4
- (C) 0.5
- (D) 1.0

<details><summary>Show answer</summary>

**(A)** min(1, 1 − a + b) = min(1, 0.7) = 0.7. Mamdani's min would give 0.5.

</details>

**Q44.** *Defuzzification.* Two rules give crisp outputs 20 with strength 0.25 and 40 with strength 0.75. The weighted-average output is

- (A) 30
- (B) 40
- (C) 25
- (D) 35

<details><summary>Show answer</summary>

**(D)** (20 × 0.25 + 40 × 0.75)/(0.25 + 0.75) = 5 + 30 = 35.

</details>

## 8. Genetic algorithms

[Read this topic](../paper-2/unit-10/08-genetic-algorithms.md) before you try questions 45 to 48.

**Q45.** *Words.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Chromosome | **I** | One part of the solution |
| **B** | Gene | **II** | All solutions of one round |
| **C** | Fitness | **III** | How good the solution is |
| **D** | Population | **IV** | One possible solution |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-III, B-I, C-IV, D-II
- (C) A-I, B-IV, C-III, D-II
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(A)** A-IV, B-I, C-III, D-II

The search works on many solutions at the same time.

</details>

**Q46.** *One-point crossover.* The parents 101100 and 010011 are cut after bit 2. What is the child that begins like the first parent?

- (A) 011100
- (B) 101111
- (C) 100100
- (D) 100011

<details><summary>Show answer</summary>

**(D)** 100011

10 from the first and 0011 from the second.

</details>

**Q47.** *Encoding.* Which encoding fits the travelling salesman problem best?

- (A) One bit
- (B) Permutation of the towns
- (C) A single real number
- (D) A tree of formulas

<details><summary>Show answer</summary>

**(B)** Permutation of the towns

Each town must occur exactly once. Special crossover keeps this property.

</details>

**Q48.** *Mutation.* Read the assertion and the reason, then choose.

- **Assertion A:** A small amount of mutation is useful.
- **Reason R:** Mutation can bring back genes that the population has lost.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

Crossover alone only mixes what is already there. Too much mutation becomes a blind search.

</details>

## 9. Artificial neural networks

[Read this topic](../paper-2/unit-10/09-artificial-neural-networks.md) before you try questions 49 to 58.

**Q49.** *Net input.* Inputs 2, −1, 3; weights 0.5, 1, 0.2; bias 0.4. What is the net input?

- (A) 0.6
- (B) 1.0
- (C) 1.4
- (D) 3.0

<details><summary>Show answer</summary>

**(B)** 1.0

1.0 − 1.0 + 0.6 + 0.4 = 1.0.

</details>

**Q50.** *XOR.* Why can one perceptron not learn XOR?

- (A) The learning rate is too small
- (B) XOR needs negative inputs
- (C) No single straight line separates the two classes
- (D) XOR has too many inputs

<details><summary>Show answer</summary>

**(C)** No single straight line separates the two classes

(0,1) and (1,0) are on one side, (0,0) and (1,1) on the other. One hidden layer solves it.

</details>

**Q51.** *Perceptron update.* Weight 0.3, learning rate 0.1, input 2, wanted output 1, given output 0. What is the new weight?

- (A) 0.5
- (B) 0.1
- (C) 0.4
- (D) 0.32

<details><summary>Show answer</summary>

**(A)** 0.5

New = old + rate × (wanted − given) × input = 0.3 + 0.1 × 1 × 2 = 0.5.

</details>

**Q52.** *Counting weights.* Layers have 5, 4 and 2 neurons, all fully connected, and each non-input neuron has a bias. How many values are learned?

- (A) 11
- (B) 28
- (C) 40
- (D) 34

<details><summary>Show answer</summary>

**(D)** 34

5 × 4 + 4 × 2 = 28 weights and 4 + 2 = 6 biases.

</details>

**Q53.** *Networks.* Match each network with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Self-organising map | **I** | Learns by backpropagation |
| **B** | Hopfield | **II** | Similar inputs light up neighbouring units |
| **C** | Multi-layer perceptron | **III** | Small filters slide over a picture |
| **D** | Convolutional | **IV** | Fully joined, recalls stored patterns |

Options:

- (A) A-II, B-IV, C-I, D-III
- (B) A-I, B-IV, C-III, D-II
- (C) A-II, B-I, C-IV, D-III
- (D) A-IV, B-III, C-I, D-II

<details><summary>Show answer</summary>

**(A)** A-II, B-IV, C-I, D-III

The self-organising map learns without labels.

</details>

**Q54.** *Kinds of learning.* Match.

| | List I | | List II |
|---|---|---|---|
| **A** | Supervised | **I** | Examples with the right answers |
| **B** | Unsupervised | **II** | Rewards and penalties for actions |
| **C** | Reinforcement | **III** | Finds groups without answers |
| **D** | Hebbian | **IV** | Units active together get a stronger link |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-I, B-II, C-IV, D-III
- (C) A-I, B-III, C-II, D-IV
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(C)** A-I, B-III, C-II, D-IV

Hebb's idea is often said as "what fires together, wires together".

</details>

**Q55.** *One training round.* Put the steps of backpropagation in order.

- **A.** Change the weights
- **B.** Send the input forward
- **C.** Send the error backward
- **D.** Compare the output with the target

Options:

- (A) B, A, D, C
- (B) B, D, C, A
- (C) D, B, C, A
- (D) A, D, C, B

<details><summary>Show answer</summary>

**(B)** B, D, C, A

The four steps repeat for all examples, many times.

</details>

**Q56.** *Learning rate.* Read the assertion and the reason, then choose.

- **Assertion A:** A very large learning rate can stop a network from settling.
- **Reason R:** The learning rate is chosen before training starts.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true for plain backpropagation. The reason for A is that big steps jump over the lowest point of the error again and again.

</details>

**Q57.** *Hopfield network.* A Hopfield network with zero diagonal stores the single pattern (1, 1, −1). From the state (1, −1, −1), unit 2 is updated. Its net input and new state are

- (A) 0 and −1
- (B) −2 and −1
- (C) 2 and 1
- (D) 1 and 1

<details><summary>Show answer</summary>

**(C)** w₁₂ = 1 and w₂₃ = −1. Net = (1)(1) + (−1)(−1) = 2, so the state becomes 1 and the stored pattern is recalled.

</details>

**Q58.** *Backpropagation.* An output unit with sigmoid activation gives y = 0.8 for the target t = 1. Its error term δ = (t − y)·y·(1 − y) is

- (A) 0.032
- (B) 0.16
- (C) 0.2
- (D) 0.04

<details><summary>Show answer</summary>

**(A)** 0.2 × 0.8 × 0.2 = 0.032.

</details>
