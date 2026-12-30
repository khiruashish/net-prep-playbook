# Teaching: concept, objectives and levels

[Unit 1: Teaching Aptitude](../01-teaching-aptitude.md)

**Syllabus covered:** teaching: concept, objectives, levels (memory, understanding, reflective), characteristics and basic requirements.

## Learn

### What is teaching?

**Start here.** A senior engineer shows a new joiner how to fix a failing build. She explains, asks questions, lets him try, and corrects him. In the end he can do it alone. That is teaching: *planned help that causes learning*. If he learned nothing, she talked but did not teach.

Teaching is a **triadic** relation: teacher, learner and content.

| Term | Aim | Freedom to question | Example |
|---|---|---|---|
| Teaching | Understanding, values, thinking | High | Why do we normalise tables? |
| Instruction | Knowledge and skill in a set matter | Some | A module on SQL joins |
| Training | Skill through practice | Little | Typing, fire drill |
| Conditioning | A fixed response | Very little | Standing up at the bell |
| Indoctrination | Belief without reasons | **None** | Propaganda |

```mermaid
flowchart LR
  C[Conditioning] --> T[Training] --> I[Instruction] --> N[Indoctrination]
  C -.->|shapes conduct| T
  I -.->|shapes knowledge and belief| N
```

This is the **teaching continuum** of Thomas Green. Conditioning and training work on *conduct*; instruction and indoctrination on *knowledge and belief*. The middle ones, training and instruction, use more *intelligence* and are nearest to teaching.

**Trap.** All instruction is not teaching, and learning can take place without teaching.

### Characteristics

Good teaching is purposeful, planned, interactive, learner-centred, flexible, and open to correction. It is an **art** (style, feeling for the class) and a **science** (tested methods).

**Basic requirements:** teacher, learner, content, aims, method, suitable environment.

| Variables of teaching | Which |
|---|---|
| Independent | Teacher |
| Dependent | Learner |
| Intervening | Content, method, motivation, environment |

### Phases and operations

```mermaid
flowchart TD
  N0["Before class: plan"] --> N1
  N1["During class: teach and respond"] --> N2
  N2["After class: test and improve"] --> N0
```

| Phase (Jackson) | Work |
|---|---|
| **Pre-active** | Set aims, choose content, plan |
| **Interactive** | Present, question, observe, respond |
| **Post-active** | Evaluate, reflect, change the plan |

*Exam pattern.* "Preparing a test before the course" is pre-active. "Changing an example when faces look puzzled" is interactive.

### Aims and objectives

| Aim | Objective |
|---|---|
| Broad, long term | Narrow, can be observed |
| "Develop logical thinking" | "Given a table, the student can find its keys" |

**Mager's three parts of a good objective:** *performance* (find the keys), *condition* (given a table), *criterion* (in 5 minutes, without a mistake).

**Trap.** "Understand", "know" and "appreciate" cannot be observed. "List", "explain" and "solve" can.

#### Bloom's taxonomy

**Start here.** To judge a recipe you must first be able to cook, and to cook you must remember the ingredients. Thinking grows in levels.

```mermaid
flowchart BT
  A["1 Remember: list the normal forms"] --> B["2 Understand: explain 3NF in your words"]
  B --> C["3 Apply: normalise this table"]
  C --> D["4 Analyse: find why this design is slow"]
  D --> E["5 Evaluate: judge which design is better"]
  E --> F["6 Create: design a new schema"]
```

| 1956 (Bloom) | 2001 (Anderson and Krathwohl) |
|---|---|
| Knowledge | Remember |
| Comprehension | Understand |
| Application | Apply |
| Analysis | Analyse |
| Synthesis | **Evaluate** |
| Evaluation | **Create** |

The new version uses verbs and exchanges the top two. It also adds four kinds of knowledge: *factual, conceptual, procedural, metacognitive*.

| Domain | Levels, low to high |
|---|---|
| Affective (Krathwohl) | Receiving, responding, valuing, organisation, characterisation |
| Psychomotor (Dave) | Imitation, manipulation, precision, articulation, naturalisation |

*Example, psychomotor.* A new driver copies the instructor (imitation); years later she drives without thinking (naturalisation).

### Levels of teaching

**Start here.** You can *repeat* a formula, *see why* it works, or *use it to attack a new problem*. These are the three levels.

```mermaid
flowchart TD
  N0["Memory level: remember facts (Herbart)"] --> N1
  N1["Understanding level: see the meaning (Morrison)"] --> N2
  N2["Reflective level: solve problems (Hunt)"]
```

| | Memory | Understanding | Reflective |
|---|---|---|---|
| Linked with | Herbart | Morrison | Hunt |
| Thinking | Least | Middle | Most |
| Centre | Teacher | Teacher and learner | **Problem and learner** |
| Method | Drill, repetition | Lecture with discussion | Problem solving, projects |
| Motivation | Mostly from outside | Both | Mostly from inside |
| Test | Recall, objective | Essay, objective | Essay, open problem |
| Climate | Controlled | Active | Open, free |

**The steps of each model**

| Herbart (memory) | Morrison (understanding) | Hunt (reflective) |
|---|---|---|
| Preparation | Exploration | Create a problem |
| Presentation | Presentation | Form hypotheses |
| Association | Assimilation | Collect data to test them |
| Generalisation | Organisation | Draw a conclusion |
| Application | Recitation | – |

(In many books Herbart's plan has five steps as above; some add *statement of aim*.)

**Trap.** The memory level is not bad. It is the base: nobody can reflect without facts. It becomes a fault only when teaching stops there.

**Expert note.** **Bruner:** knowledge grows *enactive* (doing) → *iconic* (pictures) → *symbolic* (words, formulas), and any subject can be taught in an honest form at any age through a *spiral curriculum*. **Ausubel:** meaningful learning links new ideas to old ones; an *advance organiser* prepares the link.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. "The student will know the OSI model." Why is this a weak objective?
2. Which level of revised Bloom is "compare two scheduling algorithms"?
3. Which level of teaching has the learner define the problem?
4. A teacher studies the test results and changes next week's plan. Which phase is it?

<details>
<summary>Show answers</summary>

1. **"Know" cannot be observed**. Better: "name the seven layers and one task of each".
2. **Analyse**.
3. **Reflective**.
4. **Post-active**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Nature of teaching.* Teaching is called a **tripolar** process because it links

- (A) planning, action and evaluation
- (B) memory, understanding and reflection
- (C) the teacher, the learner and the subject matter
- (D) the teacher, the parent and the learner

<details><summary>Show answer</summary>

**(C)** the teacher, the learner and the subject matter

John Dewey and others saw the subject matter as the third pole beside teacher and learner.

</details>

**Q2.** *Levels of teaching.* Match each level with what the learner mainly does.

| | List I | | List II |
|---|---|---|---|
| **A** | Memory level | **I** | Learns freely by own interest |
| **B** | Understanding level | **II** | Solves an open problem |
| **C** | Reflective level | **III** | Sees links and explains with examples |
| **D** | Autonomous development level | **IV** | Repeats facts |

Options:

- (A) A-IV, B-III, C-II, D-I
- (B) A-IV, B-II, C-III, D-I
- (C) A-II, B-III, C-I, D-IV
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(A)** A-IV, B-III, C-II, D-I

The first three are linked with Herbart, Morrison and Hunt.

</details>

**Q3.** *Revised Bloom.* Put these verbs in order from the lowest to the highest level of the revised taxonomy.

- **A.** Design
- **B.** Compare
- **C.** Explain
- **D.** List

Options:

- (A) B, C, D, A
- (B) D, C, A, B
- (C) D, A, B, C
- (D) D, C, B, A

<details><summary>Show answer</summary>

**(D)** D, C, B, A

They stand for remember, understand, analyse and create.

</details>

**Q4.** *Domains of learning.* "The student handles the microscope without damaging the slide." Which domain is this?

- (A) Cognitive
- (B) Psychomotor
- (C) Affective
- (D) Social

<details><summary>Show answer</summary>

**(B)** Psychomotor

It is a skill of the hands. Knowledge is cognitive, and feelings and values are affective.

</details>

**Q5.** *Teaching and learning.* Read the assertion and the reason, then choose.

- **Assertion A:** Teaching can take place without learning.
- **Reason R:** Learning depends also on the readiness and effort of the learner.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

A lesson can be given and still not be understood, because the learner also has to do a part.

</details>
