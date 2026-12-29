# Requirements and design

[Back to Unit 6](../06-software-engineering.md)

**Syllabus covered:** functional and non-functional requirements; elicitation; use cases; analysis and modelling; review; SRS; abstraction; architecture; patterns; separation of concerns; modularity; information hiding; functional independence; cohesion and coupling; object-oriented, data, architectural, interface and component design.

## Requirements

**Start here.** If the map is wrong, driving faster does not help. A mistake in requirements costs little to correct on paper and very much after delivery.

| Functional | Non-functional |
|---|---|
| **What** it does | **How well** |
| "Transfer money between accounts" | "Answer within 2 seconds for 1,000 users" |

Non-functional kinds: *product* (speed, security), *organisational* (standards), *external* (law). They must be **measurable**: not "fast" but "2 seconds".

**Steps:** inception → elicitation → elaboration → negotiation → specification → validation → management.

**Elicitation:** interviews, questionnaires, observation, workshops (JAD), prototypes, brainstorming. **Quality function deployment** sorts needs into *normal*, *expected* (not said, but missed) and *exciting*.

### Use cases

A use case tells how an *actor* reaches a goal.

```mermaid
flowchart LR
  C((Customer)) --> W([Withdraw cash])
  C --> B([Check balance])
  W -.->|include| A([Check PIN])
  B -.->|include| A
  R([Print receipt]) -.->|extend| W
```

- **Include:** always happens. The arrow points *to* the shared case.
- **Extend:** sometimes happens. The arrow points *to the base* case.

An actor is a *role* and may be another system.

### Analysis models

| View | Diagrams |
|---|---|
| Scenario | Use case, activity |
| Class | Class, CRC cards |
| Behaviour | State, sequence |
| Flow | Data flow diagram |

**Data flow diagram:** process (circle), flow (arrow), store (two lines), outside entity (box). Level 0, the *context diagram*, shows the whole system as **one** process. **Balancing:** inputs and outputs must match between levels. It shows no order of time, no loops and no decisions.

**Other tools:** decision table (n yes/no conditions give 2ⁿ rules), decision tree, data dictionary.

### SRS

The Software Requirements Specification is the agreement between client and developer (IEEE 830; now ISO/IEC/IEEE 29148). It should be *correct, unambiguous, complete, consistent, ranked, verifiable, modifiable, traceable*. It says **what**, not **how**.

**Review:** clients and developers look for gaps, conflicts and vague words such as "user-friendly".

## Design ideas

**Start here.** Design turns *what* into *how*. The aim is parts that can be understood and changed one at a time.

| Idea | Meaning | In Java |
|---|---|---|
| Abstraction | Show the essence, leave the detail | `List` |
| Separation of concerns | One problem at a time | Controller, service, repository |
| Modularity | Named parts | Packages, services |
| Information hiding (Parnas) | Hide what may change | `private` |
| Functional independence | High cohesion, low coupling | Small focused classes |
| Refinement | From general to detail, step by step | – |
| Refactoring | Better structure, same behaviour | – |

More modules cost less each to build, but more to integrate. So the total cost has a **minimum** in the middle.

### Cohesion: inside a module

From worst to best:

| Cohesion | Parts are together because |
|---|---|
| Coincidental | No reason |
| Logical | Similar kind: "all input routines" |
| Temporal | Same time: start-up |
| Procedural | Same order of steps |
| Communicational | Same data |
| Sequential | Output of one is input of the next |
| **Functional** | One single task |

### Coupling: between modules

From best to worst:

| Coupling | Modules share |
|---|---|
| **Data** | Simple values |
| Stamp | A whole record, of which only a part is needed |
| Control | A flag that tells the other what to do |
| External | A format or device from outside |
| Common | Global data |
| **Content** | One changes the inside of another |

**Goal: high cohesion, low coupling.**

**Fan-in** (how many call me) should be high: reuse. **Fan-out** (how many I call) should be moderate.

## Levels of design

```mermaid
flowchart TD
  D[Data design] --> A[Architectural design] --> I[Interface design] --> C[Component design]
```

| Architecture | Idea | Example |
|---|---|---|
| Data-centred | All use one store | Repository, database |
| Data flow | Pipes and filters | Unix pipeline, compiler |
| Call and return | Main program and parts | Classic programs |
| Object-oriented | Objects send messages | – |
| Layered | Each layer serves the one above | Network protocols, web applications |
| Client-server, microservices | Services over a network | – |

**Transform and transaction mapping** change a data flow diagram into a structure chart.

**Interface design: three golden rules** (Mandel): put the user in control; reduce the user's memory load; make the interface consistent.

**Component design:** SOLID.

| Letter | Principle |
|---|---|
| S | One reason to change |
| O | Open for extension, closed for modification |
| L | A subclass can stand in for its parent |
| I | Several small interfaces, not one big one |
| D | Depend on abstractions |

## Object-oriented design and patterns

UML relations: *association* (knows), *aggregation* (has; part may live alone, hollow diamond), *composition* (owns; part dies with the whole, filled diamond), *generalisation* (is a).

```mermaid
classDiagram
  Account <|-- Savings
  Account <|-- Current
  Bank *-- Branch
  Department o-- Teacher
  Account : +deposit()
```

| Gang of Four group | Count | Examples |
|---|---|---|
| Creational | 5 | Singleton, Factory Method, Abstract Factory, Builder, Prototype |
| Structural | 7 | Adapter, Bridge, Composite, Decorator, Facade, Flyweight, Proxy |
| Behavioural | 11 | Observer, Strategy, Command, State, Template Method, Iterator and others |

*Adapter* changes an interface. *Decorator* adds behaviour. *Facade* simplifies. *Proxy* controls access.

**CK metrics:** weighted methods per class, depth of inheritance tree, number of children, coupling between objects, response for a class, lack of cohesion.

## Check yourself

1. "The system must be available 99.9% of the time." Functional or not?
2. A module opens files, sets counters and clears tables at start-up. Which cohesion is it?
3. A function takes a flag that selects one of three actions. Which coupling is it?
4. A decision table has 4 yes/no conditions. How many rules cover all cases?

<details>
<summary>Show answers</summary>

1. **Non-functional**.
2. **Temporal**.
3. **Control**.
4. **16**.

</details>
