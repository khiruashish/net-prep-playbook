# Software design

[Back to Unit 6 lessons](../unit-06.md) · [Detailed notes for this unit](../../paper-2/06-software-engineering.md)

*Planning before coding: architecture, coupling, cohesion, object-oriented design, interface design*

**In this lesson:** the basics; Design ideas: abstraction, refinement, modularity; Cohesion types with examples; Coupling types with examples; Architectural styles; Design patterns; Data design, transform and transaction mapping; Object-oriented design and UML; User interface and component design.

## The basics

**Design** turns "what" into "how", as an architect's plan does before building.

- **Architectural design:** the main parts and how they connect. Styles: **layered**, **client-server**, **pipe and filter** (each part passes its output on), **repository** (shared data), **MVC** (model = data, view = screen, controller = handles input).
- **Data design, interface design, component design** fill in the details.

**Good modules** have **high cohesion** and **low coupling**.

**Cohesion** is how well things inside a module belong together. From best to worst: **functional, sequential, communicational, procedural, temporal, logical, coincidental**.

**Coupling** is how much modules depend on each other. From best to worst: **data, stamp, control, external, common, content**.

**Worked example.** A kitchen drawer with only spoons has high cohesion. A drawer with spoons, medicine and keys has coincidental cohesion. If changing one module forces you to change five others, the coupling is high.

**Function-oriented design** breaks work into functions using DFDs and structure charts. **Object-oriented design** uses objects and **UML** diagrams (class, sequence, activity, state).

**Fan-out:** how many modules this one calls. **Fan-in:** how many call this one. High fan-in shows good reuse.

**User interface rules (Theo Mandel):** put the user in control, reduce what they must remember, keep the interface consistent.

**Exam tip.** Memory line: "high cohesion, low coupling". Content coupling is the worst: one module changes the inside of another.

**Quick check.** Two modules share a global variable. What coupling is this?

<details>
<summary>Show the answer</summary>

Common coupling.

</details>

## Design ideas: abstraction, refinement, modularity

- **Abstraction:** say "open the door" without describing the lock.
- **Refinement:** add detail step by step. The reverse of abstraction.
- **Modularity:** divide into parts. Too few parts are hard to understand; too many are hard to join. The best number lies between.
- **Separation of concerns:** solve one matter at a time.
- **Information hiding (Parnas):** hide decisions that may change inside a module.
- **Functional independence:** high cohesion and low coupling together.

## Cohesion types with examples

| Type, best first | Example |
|---|---|
| Functional | Calculate the tax |
| Sequential | Read → check → format; each output feeds the next |
| Communicational | All work on the same record |
| Procedural | Steps in order, but different data |
| Temporal | Everything done at start-up |
| Logical | "All input functions", chosen by a flag |
| Coincidental | Unrelated bits together |

## Coupling types with examples

| Type, best first | Example |
|---|---|
| Data | Passes only the needed values |
| Stamp | Passes a whole record but uses one field |
| Control | Passes a flag that tells the other what to do |
| External | Both depend on the same outside format or device |
| Common | Both use a global variable |
| Content | One changes the inside of the other |

## Architectural styles

| Style | Example |
|---|---|
| Data-centred (repository) | A shared database |
| Data-flow (pipe and filter) | UNIX commands with ∣, compilers |
| Call and return | Main program and subprograms |
| Layered | Operating systems, networks |
| Client-server | Websites |
| Object-oriented | Objects sending messages |
| Event-driven | Screens that react to clicks |
| MVC | Most web frameworks |

## Design patterns

A **pattern** is a proven answer to a common design problem ("Gang of Four", 23 patterns).

- **Creational:** **Singleton** (only one object), **Factory** (makes objects for you).
- **Structural:** **Adapter** (joins two that do not fit, like a plug adapter), **Facade** (one simple front).
- **Behavioural:** **Observer** (tells all followers of a change, like a channel's subscribers), **Strategy** (swap the method while running).

## Data design, transform and transaction mapping

**Data design** chooses tables, files and structures; poor data makes good code useless.

In **structured design** a DFD becomes a **structure chart**. **Transform mapping:** data comes in, is changed, and goes out. **Transaction mapping:** one input chooses one of many paths, like a menu.

## Object-oriented design and UML

| UML diagram | Shows |
|---|---|
| Class | Classes and links |
| Object | A snapshot of objects |
| Use case | Who uses what |
| Sequence | Messages in time order |
| Activity | Steps and choices |
| State | How one object changes |
| Component, deployment | Parts and the machines they run on |

**SOLID** principles: single responsibility, open-closed (add without changing), Liskov substitution (a child can replace its parent), interface segregation (small interfaces), dependency inversion (depend on abstractions).

## User interface and component design

**Golden rules:** put the user in control, reduce the load on memory, be consistent. Always give undo, clear error messages and shortcuts for experts.

Test it with real users: can they do the task without help?

**Component design** fills in the inside with flowcharts, pseudocode or **decision tables**, which list every mix of conditions with its action.

---

[Previous: Requirements](../unit-06/02-requirements.md) · [Next: Software quality](../unit-06/04-software-quality.md)
