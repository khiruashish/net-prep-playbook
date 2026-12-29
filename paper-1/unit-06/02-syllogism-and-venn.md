# Syllogism, mood, figure and Venn diagrams

[Unit 6: Logical Reasoning](../06-logical-reasoning.md)

**Syllabus covered:** mood and figure; Venn diagram: simple and multiple use for establishing the validity of arguments.

## Learn

### The syllogism

**Start here.** Two sentences share a middle word. The middle word is a bridge: it joins the other two and then disappears.

> All **mammals** are warm-blooded. All whales are **mammals**. So all whales are warm-blooded.

| Term | Is | Here |
|---|---|---|
| Major (P) | Predicate of the conclusion | Warm-blooded |
| Minor (S) | Subject of the conclusion | Whales |
| **Middle (M)** | In both premises, **never** in the conclusion | Mammals |

The *major premise* contains P and is written first.

**Mood** = the three letters: here **AAA**. **Figure** = the place of M:

| | Figure 1 | Figure 2 | Figure 3 | Figure 4 |
|---|---|---|---|---|
| Major premise | **M** – P | P – **M** | **M** – P | P – **M** |
| Minor premise | S – **M** | S – **M** | **M** – S | **M** – S |

*Shape of the M's:* 1 falls to the right (\\), 2 stands on the right, 3 on the left, 4 falls to the left (/).

There are 4³ = 64 moods × 4 figures = **256** forms. **15** are valid without assuming that the classes have members; **24** with it.

| Figure | Valid without the assumption |
|---|---|
| 1 | AAA (Barbara), EAE (Celarent), AII (Darii), EIO (Ferio) |
| 2 | EAE, AEE, EIO, AOO |
| 3 | IAI, AII, OAO, EIO |
| 4 | AEE, IAI, EIO |

EIO is valid in all four figures. Only figure 1 can prove an A conclusion.

### The rules

| Rule | Fallacy if broken |
|---|---|
| 1. Exactly three terms, each in one sense | **Four terms** |
| 2. M is distributed at least once | **Undistributed middle** |
| 3. A term distributed in the conclusion is distributed in its premise | **Illicit major / minor** |
| 4. Not two negative premises | Exclusive premises |
| 5. One negative premise ⇔ negative conclusion | – |
| 6. Two universal premises do not give a particular conclusion (modern view) | Existential fallacy |

**It follows:** nothing follows from two particular premises, and a particular premise gives only a particular conclusion.

**Worked examples**

1. *All dogs are animals. All cats are animals. So all cats are dogs.* AAA-2. M = animals is the predicate of two A sentences: never distributed. **Undistributed middle.**
2. *All poets are dreamers. No engineers are poets. So no engineers are dreamers.* "Dreamers" is distributed in the conclusion (E) but not in the premise (predicate of A). **Illicit major.**
3. *Light comes from the sun. Feathers are light. So feathers come from the sun.* "Light" has two meanings. **Four terms.**

### Venn diagrams

**Start here.** Draw one circle for each class. **Shade** what is empty. Put **×** where something exists. Then look: is the conclusion already there?

| Proposition | Drawing with two circles |
|---|---|
| A: All S are P | Shade the part of S outside P |
| E: No S are P | Shade the overlap |
| I: Some S are P | × in the overlap |
| O: Some S are not P | × in S outside P |

#### Method for three circles

```mermaid
flowchart LR
  A[Draw S, P, M] --> B["Mark the premises only"] --> C["Universal first, then particular"] --> D["If the place of × is not decided, put it on the line"] --> E{Is the conclusion now visible?}
  E -->|Yes| V[Valid]
  E -->|No| I[Invalid]
```

**Never draw the conclusion.** You only look for it.

![Two Venn diagrams: a valid AAA-1 argument and an invalid one](../../assets/diagrams/venn-syllogism.svg)

**Left, valid (Barbara).** All M are P: shade M outside P. All S are M: shade S outside M. The only part of S that is left lies in P. So "All S are P" can be seen.

**Right, invalid.** All P are M; some S are M. The × belongs in S ∩ M, but it may be inside or outside P, so it stands on the line. "Some S are P" cannot be seen.

#### Exam-style conclusions

*Statements:* All pens are books. Some books are red.

*Conclusions:* I. Some pens are red. II. Some red things are books.

I does not follow: the red books may be other books. II follows by conversion. **Only II.**

**"Either–or" case.** If neither "Some A are B" nor "No A are B" follows alone, but they contradict each other, then "**either I or II**" follows. This works for the pairs I–E and A–O.

**Possibility questions.** "All pens may be red" is *possible* if no statement forbids it.

### Counting with Venn diagrams

In a class of 60: 35 read English, 30 read Hindi, 12 read both. At least one: 35 + 30 − 12 = **53**. None: **7**. Only English: **23**. More in [Counting](../../paper-2/unit-01/03-counting-and-induction.md).

**Expert note: other arguments.** A **sorites** is a chain of syllogisms with the middle conclusions left out. An **enthymeme** has one part unsaid: "He is a politician, so he can speak well" hides "All politicians can speak well". A **dilemma**: "If I speak, they are angry; if I am silent, they are angry; I speak or am silent; so they are angry." It can be answered by *going between the horns* (a third choice) or *taking it by the horns* (denying an if-part).

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. M is the subject of both premises. Which figure is it?
2. No A are B. Some C are A. What follows?
3. Can two negative premises give a valid conclusion?
4. All tables are wood. All chairs are wood. Does "Some tables are chairs" follow?

<details>
<summary>Show answers</summary>

1. **Figure 3**.
2. **Some C are not B** (EIO).
3. **No**.
4. **No**: undistributed middle.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Conclusion.* No birds are mammals. All sparrows are birds. What follows?

- (A) All mammals are birds
- (B) No sparrows are mammals
- (C) Nothing follows
- (D) Some sparrows are mammals

<details><summary>Show answer</summary>

**(B)** No sparrows are mammals

This is the valid form EAE of the first figure.

</details>

**Q2.** *Rules of the syllogism.* Which are true?

- **A.** The middle term must be distributed at least once
- **B.** Two negative premises give no conclusion
- **C.** Two particular premises can give a valid conclusion
- **D.** If one premise is negative, the conclusion is negative

Options:

- (A) A only
- (B) A and B only
- (C) A, B and D only
- (D) All of them

<details><summary>Show answer</summary>

**(C)** A, B and D only

From "some … some" nothing certain follows.

</details>

**Q3.** *Venn.* Of 80 students, 50 play cricket, 40 play football and 20 play both. How many play neither?

- (A) 20
- (B) 0
- (C) 30
- (D) 10

<details><summary>Show answer</summary>

**(D)** 10

50 + 40 − 20 = 70 play at least one game. 80 − 70 = 10.

</details>

**Q4.** *Middle term.* Read the assertion and the reason, then choose.

- **Assertion A:** The middle term appears in both premises.
- **Reason R:** The middle term does not appear in the conclusion.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The reason for A is that the middle term has to link the other two terms.

</details>
