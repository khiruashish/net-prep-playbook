# Indian logic

[Unit 6: Logical Reasoning](../06-logical-reasoning.md)

**Syllabus covered:** means of knowledge; pramanas: pratyaksha, anumana, upamana, shabda, arthapatti, anupalabdhi; structure and kinds of anumana; vyapti; hetvabhasas.

## Learn

### The question: how do we know?

**Start here.** You say, "There is a fire on the hill." I ask, "How do you know?" You may answer: I *see* it; I see *smoke*; a *trusted person* told me. Indian philosophers studied these sources with great care. A valid source of knowledge is a **pramana**.

| Word | Means |
|---|---|
| Prama | True knowledge |
| **Pramana** | The means to it |
| Prameya | The thing known |
| Pramata | The knower |
| Aprama | Doubt, error, memory, hypothetical argument (*tarka*) in Nyaya |

### Six pramanas

```mermaid
flowchart LR
  R["Pramanas"] --> N0["Pratyaksha: perception"]
  R --> N1["Anumana: inference"]
  R --> N2["Upamana: comparison"]
  R --> N3["Shabda: testimony"]
  R --> N4["Arthapatti: implication"]
  R --> N5["Anupalabdhi: absence"]
```

| Pramana | English | Example |
|---|---|---|
| **Pratyaksha** | Perception | I see the pot |
| **Anumana** | Inference | Smoke on the hill, so fire |
| **Upamana** | Comparison | "A gavaya is like a cow"; in the forest I recognise it |
| **Shabda** | Word of a reliable person or text | A doctor's advice |
| **Arthapatti** | Presumption | Fat Devadatta does not eat by day; so he eats at night |
| **Anupalabdhi** | Non-perception | I do not see a pot here, so it is absent |

**Who accepts how many?**

| School | Number | Which |
|---|---|---|
| **Charvaka** | **1** | Perception |
| **Buddhist, Vaisheshika** | **2** | + inference |
| **Samkhya, Yoga, Jaina** | **3** | + word |
| **Nyaya** | **4** | + comparison |
| **Prabhakara Mimamsa** | **5** | + presumption |
| **Bhatta Mimamsa, Advaita Vedanta** | **6** | + non-perception |

**Memory aid:** each line keeps the ones above it. Nyaya was founded by **Gautama** (Akshapada), Vaisheshika by Kanada. *Navya-Nyaya* (new logic) began with **Gangesha** and his *Tattvachintamani*.

#### Perception (pratyaksha)

Contact of a sense with its object, giving knowledge that is without error and definite.

| | Nirvikalpaka | Savikalpaka |
|---|---|---|
| Is | Undetermined: "something" | Determined: "this is a cow" |

*Laukika* (ordinary): outer by five senses, and inner by the mind. *Alaukika* (extraordinary): *samanyalakshana* (the class in the one), *jnanalakshana* (cold ice is "seen"), *yogaja* (of yogis).

### Inference (anumana)

```mermaid
flowchart TD
  N0["Pratijna: the hill has fire"] --> N1
  N1["Hetu: because it has smoke"] --> N2
  N2["Udaharana: like a kitchen"] --> N3
  N3["Upanaya: this hill has such smoke"] --> N4
  N4["Nigamana: so it has fire"]
```

*Anu* = after, *mana* = knowledge: knowledge that comes **after** other knowledge.

| Term | Is | In the example | Western logic |
|---|---|---|---|
| **Paksha** | The place of the question | Hill | Minor term |
| **Sadhya** | What is to be proved | Fire | Major term |
| **Hetu** (linga) | The reason, the sign | Smoke | Middle term |
| Sapaksha | A sure case *with* the sadhya | Kitchen | – |
| Vipaksha | A sure case *without* it | Lake | – |

#### Five members (panchavayava)

| Member | Example |
|---|---|
| 1. **Pratijna** (claim) | The hill has fire |
| 2. **Hetu** (reason) | Because it has smoke |
| 3. **Udaharana** (rule with example) | Where there is smoke there is fire, as in a kitchen |
| 4. **Upanaya** (application) | This hill has such smoke |
| 5. **Nigamana** (conclusion) | So the hill has fire |

| | Nyaya | Aristotle |
|---|---|---|
| Members | 5 | 3 |
| Example | **Needed** | Not needed |
| Type | Deduction **and** induction; form and truth | Form |

#### Kinds

| By purpose | |
|---|---|
| **Svartha** | For oneself; no need of five members |
| **Parartha** | For others; five members |

| By time and cause (Gautama) | From → to | Example |
|---|---|---|
| **Purvavat** | Cause → effect | Dark clouds, so rain |
| **Sheshavat** | Effect → cause | A muddy, swollen river, so rain upstream |
| **Samanyatodrishta** | General likeness, not cause | Horns, so split hooves |

| By vyapti | Example available |
|---|---|
| Kevalanvayi | Only positive |
| Kevalavyatireki | Only negative |
| **Anvayavyatireki** | Both: kitchen and lake |

### Vyapti

**Start here.** Why may I go from smoke to fire? Because smoke is **never** found without fire. This fixed connection, *without exception and without condition*, is **vyapti**. It is the heart of inference.

```mermaid
flowchart LR
  S[Smoke] -->|always| F[Fire]
  F -.->|not always: red-hot iron| S
```

So smoke is *pervaded* (vyapya) and fire is the *pervader* (vyapaka). **Fire does not prove smoke.** For "fire → smoke" a condition (**upadhi**) is needed: wet fuel.

**How is vyapti known (Nyaya)?** *Anvaya* (both present), *vyatireka* (both absent), *vyabhicharagraha* (no exception seen), *upadhinirasa* (no hidden condition), *tarka* (testing the opposite), *samanyalakshana*.

**Charvaka objects:** nobody has seen *all* cases, so vyapti can never be sure. This is close to **Hume's** problem of induction.

**Paramarsha:** the joined thought "this hill has smoke, which is pervaded by fire". Inference comes right after it.

### Hetvabhasa: false reasons

**Start here.** A good reason (hetu) must: be in the paksha; be in the sapaksha; be absent from the vipaksha; not be contradicted; not be balanced by an equal counter-reason. If one fails, it is a *hetvabhasa*, "what only looks like a reason".

| Hetvabhasa | Fault | Example |
|---|---|---|
| **Asiddha** | The reason itself is not established | "The sky-lotus is fragrant, because it is a lotus" |
| **Savyabhichara** (anaikantika) | Irregular: found also without the sadhya | "Sound is eternal, because it is knowable" (pots are knowable too) |
| **Viruddha** | Proves the **opposite** | "Sound is eternal, because it is **produced**" |
| **Satpratipaksha** | An equal reason proves the contrary | "Eternal, because audible" and "not eternal, because produced" |
| **Badhita** | A stronger source (perception) denies it | "Fire is cold, because it is a substance" |

**Kinds of asiddha:** *ashrayasiddha* (the place does not exist: sky-lotus), *svarupasiddha* (the reason is not in the place: "sound is a quality, because it is visible"), *vyapyatvasiddha* (a condition spoils the vyapti).

**Trap.** *Viruddha* is defeated by itself. *Satpratipaksha* is balanced by **another inference**. *Badhita* is defeated by **another pramana**.

Indian fallacies are mostly about the *truth* of the reason, not only about form.

**Expert note.** Debate in Nyaya: **vada** (for truth), **jalpa** (to win), **vitanda** (only to destroy). The Buddhist **Dignaga** gave the *hetuchakra*, a wheel of nine reasons; **Dharmakirti** based vyapti on identity and causation. The Jaina **syadvada** has seven forms of statement with "in some respect" (*syat*).

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. How many pramanas does Nyaya accept?
2. "The river is swollen, so it rained upstream." Which anumana is it?
3. In "The hill has fire because it has smoke", what is the hill?
4. "Fire is cold because it is a substance." Which hetvabhasa is it?

<details>
<summary>Show answers</summary>

1. **Four**.
2. **Sheshavat**.
3. **Paksha**.
4. **Badhita**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Pramanas.* Match each means of knowledge with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Pratyaksha | **I** | Reliable word |
| **B** | Anumana | **II** | Inference |
| **C** | Upamana | **III** | Comparison |
| **D** | Shabda | **IV** | Perception by the senses |

Options:

- (A) A-IV, B-II, C-I, D-III
- (B) A-I, B-IV, C-III, D-II
- (C) A-IV, B-II, C-III, D-I
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(C)** A-IV, B-II, C-III, D-I

The Nyaya school accepts these four. Mimamsa and Vedanta (Bhatta and Advaita) add Arthapatti and Anupalabdhi.

</details>

**Q2.** *Arthapatti.* "Devadatta is fat but does not eat by day. So he must eat at night." This is

- (A) Arthapatti (postulation)
- (B) Anupalabdhi (non-perception)
- (C) Pratyaksha (perception)
- (D) Upamana (comparison)

<details><summary>Show answer</summary>

**(A)** Arthapatti (postulation)

Something not seen is assumed, because the facts cannot be explained without it.

</details>

**Q3.** *Anupalabdhi.* "There is no jar on the table, because I do not see one." This knowledge of absence is

- (A) Upamana
- (B) Smriti
- (C) Shabda
- (D) Anupalabdhi

<details><summary>Show answer</summary>

**(D)** Anupalabdhi

What could be seen if it were there, and is not seen, is known to be absent.

</details>

**Q4.** *Inference.* Which terms belong to the structure of anumana?

- **A.** Paksha (the place in question)
- **B.** Sadhya (what is to be proved)
- **C.** Hetu (the reason)
- **D.** Shabda (testimony)

Options:

- (A) A and C only
- (B) A, B and C only
- (C) A only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(B)** A, B and C only

Vyapti is the constant link between hetu and sadhya. Shabda is a separate means of knowledge.

</details>
