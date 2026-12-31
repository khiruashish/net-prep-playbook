# Approaches to AI

[Unit 10: Artificial Intelligence](../10-artificial-intelligence.md)

*What it means for a machine to be intelligent: Turing test, agents*

**Exam weight:** 15 questions in 11 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

A chess program beats you but cannot make tea. Is it intelligent? AI builds machines that do things which need intelligence when people do them, and it argues about what that means.

### Words you need first

| Word | Meaning |
|---|---|
| **Agent** | something that senses and acts |
| **Rational** | does what is best with what it knows |
| **Environment** | the world around it |
| **Percept** | what it senses now |

### The whole picture

```mermaid
flowchart LR
E[Environment] -->|sensors: percepts| A[Agent: thinks]
A -->|actuators: actions| E
```

### What AI is

Four views: think like people, act like people, think logically, act rationally.

**Advantages**

- Never tired; quick with large data
- Dangerous work

**Disadvantages and limits**

- Cost
- Copies the prejudice in its data
- Jobs change
- Hard to explain

**Where it is used**

- Translation, maps, medicine, games, search

### Turing test

A judge chats by text with a person and a machine. If the judge cannot tell which is which, the machine passes.

**Advantages**

- Simple; needs no definition of thinking

**Disadvantages and limits**

- Tests imitation, not understanding (Searle's Chinese room)

### Rational agent approach

Judge an agent by how well it reaches its goal and not by how human it is.

**Example:** A vacuum cleaner is rational if it cleans well with what it can sense.

**Advantages**

- Can be measured; fits all kinds of machines

**Disadvantages and limits**

- Perfect decisions may take too long

> **Common mistake:** Rational does not mean all-knowing. It may still be unlucky.

### Kinds of agents

Simple reflex: if this, then that. Model-based: remembers the world. Goal-based: plans. Utility-based: chooses the best. Learning: improves.

**Picture it:** A thermostat is a simple reflex agent.

**Where it is used**

- **Reflex:** thermostat
- **Goal-based:** route planner
- **Learning:** recommendations

### Kinds of environments

Fully or partly visible, certain or uncertain, one step or many, still or changing, single or many agents.

**Example:** Chess: fully visible, many agents. Driving: partly visible, changing.

**Where it is used**

- Shows which kind of agent is needed

## Learn

### The basics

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

### Four ways to define AI; kinds of environment

| | Like a human | Rational |
|---|---|---|
| **Thinking** | Thinking humanly | Thinking rationally |
| **Acting** | Acting humanly (Turing test) | Acting rationally |

**Semi-dynamic:** the world stands still while the agent thinks, but its **score** falls. Example: Chess with a clock.

**A learning agent** improves with experience. **A utility-based agent** measures how happy it is with a state.

**4 Ws problem canvas:** who, what, where, why. It belongs to **problem scoping**, the first step of an AI project.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q91, Q92; [November 2021](../../previous-papers/2021.md?id=november-2021) Q51; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q40; [December 2024](../../previous-papers/2024.md?id=december-2024) Q75.

### A short history

1950 Turing's test. 1956 the name "artificial intelligence" at the Dartmouth meeting. 1970s and 1980s expert systems. Two "**AI winters**" when hopes and money fell. 1997 Deep Blue beat the chess champion Kasparov. 2012 onwards deep learning. 2016 AlphaGo beat Lee Sedol.

### Names from the history of AI

| Name | Known for |
|---|---|
| ELIZA (1966) | Simple chat program that acted as a therapist |
| DENDRAL | Finds the structure of molecules |
| MYCIN | Advice on blood infections |
| LISP | Language for symbols and lists |
| PROLOG | Language of facts and rules |

**NLP** is the field about computers and human language.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q47, Q56; [June 2026](../../previous-papers/2026.md?id=june-2026) Q139.

### The Turing test in detail

A judge types questions to a person and a machine in other rooms. If the judge cannot tell which is which, the machine passes. It needs language, knowledge, reasoning and learning. The **total Turing test** adds seeing and moving things.

**Chinese room (Searle):** a person who follows a rule book can answer in Chinese without understanding it. So does passing the test prove understanding? The debate goes on.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q122.

### The rational agent approach

An agent is a function from what it has sensed to an action. **Rational** depends on four things: the measure of success, what it already knows, what it can do, and what it has sensed so far.

```mermaid
flowchart LR
  E["Environment"] -->|"sensors"| A["Agent decides"]
  A -->|"actuators"| E
```

Why prefer it to "acting like people"? It is more general than logic alone (sometimes there is no time to think) and can be measured.

### Agent types with one example: a robot cleaner

```mermaid
flowchart TD
  N0["Simple reflex: rule for what it sees"] --> N1
  N1["Model-based: remembers"] --> N2
  N2["Goal-based: plans"] --> N3
  N3["Utility-based: chooses the best"] --> N4
  N4["Learning: improves"]
```

| Agent | It would… |
|---|---|
| Simple reflex | Dirt here? Clean. Otherwise move. |
| Model-based | Remember which rooms are clean |
| Goal-based | Plan a way to clean all rooms |
| Utility-based | Choose the way that saves battery |
| Learning | Notice that the kitchen gets dirty fastest |

**Asked in:** [June 2025](../../previous-papers/2025.md?id=june-2025) Q5.

### Kinds of environment, with examples

| | Crossword | Chess with clock | Taxi | Card game |
|---|---|---|---|---|
| Observable | Fully | Fully | Partly | Partly |
| Deterministic | Yes | Yes | No | No |
| Sequential | Yes | Yes | Yes | Yes |
| Static | Yes | Almost | No | Yes |
| Agents | Single | Multi | Multi | Multi |

**Episodic** means each step stands alone, like checking parts on a belt. **Sequential** means that present choices affect later ones.

### What makes an environment uncertain?

It is **uncertain** if it is **not fully observable** or **not deterministic**. A simple reflex agent uses only the **present** percept: IF condition THEN action, with no memory of the past.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q71, Q72.

### What AI problems look like, and the limits of rules

**Typical for AI problems:** the steps to the solution are not known beforehand, knowledge is incomplete or not exact, and **heuristics** guide the search. Merely repeating fixed steps is ordinary programming.

**Pattern matching** finds links between objects and events by comparing them with known forms.

**A rule-based system:** its learning is **static**. The rules stay as they were written, it does not improve from feedback, and new data change nothing until a person changes the rules. **A learning system** adjusts itself from examples.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q36; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q65; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q38.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Name the approach, agent or environment

Four views of AI, kinds of agent, and features of the world around them.

**1.** A program is good if you cannot tell it from a person in a chat.

<details><summary>Show the working</summary>

- Turing proposed it in 1950.
- **Acting humanly (Turing test)**

</details>

**2.** A program copies the steps of human thought.

<details><summary>Show the working</summary>

- It is compared with how people solve problems.
- **Thinking humanly (cognitive modelling)**

</details>

**3.** A program uses correct logic to reach conclusions.

<details><summary>Show the working</summary>

- It is about correct reasoning.
- **Thinking rationally (laws of thought)**

</details>

**4.** A program does what gives the best expected result.

<details><summary>Show the working</summary>

- This is the most used view today.
- **Acting rationally (rational agent)**

</details>

**5.** A light goes on when it is dark, with no memory.

<details><summary>Show the working</summary>

- Only the present input matters.
- **Simple reflex agent**

</details>

**6.** A cleaning robot remembers which rooms are done.

<details><summary>Show the working</summary>

- It keeps a picture of the world.
- **Model-based reflex agent**

</details>

**7.** A map program looks for a way to reach the airport.

<details><summary>Show the working</summary>

- It thinks about what will happen.
- **Goal-based agent**

</details>

**8.** A taxi weighs speed, cost and safety.

<details><summary>Show the working</summary>

- It chooses the best among many ways.
- **Utility-based agent**

</details>

**9.** A program gets better at games by playing.

<details><summary>Show the working</summary>

- It uses feedback.
- **Learning agent**

</details>

**10.** Chess without a clock: is the board fully seen?

<details><summary>Show the working</summary>

- Both players see all the pieces.
- **Fully observable**

</details>

**11.** Card games: is everything seen?

<details><summary>Show the working</summary>

- You do not see the other hands.
- **Partially observable**

</details>

**12.** Throwing dice: is the result fixed?

<details><summary>Show the working</summary>

- Chance is part of it.
- **Stochastic**

</details>

**13.** A crossword: does it change while you think?

<details><summary>Show the working</summary>

- It waits for you.
- **Static**

</details>

**14.** Driving a taxi: does the world change while you think?

<details><summary>Show the working</summary>

- Other cars move.
- **Dynamic**

</details>

**15.** Chess: discrete or continuous?

<details><summary>Show the working</summary>

- There is a finite number of moves in each position.
- **Discrete**

</details>

**16.** Driving: discrete or continuous?

<details><summary>Show the working</summary>

- Speed and place change smoothly.
- **Continuous**

</details>

**17.** Sorting faulty parts, one by one, with no effect on the next.

<details><summary>Show the working</summary>

- Each part is a separate case.
- **Episodic**

</details>

**18.** Chess: episodic or sequential?

<details><summary>Show the working</summary>

- A move affects all later moves.
- **Sequential**

</details>

**19.** In PEAS for a taxi, what are the brakes and steering?

<details><summary>Show the working</summary>

- P is performance, E environment, A actuators, S sensors.
- **Actuators**

</details>

**20.** In PEAS for a taxi, what are the cameras and GPS?

<details><summary>Show the working</summary>

- They bring in what is seen.
- **Sensors**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### What is AI?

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

## Practice

### Questions

Original practice questions, not previous-year questions.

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

## Past papers

13 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 139 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 122 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 5 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 75 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 47, 56 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 38 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 40, 65 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 51 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 36 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 91, 92 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q71: When is an AI environment uncertain?
- Q72: How does a simple reflex agent choose?
