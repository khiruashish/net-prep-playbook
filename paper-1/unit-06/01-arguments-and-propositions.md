# Arguments and propositions

[Unit 6: Logical Reasoning](../06-logical-reasoning.md)

**Syllabus covered:** structure of arguments; argument forms; categorical propositions; uses of language; connotation and denotation; classical square of opposition; deductive and inductive reasoning; analogies.

## Learn

### What is an argument?

**Start here.** In daily life an argument is a quarrel. In logic it is a **claim with reasons**. The reasons are *premises*; the claim is the *conclusion*.

```mermaid
flowchart TD
  N0["Premise 1 + Premise 2"] --> N1
  N1["Therefore"] --> N2
  N2["Conclusion"]
```

> All servers need power. This machine is a server. **So** this machine needs power.

| Shows a premise | Shows a conclusion |
|---|---|
| because, since, for, as | therefore, so, hence, thus |

**Not arguments:** a report, an explanation of a known fact, a command, a conditional sentence alone ("If it rains, we stay").

### Valid, sound, strong

```mermaid
flowchart TD
  A{"Does the conclusion follow?"} -->|No| I["Invalid"]
  A -->|Yes| V["Valid"]
  V --> B{"Are the premises true?"}
  B -->|Yes| S["Sound"]
  B -->|No| U["Valid but not sound"]
```

| Word | Used for | Means |
|---|---|---|
| **True / false** | Statements | Fits the facts |
| **Valid** | Deductive arguments | If the premises were true, the conclusion **would have to be** true |
| **Sound** | Deductive arguments | Valid **and** true premises |
| Strong, cogent | Inductive arguments | Probable; probable with true premises |

**Trap.** Valid is about *form* only. "All fish can fly. All whales are fish. So all whales can fly" is **valid**, but not sound. What is impossible: valid, with true premises and a false conclusion.

| | Deductive | Inductive |
|---|---|---|
| Claims | Certainty | Probability |
| New facts | Cannot weaken it | Can weaken it |
| Goes beyond the premises | No | Yes |

**Kinds of induction:** generalisation, statistical, causal (Mill's methods), prediction, analogy.

### Argument forms

| Valid | Form |
|---|---|
| Modus ponens | If p, q. p. So q |
| Modus tollens | If p, q. Not q. So not p |
| Hypothetical syllogism | If p, q. If q, r. So if p, r |
| Disjunctive syllogism | p or q. Not p. So q |

| **Invalid** | Form |
|---|---|
| Affirming the consequent | If p, q. q. So p |
| Denying the antecedent | If p, q. Not p. So not q |

*Example.* "If it rains, the road is wet. The road is wet. So it rained." Invalid: a water tanker may have passed. More in [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md).

### Categorical propositions

A sentence about two classes, **S** (subject) and **P** (predicate).

| | Form | Quantity | Quality | Distributes |
|---|---|---|---|---|
| **A** | All S are P | Universal | Affirmative | S |
| **E** | No S are P | Universal | Negative | **S and P** |
| **I** | Some S are P | Particular | Affirmative | **None** |
| **O** | Some S are not P | Particular | Negative | P |

*Distributed* = the sentence speaks about **every** member of the class. **Memory aid:** *universals distribute the subject, negatives distribute the predicate*. The letters come from Latin: **A**ff**I**rmo, n**E**g**O**.

"Some" means **at least one**. It does not exclude "all".

#### Into standard form

| Daily sentence | Standard |
|---|---|
| Only members may enter | All who enter are **members** (A, turned round) |
| Not all that glitters is gold | Some glittering things are not gold (O) |
| Nobody but Ravi came | All who came are Ravi |
| Every student is not lazy | Unclear: "none is" or "not all are" |

#### Immediate inference

| Step | How | Valid for |
|---|---|---|
| **Conversion** | Exchange S and P | **E, I**; A only by limitation ("Some P are S"); O never |
| **Obversion** | Change the quality and replace P by non-P | **All four** |
| **Contraposition** | S → non-P, P → non-S | **A, O** |

*Example.* "All cats are animals." Obverse: "No cats are non-animals." Contrapositive: "All non-animals are non-cats." Wrong converse: "All animals are cats."

### Square of opposition

**Start here.** If "All buses are red" is true, what do you know about "Some buses are red" or "No buses are red"? The square answers.

![Square of opposition with A, E, I and O at its corners](../../assets/diagrams/square-of-opposition.svg)

| Relation | Between | Can both be true? | Can both be false? |
|---|---|---|---|
| **Contradictory** | A–O, E–I | No | No |
| **Contrary** | A–E | No | **Yes** |
| **Subcontrary** | I–O | **Yes** | No |
| **Subaltern** | A → I, E → O | Truth goes *down*, falsity goes *up* | – |

| Given | A | E | I | O |
|---|---|---|---|---|
| A true | – | F | T | F |
| E true | F | – | F | T |
| I true | ? | F | – | ? |
| O true | F | ? | ? | – |
| A false | – | ? | ? | T |
| E false | ? | – | T | ? |
| I false | F | T | – | T |
| O false | T | F | T | – |

**Exam pattern.** "Which statement contradicts *All men are honest*?" The answer is "Some men are not honest", **not** "No men are honest".

**Expert note: Boole.** Modern logic does not assume that S has members. Then only the contradictories (the diagonals) remain. The *classical* square of the syllabus assumes that S exists.

### Language

| Use | Purpose | Example |
|---|---|---|
| **Informative** | Gives facts | "Water boils at 100 °C" |
| **Expressive** | Shows feelings | "What a lovely evening!" |
| **Directive** | Causes action | "Close the door" |
| Performative | Does it by saying it | "I promise" |

| | Denotation (extension) | Connotation (intension) |
|---|---|---|
| Is | The *things* named | The *properties* required |
| "Planet" | Mercury, Venus, … | Moves round a star, … |

More properties, fewer things: "book" → "old book" → "old Sanskrit book". Intension grows, extension shrinks: they vary **inversely** (or the extension stays equal).

**Definitions:** stipulative (new), lexical (dictionary), precising (removes vagueness), theoretical, persuasive. *Ambiguous* = several meanings. *Vague* = no sharp border.

### Analogy

**Start here.** "The heart is like a pump." The argument: they are alike in some ways, so they are alike in one more. It is **inductive**.

| Makes it stronger | Makes it weaker |
|---|---|
| More cases | – |
| **Relevant** likenesses | Relevant **differences** |
| Variety among the cases | – |
| A modest conclusion | A bold conclusion |

**Word analogies:** say the relation in a sentence. *Author : novel* = "an author writes a novel", so *composer :* **symphony**.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. Which proposition distributes both terms?
2. "Some students are poets" is false. What follows for "No students are poets"?
3. Can a valid argument have a false conclusion?
4. Convert "No birds are mammals."

<details>
<summary>Show answers</summary>

1. **E**.
2. It is **true** (contradictory).
3. **Yes**, if at least one premise is false.
4. **No mammals are birds**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Four propositions.* Match each letter with its form.

| | List I | | List II |
|---|---|---|---|
| **A** | A | **I** | Some S are P |
| **B** | E | **II** | Some S are not P |
| **C** | I | **III** | All S are P |
| **D** | O | **IV** | No S is P |

Options:

- (A) A-I, B-III, C-IV, D-II
- (B) A-IV, B-II, C-I, D-III
- (C) A-I, B-IV, C-II, D-III
- (D) A-III, B-IV, C-I, D-II

<details><summary>Show answer</summary>

**(D)** A-III, B-IV, C-I, D-II

A and I are positive (from Latin \*affirmo\*), E and O negative (from \*nego\*).

</details>

**Q2.** *Distribution.* Which proposition distributes only its **predicate**?

- (A) I: some S are P
- (B) O: some S are not P
- (C) E: no S is P
- (D) A: all S are P

<details><summary>Show answer</summary>

**(B)** O: some S are not P

A distributes the subject, E both, I none.

</details>

**Q3.** *Opposition.* Match each pair with its relation.

| | List I | | List II |
|---|---|---|---|
| **A** | A and O | **I** | Subaltern: if the first is true, so is the second |
| **B** | A and E | **II** | Subcontrary: not both false |
| **C** | I and O | **III** | Contradictory: exactly one is true |
| **D** | A and I | **IV** | Contrary: not both true |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-II, B-IV, C-III, D-I
- (C) A-II, B-IV, C-I, D-III
- (D) A-III, B-IV, C-I, D-II

<details><summary>Show answer</summary>

**(A)** A-III, B-IV, C-II, D-I

In the modern view with empty classes, only the contradictories remain.

</details>

**Q4.** *Inductive.* "The sun has risen every day, so it will rise tomorrow." The argument is

- (A) inductive
- (B) deductive and valid
- (C) deductive and invalid
- (D) circular

<details><summary>Show answer</summary>

**(A)** inductive

The conclusion is very probable, but it goes beyond the evidence.

</details>
