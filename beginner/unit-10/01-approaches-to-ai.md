# Approaches to AI

[Back to Unit 10 lessons](../unit-10.md) · [Detailed notes for this unit](../../paper-2/10-artificial-intelligence.md)

*What it means for a machine to be intelligent: Turing test, agents*

**In this lesson:** the basics; A short history; The Turing test in detail; The rational agent approach; Agent types with one example: a robot cleaner; Kinds of environment, with examples.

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

## Kinds of environment, with examples

| | Crossword | Chess with clock | Taxi | Card game |
|---|---|---|---|---|
| Observable | Fully | Fully | Partly | Partly |
| Deterministic | Yes | Yes | No | No |
| Sequential | Yes | Yes | Yes | Yes |
| Static | Yes | Almost | No | Yes |
| Agents | Single | Multi | Multi | Multi |

**Episodic** means each step stands alone, like checking parts on a belt. **Sequential** means that present choices affect later ones.

---

[Previous: Cloud and Internet of Things](../unit-09/08-cloud-and-internet-of-things.md) · [Next: Problem solving and search](../unit-10/02-problem-solving-and-search.md)
