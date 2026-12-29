# Paper 2, Unit 6 questions: Software Engineering

[All question pages](README.md)

50 original practice questions, topic by topic in syllabus order. They are not previous-year questions. Then take the [25-question unit test](../paper-2/06-software-engineering.md?id=unit-test).

## 1. Software process models

[Read this topic](../paper-2/unit-06/01-software-process-models.md) before you try questions 1 to 12.

**Q1.** *Choosing a model.* Needs are clear and will not change, and the customer wants strict stages with documents. Which model fits best?

- (A) Extreme programming
- (B) Prototype
- (C) Spiral
- (D) Waterfall

<details><summary>Show answer</summary>

**(D)** Waterfall

Waterfall works when needs are fixed at the start.

</details>

**Q2.** *Risk.* Which model looks at risk again in every round?

- (A) Spiral
- (B) Incremental
- (C) Waterfall
- (D) Prototype

<details><summary>Show answer</summary>

**(A)** Spiral

Each loop of the spiral has a step for risk analysis.

</details>

**Q3.** *Scrum words.* Match each Scrum word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Sprint | **I** | Show the result to the customer |
| **B** | Product backlog | **II** | A fixed short period of work |
| **C** | Daily scrum | **III** | Ordered list of everything wanted |
| **D** | Sprint review | **IV** | Short daily meeting of the team |

Options:

- (A) A-III, B-I, C-IV, D-II
- (B) A-II, B-III, C-IV, D-I
- (C) A-III, B-IV, C-II, D-I
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(B)** A-II, B-III, C-IV, D-I

The team takes items from the product backlog into each sprint.

</details>

**Q4.** *Models by key phrase.* Match.

| | List I | | List II |
|---|---|---|---|
| **A** | RAD | **I** | Several teams, very short cycle, ready parts |
| **B** | Incremental | **II** | Every design step has a matching test step |
| **C** | V-model | **III** | The core product is delivered first |
| **D** | Extreme programming | **IV** | Two people at one computer, tests first |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-II, B-III, C-IV, D-I
- (C) A-I, B-III, C-II, D-IV
- (D) A-III, B-IV, C-II, D-I

<details><summary>Show answer</summary>

**(C)** A-I, B-III, C-II, D-IV

Pair programming and test-first work are practices of extreme programming.

</details>

**Q5.** *Agile ideas.* Which are ideas of the Agile Manifesto?

- **A.** Working software matters more than thick documents
- **B.** Answering change matters more than following a plan
- **C.** Contracts matter more than working with the customer
- **D.** People and talking matter more than tools

Options:

- (A) A, B and C only
- (B) D only
- (C) A, B and D only
- (D) B only

<details><summary>Show answer</summary>

**(C)** A, B and D only

Agile values working with the customer more than contracts.

</details>

**Q6.** *Prototype model.* Put the steps in order.

- **A.** Make a quick design
- **B.** Collect the first needs
- **C.** Customer tries it and comments
- **D.** Build the prototype

Options:

- (A) B, A, D, C
- (B) B, D, A, C
- (C) D, B, A, C
- (D) C, A, D, B

<details><summary>Show answer</summary>

**(A)** B, A, D, C

The loop repeats until the customer is satisfied. Then the real system is built.

</details>

**Q7.** *Prototype.* Read the assertion and the reason, then choose.

- **Assertion A:** A throw-away prototype should not simply become the final product.
- **Reason R:** It is often built quickly, with little care for quality and upkeep.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

Shortcuts that are fine for a trial are dangerous in a real product.

</details>

**Q8.** *Activities.* Which framework activity comes first in the generic process model?

- (A) Planning
- (B) Communication
- (C) Construction
- (D) Modelling

<details><summary>Show answer</summary>

**(B)** Communication

The order is communication, planning, modelling, construction, deployment.

</details>

**Q9.** *Adaptive Software Development.* What are the three phases of Adaptive Software Development?

- (A) Inception, construction, transition
- (B) Predict, measure, control
- (C) Plan, build, test
- (D) Speculate, collaborate, learn

<details><summary>Show answer</summary>

**(D)** Speculation replaces rigid planning because the result is uncertain. Inception, construction and transition belong to the Unified Process.

</details>

**Q10.** *Feature Driven Development.* What is the first activity in Feature Driven Development?

- (A) Build a feature list
- (B) Develop an overall model
- (C) Build by feature
- (D) Plan by feature

<details><summary>Show answer</summary>

**(B)** The order is: overall model, feature list, plan by feature, design by feature, build by feature.

</details>

**Q11.** *Crystal.* A member of the Crystal family of methods is chosen mainly by

- (A) Team size and criticality of the system
- (B) The programming language used
- (C) The number of function points only
- (D) The length of the requirements document

<details><summary>Show answer</summary>

**(A)** More people and higher risk call for heavier methods, shown by darker colours such as Orange and Red.

</details>

**Q12.** *Aspect-oriented development.* Which is the best candidate for a separate aspect?

- (A) The tax formula used in one class
- (B) A sort routine called from one place
- (C) Logging needed in many unrelated modules
- (D) The main function of a program

<details><summary>Show answer</summary>

**(C)** Aspects hold cross-cutting concerns, which would otherwise be repeated across modules.

</details>

## 2. Requirements

[Read this topic](../paper-2/unit-06/02-requirements.md) before you try questions 13 to 17.

**Q13.** *Functional?.* Which is a **functional** requirement?

- (A) The code follows a house style
- (B) The page opens within 2 seconds
- (C) The system is available 99.9% of the time
- (D) The user can cancel an order

<details><summary>Show answer</summary>

**(D)** The user can cancel an order

It says what the system does. The others say how well.

</details>

**Q14.** *Finding needs.* Match each technique with its strength.

| | List I | | List II |
|---|---|---|---|
| **A** | Interview | **I** | Deep answers from a few people |
| **B** | Questionnaire | **II** | Shows what people really do |
| **C** | Observation | **III** | Users see and try an early version |
| **D** | Prototype | **IV** | Answers from very many people |

Options:

- (A) A-I, B-IV, C-II, D-III
- (B) A-I, B-IV, C-III, D-II
- (C) A-III, B-IV, C-I, D-II
- (D) A-III, B-IV, C-II, D-I

<details><summary>Show answer</summary>

**(A)** A-I, B-IV, C-II, D-III

Good projects mix several techniques.

</details>

**Q15.** *Use cases.* Which are true?

- **A.** An actor can be another system
- **B.** «include» means a part that is always done
- **C.** «extend» means a part that is always done
- **D.** A use case describes a goal of the user

Options:

- (A) A, B and C only
- (B) D only
- (C) A, B and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

«extend» is an extra that happens only sometimes.

</details>

**Q16.** *SRS.* "The system shall be fast." What is wrong with this requirement?

- (A) It is functional
- (B) It cannot be tested
- (C) It is too long
- (D) It names a user

<details><summary>Show answer</summary>

**(B)** It cannot be tested

"95% of answers within one second" could be tested.

</details>

**Q17.** *Use cases.* The use case "Apply coupon" is used only sometimes during "Pay bill". The relation is

- (A) Pay bill includes Apply coupon
- (B) Apply coupon generalises Pay bill
- (C) Apply coupon extends Pay bill
- (D) Pay bill extends Apply coupon

<details><summary>Show answer</summary>

**(C)** `extend` is for optional behaviour, and the arrow goes from the optional case to the base case. `include` is for a part that is always used.

</details>

## 3. Software design

[Read this topic](../paper-2/unit-06/03-software-design.md) before you try questions 18 to 25.

**Q18.** *Best cohesion.* Which kind of cohesion is the best?

- (A) Temporal
- (B) Coincidental
- (C) Logical
- (D) Functional

<details><summary>Show answer</summary>

**(D)** Functional

All parts of the module work together on exactly one task.

</details>

**Q19.** *Worst coupling.* Module A changes a variable **inside** module B directly. Which coupling is this?

- (A) Control
- (B) Stamp
- (C) Common
- (D) Content

<details><summary>Show answer</summary>

**(D)** Content

Content coupling is the strongest and the worst.

</details>

**Q20.** *Cohesion.* Order these from weakest to strongest.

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

**Q21.** *Coupling.* Match each kind with an example.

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

**Q22.** *UML.* Match each diagram with its question.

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

**Q23.** *Design patterns.* Match each pattern with its idea.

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

**Q24.** *Good design.* Which are signs of a good design?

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

**Q25.** *MVC.* Read the assertion and the reason, then choose.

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

## 4. Software quality

[Read this topic](../paper-2/unit-06/04-software-quality.md) before you try questions 26 to 31.

**Q26.** *Risk exposure.* A risk has the chance 0.3 and would cost ₹2,00,000. What is the exposure?

- (A) ₹2,00,000
- (B) ₹60,000
- (C) ₹1,40,000
- (D) ₹6,667

<details><summary>Show answer</summary>

**(B)** ₹60,000

0.3 × 2,00,000 = 60,000.

</details>

**Q27.** *CMM levels.* Match each level with its key phrase.

| | List I | | List II |
|---|---|---|---|
| **A** | Initial | **I** | Basic project management |
| **B** | Repeatable | **II** | One written process for the whole organisation |
| **C** | Defined | **III** | Depends on single heroes |
| **D** | Managed | **IV** | Measured with numbers |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-II, B-I, C-III, D-IV
- (C) A-II, B-I, C-IV, D-III
- (D) A-III, B-IV, C-II, D-I

<details><summary>Show answer</summary>

**(A)** A-III, B-I, C-II, D-IV

The fifth level, optimising, keeps improving the process.

</details>

**Q28.** *Availability.* A system runs 190 hours on average between failures and needs 10 hours for repair. What is its availability?

- (A) 95%
- (B) 90%
- (C) 99%
- (D) 5.3%

<details><summary>Show answer</summary>

**(A)** 95%

190/200 = 0.95.

</details>

**Q29.** *Reviews.* Read the assertion and the reason, then choose.

- **Assertion A:** Mistakes should be found as early as possible.
- **Reason R:** A mistake found late costs much more to repair.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

A wrong requirement can spoil design, code and tests.

</details>

**Q30.** *ISO 9126.* Which is NOT one of the six main quality characteristics of ISO 9126?

- (A) Efficiency
- (B) Usability
- (C) Portability
- (D) Testability

<details><summary>Show answer</summary>

**(D)** The six are functionality, reliability, usability, efficiency, maintainability and portability. Testability is a sub-characteristic of maintainability.

</details>

**Q31.** *Risk exposure.* A project planned to reuse 40 components, but only 75% may be usable. Each missing one needs 100 LOC at ₹15 per LOC. If the probability of this risk is 0.6, the risk exposure is

- (A) ₹27,000
- (B) ₹15,000
- (C) ₹36,000
- (D) ₹9,000

<details><summary>Show answer</summary>

**(D)** 10 components must be written: 10 × 100 × 15 = ₹15,000. Exposure = 0.6 × 15,000 = ₹9,000.

</details>

## 5. Estimation and scheduling

[Read this topic](../paper-2/unit-06/05-estimation-and-scheduling.md) before you try questions 32 to 37.

**Q32.** *Function points.* A project has 80 function points and the team makes 5 a week. How long does it take?

- (A) 13 weeks
- (B) 20 weeks
- (C) 16 weeks
- (D) 400 weeks

<details><summary>Show answer</summary>

**(C)** 16 weeks

80/5 = 16.

</details>

**Q33.** *COCOMO modes.* Match each mode with its project.

| | List I | | List II |
|---|---|---|---|
| **A** | Organic | **I** | Small team, familiar problem |
| **B** | Semi-detached | **II** | Used in intermediate COCOMO |
| **C** | Embedded | **III** | Mixed team, medium size |
| **D** | Cost drivers | **IV** | Tight limits of hardware and rules |

Options:

- (A) A-I, B-II, C-IV, D-III
- (B) A-I, B-III, C-IV, D-II
- (C) A-II, B-III, C-I, D-IV
- (D) A-IV, B-III, C-II, D-I

<details><summary>Show answer</summary>

**(B)** A-I, B-III, C-IV, D-II

The last line belongs to a stage of the model, not to a mode.

</details>

**Q34.** *Earned value.* BCWP is ₹90,000 and ACWP is ₹1,00,000. What is the cost performance index?

- (A) 1.90
- (B) 1.11
- (C) 0.10
- (D) 0.90

<details><summary>Show answer</summary>

**(D)** 0.90

90/100 = 0.9: below 1, so the project is too dear.

</details>

**Q35.** *Brooks's law.* Adding people to a late project makes it later, because

- **A.** new people must be trained
- **B.** more people need more talking to each other
- **C.** new people always work more slowly for ever
- **D.** work cannot always be split

Options:

- (A) B, C and D only
- (B) A, B and D only
- (C) A and B only
- (D) A only

<details><summary>Show answer</summary>

**(B)** A, B and D only

With n people there are n(n − 1)/2 possible links.

</details>

**Q36.** *LOC estimation.* The optimistic, most likely and pessimistic sizes of a module are 3000, 5000 and 13,000 LOC. The expected size is

- (A) 5000 LOC
- (B) 6000 LOC
- (C) 8000 LOC
- (D) 7000 LOC

<details><summary>Show answer</summary>

**(B)** (3000 + 4 × 5000 + 13,000)/6 = 36,000/6 = 6000.

</details>

**Q37.** *Timeline chart.* On a timeline (Gantt) chart, a diamond usually marks

- (A) A decision
- (B) A risk
- (C) A milestone
- (D) A task on the critical path

<details><summary>Show answer</summary>

**(C)** Bars show tasks over the calendar. In a flowchart, a diamond is a decision.

</details>

## 6. Testing

[Read this topic](../paper-2/unit-06/06-testing.md) before you try questions 38 to 46.

**Q38.** *Cyclomatic complexity.* A flow graph has 11 edges and 8 nodes, in one piece. What is its cyclomatic complexity?

- (A) 19
- (B) 4
- (C) 3
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

E − N + 2 = 11 − 8 + 2 = 5.

</details>

**Q39.** *Boundary values.* A field accepts whole numbers from 18 to 60. Which set tests just inside, on and just outside the limits?

- (A) 17, 18, 19, 59, 60, 61
- (B) 18, 19, 59, 60
- (C) 17, 61
- (D) 18, 39, 60

<details><summary>Show answer</summary>

**(A)** 17, 18, 19, 59, 60, 61

Mistakes often sit at the edges, so test on both sides of each edge.

</details>

**Q40.** *Tests for coverage.* How many tests are needed at least for 100% **branch** coverage of: if (a > 0) x = 1; if (b > 0) y = 1; ?

- (A) 4
- (B) 3
- (C) 2
- (D) 1

<details><summary>Show answer</summary>

**(C)** 2

One test with both conditions true and one with both false covers all four branches. Path coverage needs 4.

</details>

**Q41.** *Levels.* Match each test with its aim.

| | List I | | List II |
|---|---|---|---|
| **A** | Unit | **I** | The whole product against its needs |
| **B** | Integration | **II** | The customer decides |
| **C** | System | **III** | The links between modules |
| **D** | Acceptance | **IV** | One module alone |

Options:

- (A) A-IV, B-II, C-III, D-I
- (B) A-IV, B-III, C-II, D-I
- (C) A-IV, B-I, C-III, D-II
- (D) A-IV, B-III, C-I, D-II

<details><summary>Show answer</summary>

**(D)** A-IV, B-III, C-I, D-II

This is also the usual order of testing.

</details>

**Q42.** *Which box?.* Match each method with its kind.

| | List I | | List II |
|---|---|---|---|
| **A** | Equivalence partitioning | **I** | Plants small mistakes to check the tests |
| **B** | Boundary value analysis | **II** | Black box, groups of similar inputs |
| **C** | Basis path testing | **III** | White box, independent paths |
| **D** | Mutation testing | **IV** | Black box, edges of the groups |

Options:

- (A) A-II, B-IV, C-III, D-I
- (B) A-IV, B-I, C-III, D-II
- (C) A-I, B-IV, C-III, D-II
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(A)** A-II, B-IV, C-III, D-I

White box needs the code. Black box needs only the description.

</details>

**Q43.** *Regression and others.* Which statements are true?

- **A.** Regression testing repeats old tests after a change
- **B.** Beta testing is done at the developer's place
- **C.** A stub stands in for a module that is called
- **D.** A driver calls the module under test

Options:

- (A) C and D only
- (B) A, C and D only
- (C) A, B and D only
- (D) A, B and C only

<details><summary>Show answer</summary>

**(B)** A, C and D only

Alpha testing is at the developer's place; beta testing is at the user's place.

</details>

**Q44.** *Testing order.* Put these in the usual order.

- **A.** Acceptance testing
- **B.** System testing
- **C.** Integration testing
- **D.** Unit testing

Options:

- (A) D, A, C, B
- (B) A, C, B, D
- (C) D, C, B, A
- (D) D, A, B, C

<details><summary>Show answer</summary>

**(C)** D, C, B, A

Small parts first, the customer last.

</details>

**Q45.** *Exhaustive testing.* Read the assertion and the reason, then choose.

- **Assertion A:** Enough testing proves that a normal program has no mistakes.
- **Reason R:** Trying every possible input would take far too long.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

Testing can show that mistakes exist, not that there are none.

</details>

**Q46.** *Loop testing.* A simple loop allows at most 20 passes. Which set best follows the usual simple-loop tests?

- (A) 1 and 20 passes
- (B) 0, 1, 2, 10, 19, 20 and 21 passes
- (C) 5, 10 and 15 passes
- (D) Only 10 passes

<details><summary>Show answer</summary>

**(B)** The tests are 0, 1, 2, a typical value, n − 1, n and n + 1.

</details>

## 7. Configuration management

[Read this topic](../paper-2/unit-06/07-configuration-management.md) before you try questions 47 to 50.

**Q47.** *Change control.* Put the steps of a change in order.

- **A.** Request for a change
- **B.** New version is released
- **C.** Change and test
- **D.** Study of the effects
- **E.** Decision by the change board

Options:

- (A) A, D, E, C, B
- (B) A, C, E, B, D
- (C) B, D, A, C, E
- (D) A, B, C, D, E

<details><summary>Show answer</summary>

**(A)** A, D, E, C, B

The change board (CCB) prevents uncontrolled changes.

</details>

**Q48.** *Words.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Baseline | **I** | Agreed state that needs control |
| **B** | Version | **II** | Version for another platform or customer |
| **C** | Release | **III** | Version given to customers |
| **D** | Variant | **IV** | One state in the life of an item |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-I, B-IV, C-III, D-II
- (C) A-I, B-III, C-II, D-IV
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-IV, C-III, D-II

A tool such as Git keeps all versions.

</details>

**Q49.** *Reverse engineering.* Which belong to reverse engineering?

- **A.** Recovering a class diagram from code
- **B.** Finding out how a data file is built
- **C.** Writing new requirements for a new product
- **D.** Understanding a program without documents

Options:

- (A) All of them
- (B) B only
- (C) A, B and D only
- (D) B, C and D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

Changing the system afterwards is part of **re-engineering**.

</details>

**Q50.** *Lehman.* One of Lehman's laws says that a program in use

- (A) becomes simpler by itself
- (B) never needs a change
- (C) loses its bugs with time
- (D) must be changed again and again to stay useful

<details><summary>Show answer</summary>

**(D)** must be changed again and again to stay useful

Another law says that it grows more complex unless work is done against it.

</details>
