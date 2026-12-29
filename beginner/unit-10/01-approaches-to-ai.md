# Approaches to AI

[Back to Unit 10 lessons](../unit-10.md) · [Detailed notes for this unit](../../paper-2/10-artificial-intelligence.md)

*What it means for a machine to be intelligent: Turing test, agents*

**In this lesson:** the basics; A short history; The Turing test in detail; The rational agent approach; Agent types with one example: a robot cleaner; Kinds of environment, with examples; What makes an environment uncertain?; Names from the history of AI; Four ways to define AI; kinds of environment; What AI problems look like, and the limits of rules.

**Exam weight:** 15 questions in 11 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## A short history

1950 Turing's test. 1956 the name "artificial intelligence" at the Dartmouth meeting. 1970s and 1980s expert systems. Two "**AI winters**" when hopes and money fell. 1997 Deep Blue beat the chess champion Kasparov. 2012 onwards deep learning. 2016 AlphaGo beat Lee Sedol.

## The Turing test in detail

A judge types questions to a person and a machine in other rooms. If the judge cannot tell which is which, the machine passes. It needs language, knowledge, reasoning and learning. The **total Turing test** adds seeing and moving things.

**Chinese room (Searle):** a person who follows a rule book can answer in Chinese without understanding it. So does passing the test prove understanding? The debate goes on.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q122.

## The rational agent approach

An agent is a function from what it has sensed to an action. **Rational** depends on four things: the measure of success, what it already knows, what it can do, and what it has sensed so far.

Why prefer it to "acting like people"? It is more general than logic alone (sometimes there is no time to think) and can be measured.

## Agent types with one example: a robot cleaner

| Agent | It would… |
|---|---|
| Simple reflex | Dirt here? Clean. Otherwise move. |
| Model-based | Remember which rooms are clean |
| Goal-based | Plan a way to clean all rooms |
| Utility-based | Choose the way that saves battery |
| Learning | Notice that the kitchen gets dirty fastest |

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q5.

## Kinds of environment, with examples

| | Crossword | Chess with clock | Taxi | Card game |
|---|---|---|---|---|
| Observable | Fully | Fully | Partly | Partly |
| Deterministic | Yes | Yes | No | No |
| Sequential | Yes | Yes | Yes | Yes |
| Static | Yes | Almost | No | Yes |
| Agents | Single | Multi | Multi | Multi |

**Episodic** means each step stands alone, like checking parts on a belt. **Sequential** means that present choices affect later ones.

## What makes an environment uncertain?

It is **uncertain** if it is **not fully observable** or **not deterministic**. A simple reflex agent uses only the **present** percept: IF condition THEN action, with no memory of the past.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q71, Q72.

## Names from the history of AI

| Name | Known for |
|---|---|
| ELIZA (1966) | Simple chat program that acted as a therapist |
| DENDRAL | Finds the structure of molecules |
| MYCIN | Advice on blood infections |
| LISP | Language for symbols and lists |
| PROLOG | Language of facts and rules |

**NLP** is the field about computers and human language.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q47, Q56; [June 2026](../../previous-papers/sessions/june-2026.md) Q139.

## Four ways to define AI; kinds of environment

| | Like a human | Rational |
|---|---|---|
| **Thinking** | Thinking humanly | Thinking rationally |
| **Acting** | Acting humanly (Turing test) | Acting rationally |

**Semi-dynamic:** the world stands still while the agent thinks, but its **score** falls. Example: Chess with a clock.

**A learning agent** improves with experience. **A utility-based agent** measures how happy it is with a state.

**4 Ws problem canvas:** who, what, where, why. It belongs to **problem scoping**, the first step of an AI project.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q91, Q92; [November 2021](../../previous-papers/sessions/november-2021.md) Q51; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q40; [December 2024](../../previous-papers/sessions/december-2024.md) Q75.

## What AI problems look like, and the limits of rules

**Typical for AI problems:** the steps to the solution are not known beforehand, knowledge is incomplete or not exact, and **heuristics** guide the search. Merely repeating fixed steps is ordinary programming.

**Pattern matching** finds links between objects and events by comparing them with known forms.

**A rule-based system:** its learning is **static**. The rules stay as they were written, it does not improve from feedback, and new data change nothing until a person changes the rules. **A learning system** adjusts itself from examples.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q36; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q65; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q38.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q71: When is an AI environment uncertain?
- Q72: How does a simple reflex agent choose?

---

[Previous: Cloud and Internet of Things](../unit-09/08-cloud-and-internet-of-things.md) · [Next: Problem solving and search](../unit-10/02-problem-solving-and-search.md)
