# Syllogism, mood, figure and Venn diagrams

[Back to Unit 6](../06-logical-reasoning.md)

**Syllabus covered:** mood and figure; Venn diagram: simple and multiple use for establishing the validity of arguments.

## The syllogism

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

## The rules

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

## Venn diagrams

**Start here.** Draw one circle for each class. **Shade** what is empty. Put **×** where something exists. Then look: is the conclusion already there?

| Proposition | Drawing with two circles |
|---|---|
| A: All S are P | Shade the part of S outside P |
| E: No S are P | Shade the overlap |
| I: Some S are P | × in the overlap |
| O: Some S are not P | × in S outside P |

### Method for three circles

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

### Exam-style conclusions

*Statements:* All pens are books. Some books are red.

*Conclusions:* I. Some pens are red. II. Some red things are books.

I does not follow: the red books may be other books. II follows by conversion. **Only II.**

**"Either–or" case.** If neither "Some A are B" nor "No A are B" follows alone, but they contradict each other, then "**either I or II**" follows. This works for the pairs I–E and A–O.

**Possibility questions.** "All pens may be red" is *possible* if no statement forbids it.

## Counting with Venn diagrams

In a class of 60: 35 read English, 30 read Hindi, 12 read both. At least one: 35 + 30 − 12 = **53**. None: **7**. Only English: **23**. More in [Counting](../../paper-2/unit-01/03-counting-induction-probability.md).

**Expert note: other arguments.** A **sorites** is a chain of syllogisms with the middle conclusions left out. An **enthymeme** has one part unsaid: "He is a politician, so he can speak well" hides "All politicians can speak well". A **dilemma**: "If I speak, they are angry; if I am silent, they are angry; I speak or am silent; so they are angry." It can be answered by *going between the horns* (a third choice) or *taking it by the horns* (denying an if-part).

## Check yourself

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
