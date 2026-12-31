# Software design

[Unit 6: Software Engineering](../06-software-engineering.md)

*Planning before coding: architecture, coupling, cohesion, object-oriented design, interface design*

**Exam weight:** 31 questions in 16 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

A good kitchen has a place for each kind of work, and you can change the stove without rebuilding the sink. Good software design has the same quality.

### Words you need first

| Word | Meaning |
|---|---|
| **Module** | a separate part |
| **Interface** | how parts talk |
| **Cohesion** | how well things inside belong together |
| **Coupling** | how much parts depend on each other |
| **Pattern** | a known good solution |

### The whole picture

```mermaid
flowchart LR
N0["Data design"]
N1["Architecture"]
N2["Interface design"]
N3["Component design"]
N0 --> N1
N1 --> N2
N2 --> N3
```

### Abstraction

Show the important, hide the detail.

**Picture it:** You drive with a wheel and pedals and need not know the engine.

**Advantages**

- You can think about large systems

**Disadvantages and limits**

- Hidden details can hide slow parts

### Architecture

The large structure: which parts and how they are joined.

**Main points**

- Layered
- Client-server
- Pipe and filter
- Repository
- MVC

**Advantages**

- Decided early, it carries the whole system

**Disadvantages and limits**

- Hard to change later

### Design patterns: the basics

Proven answers to common problems.

**Main points**

- **Creational:** Singleton, Factory
- **Structural:** Adapter, Decorator
- **Behavioural:** Observer, Strategy

**Advantages**

- Experience of others
- Common words in the team

**Disadvantages and limits**

- Used without need, they make simple things complicated

### Separation of concerns and modularity

Divide a big problem into parts, each with one job.

**Advantages**

- Easier to understand, test and share

**Disadvantages and limits**

- Too many tiny parts cost effort in joining them

### Information hiding

A module keeps its inside secret and shows only its interface.

**Advantages**

- Changes stay local

### Functional independence: cohesion and coupling

Aim for high cohesion and low coupling.

**Picture it:** A drawer only for spoons is cohesive. A drawer for "things" is not.

**Main points**

- **Cohesion, best to worst:** functional, sequential, communicational, procedural, temporal, logical, coincidental
- **Coupling, best to worst:** data, stamp, control, external, common, content

**Advantages**

- One change touches one module

### Object-oriented design

Find the classes, their duties and their links. SOLID gives five rules for good classes.

**Advantages**

- Close to the real world, reusable

**Disadvantages and limits**

- Too many classes for a small task

### Data design

Choose data structures and tables. A good choice makes the programs simple.

**Where it is used**

- **Programs that keep data for years:** data lives longer than programs

### User interface design

Let the user be in control, reduce what must be remembered, stay consistent.

**Where it is used**

- Undo button, clear messages, the same place for the same button

### Component-level design

The inside of each part: algorithms, data, interfaces, shown with pseudocode, flowchart or decision table.

**Where it is used**

- The last step before coding

## Learn

### The basics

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

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q60; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q64.

### Design ideas: abstraction, refinement, modularity

- **Abstraction:** say "open the door" without describing the lock.
- **Refinement:** add detail step by step. The reverse of abstraction.
- **Modularity:** divide into parts. Too few parts are hard to understand; too many are hard to join. The best number lies between.
- **Separation of concerns:** solve one matter at a time.
- **Information hiding (Parnas):** hide decisions that may change inside a module.
- **Functional independence:** high cohesion and low coupling together.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q90.

### Cohesion types with examples

```mermaid
flowchart TD
  N0["Functional: best"] --> N1
  N1["Sequential"] --> N2
  N2["Communicational"] --> N3
  N3["Procedural"] --> N4
  N4["Temporal"] --> N5
  N5["Logical"] --> N6
  N6["Coincidental: worst"]
```

| Type, best first | Example |
|---|---|
| Functional | Calculate the tax |
| Sequential | Read → check → format; each output feeds the next |
| Communicational | All work on the same record |
| Procedural | Steps in order, but different data |
| Temporal | Everything done at start-up |
| Logical | "All input functions", chosen by a flag |
| Coincidental | Unrelated bits together |

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q77; [September 2022](../../previous-papers/2022.md?id=september-2022) Q44; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q83; [June 2025](../../previous-papers/2025.md?id=june-2025) Q21.

### Coupling types with examples

```mermaid
flowchart TD
  N0["Data: best"] --> N1
  N1["Stamp"] --> N2
  N2["Control"] --> N3
  N3["External"] --> N4
  N4["Common"] --> N5
  N5["Content: worst"]
```

| Type, best first | Example |
|---|---|
| Data | Passes only the needed values |
| Stamp | Passes a whole record but uses one field |
| Control | Passes a flag that tells the other what to do |
| External | Both depend on the same outside format or device |
| Common | Both use a global variable |
| Content | One changes the inside of the other |

**Asked in:** [June 2025](../../previous-papers/2025.md?id=june-2025) Q69.

### Architectural styles

```mermaid
flowchart LR
  R["Styles"] --> N0["Layers"]
  R --> N1["Pipe and filter"]
  R --> N2["Client-server"]
  R --> N3["Repository: shared data"]
  R --> N4["MVC: model, view, controller"]
```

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

### Design patterns

A **pattern** is a proven answer to a common design problem ("Gang of Four", 23 patterns).

- **Creational:** **Singleton** (only one object), **Factory** (makes objects for you).
- **Structural:** **Adapter** (joins two that do not fit, like a plug adapter), **Facade** (one simple front).
- **Behavioural:** **Observer** (tells all followers of a change, like a channel's subscribers), **Strategy** (swap the method while running).

**Asked in:** [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q68.

### More design patterns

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

### Data design, transform and transaction mapping

**Data design** chooses tables, files and structures; poor data makes good code useless.

In **structured design** a DFD becomes a **structure chart**. **Transform mapping:** data comes in, is changed, and goes out. **Transaction mapping:** one input chooses one of many paths, like a menu.

### Object-oriented design and UML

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

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q54; [December 2019](../../previous-papers/2019.md?id=december-2019) Q33, Q89; [November 2020](../../previous-papers/2020.md?id=november-2020) Q19, Q50.

### UML packages and components

| Diagram | Shows |
|---|---|
| Class | Static structure: classes and links |
| Object | Actual objects at one moment |
| Package | Groups of classes and the **dependencies** between groups |
| Component | Physical parts, their interfaces |
| State machine | States and events of one object |

A dashed arrow means "depends on". A **subsystem** groups parts with a clear interface.

**Coupling by key phrase:** changes another's internal data = **content**; passes a flag = **control**; passes a whole structure = **stamp**; passes simple values = **data**.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q88; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q79, Q139.

### User interface and component design

**Golden rules:** put the user in control, reduce the load on memory, be consistent. Always give undo, clear error messages and shortcuts for experts.

Test it with real users: can they do the task without help?

**Component design** fills in the inside with flowcharts, pseudocode or **decision tables**, which list every mix of conditions with its action.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q52; [November 2021](../../previous-papers/2021.md?id=november-2021) Q12.

### Web design layers and object-oriented steps

**Web app design, top to bottom:** interface → aesthetic (looks) → content → navigation → architecture → component.

**Object-oriented, a common order:** use case and activity diagrams → class diagram → interaction diagrams → state and object diagrams → component and deployment diagrams.

**Localisation:** keep things that belong together in one place. **Encapsulation:** pack data with its functions. **Information hiding:** show only what is needed. **Abstraction:** leave out details.

**Wrapping a ready-made component:** **white-box** (change its code), **grey-box** (use its extension points), **black-box** (work only at its interface).

**Level 0 data flow diagram** = context diagram: the whole system as one circle.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q77; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q23; [December 2023](../../previous-papers/2023.md?id=december-2023) Q36, Q79; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q136.

### Rules of good coding

**Before coding:** understand the problem, choose fitting data structures, write the unit tests first.

**While coding:** clear names, short functions, a clean visual layout, simple conditions, comments that say **why**.

**After coding:** walk through the code, run the unit tests, **refactor** (tidy up without changing what it does).

**Self-documenting code** (good names and structure) is a good aim, but it does **not** replace documentation.

**A module** should do one thing. Modules should talk to each other only through the calls meant for that, and not reach into each other's data.

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q21; [December 2024](../../previous-papers/2024.md?id=december-2024) Q90.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Which cohesion or coupling is it?

Cohesion is inside one module (high is good). Coupling is between modules (low is good).

**1.** A module only finds the square root.

<details><summary>Show the working</summary>

- All parts serve one task.
- **Functional cohesion (best)**

</details>

**2.** The output of one part is the input of the next: read, then sort, then print.

<details><summary>Show the working</summary>

- Data passes along the parts.
- **Sequential cohesion**

</details>

**3.** All parts work on the same student record.

<details><summary>Show the working</summary>

- They share the same data.
- **Communicational cohesion**

</details>

**4.** Parts are together because they are done in a fixed order.

<details><summary>Show the working</summary>

- The order of steps joins them.
- **Procedural cohesion**

</details>

**5.** A module opens files, clears totals and sets the date at the start.

<details><summary>Show the working</summary>

- They happen at the same time.
- **Temporal cohesion**

</details>

**6.** A module does all input: from keyboard, file or network, chosen by a flag.

<details><summary>Show the working</summary>

- The jobs are of a similar kind.
- **Logical cohesion**

</details>

**7.** A module holds unrelated functions put together by chance.

<details><summary>Show the working</summary>

- There is no reason to be together.
- **Coincidental cohesion (worst)**

</details>

**8.** Modules pass only simple values that are needed.

<details><summary>Show the working</summary>

- Each value is used.
- **Data coupling (low, good)**

</details>

**9.** A whole record is passed, but only one field is used.

<details><summary>Show the working</summary>

- More is passed than needed.
- **Stamp coupling**

</details>

**10.** A flag tells the other module what to do.

<details><summary>Show the working</summary>

- One module controls the inside of the other.
- **Control coupling**

</details>

**11.** Two modules use the same global variable.

<details><summary>Show the working</summary>

- A change by one affects the other.
- **Common coupling**

</details>

**12.** One module changes the inside data of another directly.

<details><summary>Show the working</summary>

- It breaks information hiding.
- **Content coupling (worst)**

</details>

**13.** Two modules depend on the same file format from outside.

<details><summary>Show the working</summary>

- A change in the format touches both.
- **External coupling**

</details>

**14.** A module hides its data and shows only its functions.

<details><summary>Show the working</summary>

- Parnas proposed the idea.
- **Information hiding**

</details>

**15.** You first write big steps, and then make each one smaller and clearer.

<details><summary>Show the working</summary>

- Wirth proposed it. It goes from top to bottom.
- **Stepwise refinement**

</details>

**16.** How many modules call this one?

<details><summary>Show the working</summary>

- High fan-in shows good reuse.
- **Fan-in**

</details>

**17.** How many modules does this one call?

<details><summary>Show the working</summary>

- Very high fan-out makes a module hard to understand.
- **Fan-out**

</details>

**18.** Model, view and controller are kept apart.

<details><summary>Show the working</summary>

- The look can change without the data.
- **MVC pattern**

</details>

**19.** Data passes through a row of filters, as in a compiler.

<details><summary>Show the working</summary>

- Each filter changes the data a little.
- **Pipe-and-filter architecture**

</details>

**20.** Which pair is wanted in a good design?

<details><summary>Show the working</summary>

- Modules are then easy to change and reuse.
- **High cohesion and low coupling**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Design ideas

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

#### Cohesion: inside a module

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

#### Coupling: between modules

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

### Levels of design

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

### Object-oriented design and patterns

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

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. A module opens files, sets counters and clears tables at start-up. Which cohesion is it?
2. A function takes a flag that selects one of three actions. Which coupling is it?

<details>
<summary>Show answers</summary>

1. **Temporal**.
2. **Control**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Best cohesion.* Which kind of cohesion is the best?

- (A) Temporal
- (B) Coincidental
- (C) Logical
- (D) Functional

<details><summary>Show answer</summary>

**(D)** Functional

All parts of the module work together on exactly one task.

</details>

**Q2.** *Worst coupling.* Module A changes a variable **inside** module B directly. Which coupling is this?

- (A) Control
- (B) Stamp
- (C) Common
- (D) Content

<details><summary>Show answer</summary>

**(D)** Content

Content coupling is the strongest and the worst.

</details>

**Q3.** *Cohesion.* Order these from weakest to strongest.

- **A.** Coincidental
- **B.** Temporal
- **C.** Functional
- **D.** Communicational

Options:

- (A) A, B, D, C
- (B) C, B, A, D
- (C) D, B, C, A
- (D) A, D, C, B

<details><summary>Show answer</summary>

**(A)** A, B, D, C

The full order is coincidental, logical, temporal, procedural, communicational, sequential, functional.

</details>

**Q4.** *Coupling.* Match each kind with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | Data | **I** | A whole student record is passed, but only the name is used |
| **B** | Stamp | **II** | print(flag) does different jobs for different flags |
| **C** | Control | **III** | area(length, width) gets two numbers |
| **D** | Common | **IV** | Two modules use the same global variable |

Options:

- (A) A-IV, B-I, C-II, D-III
- (B) A-III, B-I, C-II, D-IV
- (C) A-III, B-IV, C-I, D-II
- (D) A-IV, B-I, C-III, D-II

<details><summary>Show answer</summary>

**(B)** A-III, B-I, C-II, D-IV

Pass only the data that is needed: that is data coupling.

</details>

**Q5.** *UML.* Match each diagram with its question.

| | List I | | List II |
|---|---|---|---|
| **A** | Class | **I** | Which messages are sent, in which order? |
| **B** | Sequence | **II** | Which classes exist, and how are they linked? |
| **C** | State | **III** | How does one object change over time? |
| **D** | Use case | **IV** | Who uses the system for what? |

Options:

- (A) A-I, B-II, C-III, D-IV
- (B) A-III, B-I, C-II, D-IV
- (C) A-II, B-I, C-III, D-IV
- (D) A-II, B-I, C-IV, D-III

<details><summary>Show answer</summary>

**(C)** A-II, B-I, C-III, D-IV

Class diagrams are static. The others show behaviour.

</details>

**Q6.** *Design patterns.* Match each pattern with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Singleton | **I** | Create objects without naming the exact class |
| **B** | Observer | **II** | Only one object of the class |
| **C** | Factory | **III** | Tell all listeners about a change |
| **D** | Adapter | **IV** | Make two unlike interfaces fit |

Options:

- (A) A-I, B-III, C-IV, D-II
- (B) A-IV, B-III, C-I, D-II
- (C) A-II, B-III, C-I, D-IV
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(C)** A-II, B-III, C-I, D-IV

Singleton and Factory create objects. Adapter is structural. Observer is about behaviour.

</details>

**Q7.** *Good design.* Which are signs of a good design?

- **A.** High cohesion
- **B.** High coupling
- **C.** Information hiding
- **D.** Clear interfaces

Options:

- (A) C only
- (B) A, B and D only
- (C) A only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(D)** A, C and D only

Aim for high cohesion and **low** coupling.

</details>

**Q8.** *MVC.* Read the assertion and the reason, then choose.

- **Assertion A:** In MVC the look of a page can be changed without touching the business rules.
- **Reason R:** The controller receives the actions of the user.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The reason for A is that the view and the model are separate parts.

</details>

## Past papers

26 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 79, 136, 139 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 21, 69 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 90 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 64 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 36, 79 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 88 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 68, 83 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 21, 23 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 44, 77, 90 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 12 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 19, 50, 77 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 33, 89 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 52 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 54, 60 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q43: Statements on coupling and cohesion.
- Q45: Pattern that adds behaviour at run time.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q12: Match software engineering terms.
- Q16: Which statements on common, data and stamp coupling are right?
- Q17: Which design pattern restricts access to an object?
