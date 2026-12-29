# Software process models

[Back to Unit 6](../06-software-engineering.md)

**Syllabus covered:** software process; generic process model; framework activity, task set and patterns; lifecycle; prescriptive models; project management; component-based, aspect-oriented and formal methods; agile models (XP, ASD, Scrum, DSDM, FDD, Crystal); web engineering.

## Software and process

**Start here.** Writing a small program is like cooking for yourself. Building a banking system is like running a kitchen for 500 guests: you need roles, an order of steps and checks. That order is the *process*.

Software does not wear out as machines do. It *deteriorates*, because each change can bring new faults.

**Pressman's layers**, from the base up: quality focus → **process** → methods → tools.

## The generic model

```mermaid
flowchart LR
  C[Communication] --> P[Planning] --> M[Modelling] --> K[Construction] --> D[Deployment]
  D -.->|feedback| C
```

| Term | Meaning |
|---|---|
| Framework activity | One of the five above, in every project |
| **Umbrella activity** | Runs all the time: tracking, risk, quality, configuration, reviews, measurement, reuse |
| Task set | The real tasks, work products and checks for one activity |
| Process pattern | A proven answer to a common process problem: *stage*, *task* or *phase* pattern |

**Process flow:** linear, iterative, evolutionary (circular), parallel.

**CMMI levels:** 1 Initial, 2 Managed, 3 Defined, 4 Quantitatively managed, 5 Optimising.

## Prescriptive models

| Model | Idea | Use when | Weakness |
|---|---|---|---|
| **Waterfall** | Phases in sequence | Requirements are clear and fixed | Working software comes late; change is costly |
| **V-model** | Waterfall with a test level for each phase | Safety matters | As rigid as waterfall |
| **Incremental** | Deliver in useful pieces | Core needed early | Needs a good overall design |
| **RAD** | Short, parallel, with components (60 to 90 days) | Can be split; many people | Not for high technical risk |
| **Prototyping** | Quick model for feedback | Requirements are unclear | The quick model may be kept as the product |
| **Spiral** (Boehm) | Loops, each with **risk analysis** | Large, risky | Needs risk experts |
| Concurrent | Activities in different states at once | Client-server | Hard to track |
| Unified Process | Use-case driven, architecture-centred, iterative | Object-oriented | Heavy for small work |

```mermaid
flowchart TD
  R[Requirements] --- A[Acceptance test]
  R --> S[System design] --> D[Detailed design] --> C[Code]
  S --- I[System and integration test]
  D --- U[Unit test]
  C --> U --> I --> A
```

**Unified Process phases:** inception, elaboration, construction, transition.

**Evolutionary** models are prototyping and spiral: each round gives a more complete version.

**Trap.** Prototyping asks *what does the user want?* Spiral asks *what can go wrong?* Incremental asks *what can we deliver first?*

## Special models

- **Component-based:** build from ready parts. Steps: find, qualify, adapt, compose, update.
- **Aspect-oriented:** some concerns, such as logging and security, cut across all modules. Put each in an *aspect*. **Spring AOP** does this: *join point* (where), *pointcut* (which ones), *advice* (what to do), *weaving* (joining).
- **Formal methods:** describe the system in mathematics (Z, VDM, B) and *prove* properties. Used in railways and aircraft. Costly and hard to read. **Cleanroom** adds statistical testing.

## Agile

**Start here.** Requirements will change, so make change cheap: short rounds, working software, constant contact with the user.

**The manifesto values** individuals and interactions, working software, customer collaboration, and responding to change *over* processes and tools, documents, contracts and plans. The right side still has value.

| Method | Remember |
|---|---|
| **XP** | Pair programming, test first, refactoring, spikes, small releases, user stories |
| **Scrum** | Sprints, backlog, three roles |
| **ASD** | Speculate → collaborate → learn |
| **DSDM** | 80% of the value in 20% of the time; time is fixed, features vary (MoSCoW) |
| **FDD** | Five steps; features of at most two weeks: "calculate the total of a sale" |
| **Crystal** | A family (Clear, Yellow, Orange, Red) by team size and risk |
| Kanban | Visual board, limit work in progress |

### Scrum

```mermaid
flowchart LR
  PB[Product backlog] --> SP[Sprint planning] --> SB[Sprint backlog] --> S["Sprint: 1 to 4 weeks, daily scrum of 15 minutes"]
  S --> I[Increment] --> R[Review] --> T[Retrospective] --> SP
```

| Role | Decides |
|---|---|
| Product owner | **What**, and in which order |
| Developers | **How** |
| Scrum master | Helps the process, removes obstacles; not a boss |

*Review* looks at the **product**. *Retrospective* looks at the **way of working**. **Velocity** = points finished per sprint. With 120 points left and a velocity of 30: 4 sprints.

## Project management

**The four Ps:** people, product, process, project. Factors in choosing a team structure: difficulty, size, time, modularity, quality, delivery date, communication.

n people have n(n − 1)/2 lines of contact: 5 people 10, 10 people **45**. **Brooks's law:** adding people to a late project makes it later.

## Web engineering

Web applications are used by many unknown users, change all the time and depend on content. So: agile, incremental, with much attention to *security, performance, navigation and appearance*. Models: content, interaction, functional, navigation, configuration. **WebApp design pyramid:** interface, aesthetic, content, navigation, architecture, component.

## Check yourself

1. Which model puts risk first?
2. The customer is not sure what the screens should do. Which model fits?
3. How many lines of contact are there in a team of 8?
4. Is configuration management a framework or an umbrella activity?

<details>
<summary>Show answers</summary>

1. **Spiral**.
2. **Prototyping**.
3. **28**.
4. **Umbrella**.

</details>
