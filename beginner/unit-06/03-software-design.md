# Software design

[Back to Unit 6 lessons](../unit-06.md) · [Detailed notes for this unit](../../paper-2/06-software-engineering.md)

*Planning before coding: architecture, coupling, cohesion, object-oriented design, interface design*

**In this lesson:** the basics; Design ideas: abstraction, refinement, modularity; Cohesion types with examples; Coupling types with examples; Architectural styles; Design patterns; Data design, transform and transaction mapping; Object-oriented design and UML; User interface and component design; More design patterns; UML packages and components; Web design layers and object-oriented steps; Rules of good coding.

**Exam weight:** 31 questions in 16 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q60; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q64.

## Design ideas: abstraction, refinement, modularity

- **Abstraction:** say "open the door" without describing the lock.
- **Refinement:** add detail step by step. The reverse of abstraction.
- **Modularity:** divide into parts. Too few parts are hard to understand; too many are hard to join. The best number lies between.
- **Separation of concerns:** solve one matter at a time.
- **Information hiding (Parnas):** hide decisions that may change inside a module.
- **Functional independence:** high cohesion and low coupling together.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q90.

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

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q77; [September 2022](../../previous-papers/sessions/september-2022.md) Q44; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q83; [June 2025](../../previous-papers/sessions/june-2025.md) Q21.

## Coupling types with examples

| Type, best first | Example |
|---|---|
| Data | Passes only the needed values |
| Stamp | Passes a whole record but uses one field |
| Control | Passes a flag that tells the other what to do |
| External | Both depend on the same outside format or device |
| Common | Both use a global variable |
| Content | One changes the inside of the other |

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q69.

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

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q68.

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q54; [December 2019](../../previous-papers/sessions/december-2019.md) Q33, Q89; [November 2020](../../previous-papers/sessions/november-2020.md) Q19, Q50.

## User interface and component design

**Golden rules:** put the user in control, reduce the load on memory, be consistent. Always give undo, clear error messages and shortcuts for experts.

Test it with real users: can they do the task without help?

**Component design** fills in the inside with flowcharts, pseudocode or **decision tables**, which list every mix of conditions with its action.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q52; [November 2021](../../previous-papers/sessions/november-2021.md) Q12.

## More design patterns

| Pattern | Does |
|---|---|
| Decorator | Adds behaviour to one object while running, like toppings on a pizza |
| Proxy | Stands in for an object and controls access to it |
| Composite | Treats one item and a group alike (files and folders) |
| Iterator | Walks through items without showing the inside |
| Template method | Fixed steps; children fill in some |
| Command | Turns a request into an object, so undo is possible |
| Builder | Makes a complicated object step by step |
| Prototype | Copies an existing object |

**Symbolic execution** runs a program with symbols in place of values, to check its paths.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q43, Q45; [July 2018](../../previous-papers/july-2018-paper-2.md) Q12, Q16, Q17.

## UML packages and components

| Diagram | Shows |
|---|---|
| Class | Static structure: classes and links |
| Object | Actual objects at one moment |
| Package | Groups of classes and the **dependencies** between groups |
| Component | Physical parts, their interfaces |
| State machine | States and events of one object |

A dashed arrow means "depends on". A **subsystem** groups parts with a clear interface.

**Coupling by key phrase:** changes another's internal data = **content**; passes a flag = **control**; passes a whole structure = **stamp**; passes simple values = **data**.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q88; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q79, Q139.

## Web design layers and object-oriented steps

**Web app design, top to bottom:** interface → aesthetic (looks) → content → navigation → architecture → component.

**Object-oriented, a common order:** use case and activity diagrams → class diagram → interaction diagrams → state and object diagrams → component and deployment diagrams.

**Localisation:** keep things that belong together in one place. **Encapsulation:** pack data with its functions. **Information hiding:** show only what is needed. **Abstraction:** leave out details.

**Wrapping a ready-made component:** **white-box** (change its code), **grey-box** (use its extension points), **black-box** (work only at its interface).

**Level 0 data flow diagram** = context diagram: the whole system as one circle.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q77; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q23; [December 2023](../../previous-papers/sessions/december-2023.md) Q36, Q79; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q136.

## Rules of good coding

**Before coding:** understand the problem, choose fitting data structures, write the unit tests first.

**While coding:** clear names, short functions, a clean visual layout, simple conditions, comments that say **why**.

**After coding:** walk through the code, run the unit tests, **refactor** (tidy up without changing what it does).

**Self-documenting code** (good names and structure) is a good aim, but it does **not** replace documentation.

**A module** should do one thing. Modules should talk to each other only through the calls meant for that, and not reach into each other's data.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q21; [December 2024](../../previous-papers/sessions/december-2024.md) Q90.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q43: Statements on coupling and cohesion.
- Q45: Pattern that adds behaviour at run time.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q12: Match software engineering terms.
- Q16: Which statements on common, data and stamp coupling are right?
- Q17: Which design pattern restricts access to an object?

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/06-software-design.md), in the style of the exam.

---

[Previous: Requirements](../unit-06/02-requirements.md) · [Next: Software quality](../unit-06/04-software-quality.md)
