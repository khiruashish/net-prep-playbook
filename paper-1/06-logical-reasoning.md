# Paper 1, Unit 6: Logical Reasoning

[Back to index](../README.md)

## 1. Syllabus checklist

- [ ] Structure of arguments: argument forms, structure of categorical propositions, mood and figure
- [ ] Formal and informal fallacies, uses of language, connotation and denotation, classical square of opposition
- [ ] Deductive vs inductive reasoning
- [ ] Analogies
- [ ] Venn diagrams for validity
- [ ] Indian logic: means of knowledge
- [ ] Pramanas: pratyaksha, anumana, upamana, shabda, arthapatti, anupalabdhi
- [ ] Structure and kinds of anumana, vyapti, hetvabhasa

Compared with the official UGC NET syllabus PDF (code 00) on 26 December 2026. It says that five questions are set from each unit.

## 2. Concept notes

This section is the short version for revision. For step-by-step explanations with diagrams, read the detailed notes:

- [Arguments and propositions](unit-06/01-arguments-and-propositions.md)
- [Syllogism, mood, figure and Venn diagrams](unit-06/02-syllogism-and-venn.md)
- [Fallacies](unit-06/03-fallacies.md)
- [Indian logic](unit-06/04-indian-logic.md)

### 2.1 Arguments

An **argument** has premises (reasons) and a conclusion. Conclusion words: therefore, so, hence. Premise words: because, since, for.

| Term | Applies to | Meaning |
|---|---|---|
| True / false | Statements | Agrees with facts or not |
| **Valid** / invalid | Deductive arguments | If premises were true, the conclusion would have to be true |
| **Sound** | Deductive arguments | Valid **and** all premises true |
| Strong / weak | Inductive arguments | Premises make the conclusion probable or not |
| Cogent | Inductive arguments | Strong and premises true |

A valid argument *may* have false premises and a false conclusion: "All birds are fish. All fish are cars. So all birds are cars." It cannot have **true premises with a false conclusion**.

| Deductive | Inductive |
|---|---|
| Claims certainty | Claims probability |
| Conclusion is contained in the premises | Conclusion goes beyond the premises |
| Judged valid/invalid | Judged strong/weak |

### 2.2 Common argument forms

| Name | Form | Valid? |
|---|---|---|
| Modus ponens | If P then Q. P. So Q. | Yes |
| Modus tollens | If P then Q. Not Q. So not P. | Yes |
| Hypothetical syllogism | If P then Q. If Q then R. So if P then R. | Yes |
| Disjunctive syllogism | P or Q. Not P. So Q. | Yes |
| Affirming the consequent | If P then Q. Q. So P. | **No** |
| Denying the antecedent | If P then Q. Not P. So not Q. | **No** |

### 2.3 Categorical propositions

| Type | Form | Quantity, quality | Subject distributed? | Predicate distributed? |
|---|---|---|---|---|
| **A** | All S are P | Universal affirmative | Yes | No |
| **E** | No S are P | Universal negative | Yes | Yes |
| **I** | Some S are P | Particular affirmative | No | No |
| **O** | Some S are not P | Particular negative | No | Yes |

A term is *distributed* if the statement speaks about every member of its class. "Some" means at least one.

### 2.4 Square of opposition (traditional)

```text
      A ------ contrary ------ E
      | \                    / |
subalt|   \ contradictory  /   |subalt
      |     \            /     |
      I ---- subcontrary ----- O
```

| Relation | Pair | Rule |
|---|---|---|
| Contradictory | A and O, E and I | Always opposite truth values |
| Contrary | A and E | Cannot both be true; may both be false |
| Subcontrary | I and O | Cannot both be false; may both be true |
| Subalternation | A to I, E to O | Truth moves down; falsity moves up |

| Given | A | E | I | O |
|---|---|---|---|---|
| A true | T | F | T | F |
| E true | F | T | F | T |
| I true | ? | F | T | ? |
| O true | F | ? | ? | T |
| A false | F | ? | ? | T |
| E false | ? | F | T | ? |
| I false | F | T | F | T |
| O false | T | F | T | F |

In modern (Boolean) logic, only the contradictories remain, because "All S are P" does not claim that any S exists.

**Immediate inferences**

- **Conversion** (exchange S and P): valid for E and I; A converts only by limitation to I; O has no conversion.
- **Obversion** (change quality and negate the predicate): valid for all. "All S are P" becomes "No S are non-P".
- **Contraposition:** valid for A and O. "All S are P" becomes "All non-P are non-S".

### 2.5 Syllogism, mood and figure

Three terms: **major** (predicate of the conclusion, P), **minor** (subject of the conclusion, S), **middle** (M, in both premises only). The major premise contains P and is written first.

**Mood** is the three proposition letters, such as AAA. **Figure** is the position of M:

| Figure | Major premise | Minor premise |
|---|---|---|
| 1 | M-P | S-M |
| 2 | P-M | S-M |
| 3 | M-P | M-S |
| 4 | P-M | M-S |

4 × 4 × 4 = 64 moods, × 4 figures = **256** forms. Of these, **15** are valid in modern logic and **24** in traditional logic (which assumes that the classes are not empty).

**Rules**

1. Exactly three terms, each used in the same sense.
2. The middle term is distributed at least once.
3. A term distributed in the conclusion must be distributed in its premise.
4. Two negative premises give no conclusion.
5. A negative premise needs a negative conclusion, and the reverse.
6. (Modern) Two universal premises cannot give a particular conclusion.

Also: two particular premises give no valid conclusion.

### 2.6 Venn diagrams

- Shade an area = it is **empty** (universal statements).
- Put **x** = at least one member (particular statements).
- Draw universal premises first. The argument is valid if the conclusion can already be read from the diagram. If x would sit on a line, its place is not decided.

### 2.7 Informal fallacies

| Fallacy | Mistake | Example |
|---|---|---|
| Ad hominem | Attacks the person | "Ignore his proof, he is rude." |
| Straw man | Attacks a distorted version | "You want fewer tests, so you hate standards." |
| Ad populum | Popular, so true | "Everyone believes it." |
| Ad verecundiam | Unsuitable authority | A film star on vaccines |
| Ad ignorantiam | Not disproved, so true | "Nobody has disproved ghosts." |
| Ad baculum | Threat | "Agree or lose your job." |
| Ad misericordiam | Pity | "Pass me, I was unwell." |
| Post hoc | After it, so because of it | "I wore blue and won." |
| Slippery slope | Unsupported chain of results | "One late class, then no degree." |
| False dilemma | Only two choices presented | "With us or against us." |
| Begging the question | Conclusion assumed in a premise | "He is honest because he never lies." |
| Hasty generalisation | Few cases to a rule | "Two were late, so all are." |
| Accident | Rule applied to an exceptional case | "Cutting is a crime, so surgeons are criminals." |
| Equivocation | A word changes its meaning | bank/bank |
| Amphiboly | Ambiguous grammar | "I saw the man with a telescope." |
| Composition | Parts to whole | "Each player is great, so the team is." |
| Division | Whole to parts | "The team is great, so each player is." |
| Red herring | Changes the topic | |

**Formal fallacies** are errors of form: undistributed middle, illicit major/minor, four terms, affirming the consequent.

### 2.8 Language, connotation and denotation

**Uses of language:** informative (states facts), expressive (shows feeling), directive (commands or asks).

**Denotation (extension):** all objects to which a term applies. **Connotation (intension):** the shared attributes in its meaning. As intension increases, extension generally decreases: "engineer" to "Indian civil engineer".

### 2.9 Analogies

An argument from analogy infers that similar things share a further property. It is **inductive**. It is stronger with more relevant similarities, varied cases and a modest conclusion, and weaker with relevant differences.

Word analogy: state the relation in a sentence. "Doctor : hospital :: teacher : school" (worker and workplace).

### 2.10 Indian logic

**Prama** is valid knowledge; **pramana** is a means of valid knowledge; **prameya** is the object known; **pramata** is the knower.

| Pramana | Meaning | Example |
|---|---|---|
| Pratyaksha | Perception | Seeing a pot |
| Anumana | Inference | Smoke, so fire |
| Upamana | Comparison | Recognising a gavaya because it is like a cow |
| Shabda | Reliable testimony | Words of a trustworthy person |
| Arthapatti | Postulation or presumption | Devadatta is fat and does not eat by day, so he eats at night |
| Anupalabdhi | Non-apprehension | Knowing that there is no jar on the table |

| School | Accepts |
|---|---|
| Charvaka | Perception only |
| Buddhism, Vaisheshika | Perception, inference |
| Samkhya, Yoga, Jainism | Perception, inference, testimony |
| Nyaya | The above plus comparison (4) |
| Prabhakara Mimamsa | The four plus arthapatti (5) |
| Bhatta Mimamsa, Advaita Vedanta | All six |

**Perception** is *nirvikalpaka* (indeterminate, before naming) and *savikalpaka* (determinate, with name and class).

**Terms of anumana**

| Term | Role | In "The hill has fire because it has smoke" |
|---|---|---|
| Paksha | Subject, minor term | Hill |
| Sadhya | What is to be proved, major term | Fire |
| Hetu / linga | Reason, middle term | Smoke |
| Vyapti | Invariable relation of hetu and sadhya | Wherever smoke, there fire |
| Paramarsha | Knowing that the paksha has the hetu that is pervaded by the sadhya | This hill has smoke that is always with fire |

**Five members of a Nyaya argument (pararthanumana)**

1. **Pratijna** (claim): The hill has fire.
2. **Hetu** (reason): Because it has smoke.
3. **Udaharana** (general rule with example): Wherever there is smoke there is fire, as in a kitchen.
4. **Upanaya** (application): This hill has such smoke.
5. **Nigamana** (conclusion): Therefore the hill has fire.

**Kinds of anumana**

- By purpose: **svartha** (for oneself), **parartha** (for others, five members).
- By direction: **purvavat** (cause to effect: clouds, so rain), **sheshavat** (effect to cause: swollen river, so past rain), **samanyatodrishta** (from general observation, not cause).
- By vyapti: **kevalanvayi** (only positive), **kevalavyatireki** (only negative), **anvaya-vyatireki** (both).

**Hetvabhasa** (fallacies of the reason) in Nyaya:

| Hetvabhasa | Problem | Example |
|---|---|---|
| Asiddha | The reason is unproved in the subject | "The sky-lotus is fragrant because it is a lotus." |
| Viruddha | The reason proves the opposite | "Sound is eternal because it is produced." |
| Savyabhichara / anaikantika | The reason is irregular; it also goes with the opposite | "The hill has smoke because it has fire." |
| Satpratipaksha | An equally strong counter-reason exists | "Sound is eternal, as audible" vs "non-eternal, as produced" |
| Badhita | A stronger pramana contradicts it | "Fire is cold because it is a substance." |

## 3. Comparison to remember

| Aristotelian syllogism | Nyaya inference |
|---|---|
| Three statements | Five members (for others) |
| Formal and deductive | Form with an example; deduction supported by observation |

## 4. Formulas and rules

- Syllogistic forms: 4³ × 4 = 256.
- A **contradiction** needs opposite truth values in every case: A-O and E-I.
- "P only if Q" means P → Q. "P if Q" means Q → P.
- P → Q is equivalent to ¬Q → ¬P.

## 5. Solved examples

**1.** "Some students are not poets" is false. What follows? O false means A **true**, E false, I true.

**2.** *All dogs are animals. All cats are animals. So all dogs are cats.* The middle term "animals" is the predicate of two A statements, so it is **undistributed**. Invalid.

**3.** *No reptiles are mammals. All snakes are reptiles. So no snakes are mammals.* Mood **EAE**, figure 1 (M-P, S-M). Valid (Celarent).

**4.** "If it rains, the match stops. The match stopped. So it rained." **Affirming the consequent**, invalid. Another cause is possible.

**5.** Contradictory of "All judges are fair" is "**Some judges are not fair**", not "No judges are fair" (contrary).

**6.** Obvert "Some metals are not magnetic": "**Some metals are non-magnetic**".

**7.** "Sound is a quality because it is visible." Sound is not visible, so the reason is absent from the subject: **asiddha**.

## 6. Common traps

- Valid does not mean true.
- Contrary is not contradictory.
- "Some" does not mean "not all".
- Inference from smoke to fire is fine; from fire to smoke is irregular (a red-hot iron ball).
- Post hoc is about time order; slippery slope about a chain of future events.

## 7. Memory aids

- Distribution: **A**S **E**B **I**N **O**P: **A** Subject, **E** Both, **I** Neither, **O** Predicate.
- A and I from *AffIrmo*; E and O from *nEgO*.
- Figure 1: the middle terms form a line sloping down from left to right.

## 8. Quick revision

- Sound = valid + true premises.
- A-O and E-I are contradictories.
- E and I convert simply.
- Middle term must be distributed at least once.
- Nyaya: four pramanas; Charvaka: one; Advaita: six.
- Pratijna, hetu, udaharana, upanaya, nigamana.
- Vyapti is the foundation of inference.
- Purvavat: cause to effect. Sheshavat: effect to cause.

## 9. Practice MCQs

Original NET-style questions. Try all 25 in 30 minutes before opening the key.

**Q1.** If "All artists are dreamers" is true, which must be false?

- (A) Some artists are not dreamers
- (B) Some artists are dreamers
- (C) Some dreamers are not artists
- (D) All dreamers are artists

**Q2.** If "No planets are stars" is false, then by the traditional square

- (A) "Some planets are not stars" is true
- (B) "Some planets are stars" is true
- (C) "Some planets are stars" is false
- (D) "All planets are stars" is true

**Q3.** Which proposition distributes both of its terms?

- (A) Some S are P
- (B) All S are P
- (C) Some S are not P
- (D) No S are P

**Q4.** "If the server is down, the site fails. The site has failed. So the server is down." This is

- (A) Denying the antecedent
- (B) Affirming the consequent
- (C) Modus tollens
- (D) Modus ponens

**Q5.** A deductive argument is sound when

- (A) Most people accept it
- (B) It is valid, whatever its premises
- (C) It is valid and all its premises are true
- (D) Its conclusion is true

**Q6.** Identify the mood and figure: "All poets are thinkers. Some teachers are poets. So some teachers are thinkers."

- (A) AIO, figure 2
- (B) IAI, figure 1
- (C) AII, figure 1
- (D) AII, figure 3

**Q7.** "All roses are flowers. All lilies are flowers. So all roses are lilies." The formal fallacy is

- (A) Undistributed middle
- (B) Exclusive premises
- (C) Four terms
- (D) Illicit major

**Q8.** "Do not accept her budget figures; she failed mathematics in school." This is

- (A) Post hoc
- (B) Straw man
- (C) Ad baculum
- (D) Ad hominem

**Q9.** "Each brick is light, so the wall is light." The fallacy is

- (A) Accident
- (B) Composition
- (C) Division
- (D) Equivocation

**Q10.** Match the pramana with its example.<br>
I. Upamana, II. Arthapatti, III. Anupalabdhi, IV. Anumana<br>
a. Knowing the absence of a book on a table<br>
b. Knowing fire from smoke<br>
c. Knowing an unseen animal by its likeness to a cow<br>
d. Assuming that a person who fasts by day but stays fat eats at night

- (A) I-c, II-d, III-a, IV-b
- (B) I-a, II-d, III-c, IV-b
- (C) I-c, II-b, III-a, IV-d
- (D) I-d, II-c, III-a, IV-b

**Q11.** In "The hill has fire because it has smoke", the hill is the

- (A) Vyapti
- (B) Paksha
- (C) Sadhya
- (D) Hetu

**Q12.** Arrange the five members of Nyaya inference.<br>
A. Upanaya, B. Hetu, C. Nigamana, D. Pratijna, E. Udaharana

- (A) D, E, B, A, C
- (B) D, B, E, A, C
- (C) D, B, A, E, C
- (D) B, D, E, A, C

**Q13.** The Charvaka school accepts as a valid means of knowledge

- (A) Perception and inference
- (B) Perception, inference and testimony
- (C) Perception only
- (D) All six pramanas

**Q14.** "Sound is eternal because it is produced." The hetvabhasa is

- (A) Satpratipaksha
- (B) Asiddha
- (C) Viruddha
- (D) Badhita

**Q15.** Inferring past rain from a swollen river is

- (A) Purvavat
- (B) Upamana
- (C) Sheshavat
- (D) Kevalanvayi

**Q16.** **Assertion (A):** An argument with a false conclusion can be valid.<br>
**Reason (R):** Validity concerns the relation between premises and conclusion, not their actual truth.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

**Q17.** **Assertion (A):** "Some S are P" and "Some S are not P" cannot both be true.<br>
**Reason (R):** I and O propositions are subcontraries.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

**Q18.** The converse of "No fish are mammals" is

- (A) Some mammals are not fish
- (B) No mammals are fish
- (C) All mammals are non-fish
- (D) All mammals are fish

**Q19.** The obverse of "All squares are rectangles" is

- (A) No rectangles are squares
- (B) Some squares are rectangles
- (C) No squares are non-rectangles
- (D) All rectangles are squares

**Q20.** As a term's connotation (intension) becomes richer, its denotation (extension) generally

- (A) Becomes infinite
- (B) Increases
- (C) Decreases
- (D) Becomes universal

**Q21.** In a Venn diagram, a shaded region means that the region

- (A) Has no members
- (B) Has at least one member
- (C) Has all members
- (D) Is unknown

**Q22.** "No one has proved that the theory is wrong, so it must be right." This is an appeal to

- (A) Pity
- (B) Force
- (C) Authority
- (D) Ignorance

**Q23.** Which statements are correct?<br>
I. Two negative premises cannot give a valid syllogism.<br>
II. Two particular premises cannot give a valid syllogism.<br>
III. A term distributed in the conclusion may be undistributed in its premise.

- (A) I and III only
- (B) I, II and III
- (C) II and III only
- (D) I and II only

**Q24.** "Close the door immediately!" shows mainly which use of language?

- (A) Expressive
- (B) Informative
- (C) Descriptive
- (D) Directive

**Q25.** The invariable relation between smoke and fire on which an inference depends is

- (A) Vyapti
- (B) Pratijna
- (C) Paramarsha
- (D) Upamana

## 10. Answer key with explanations

<details>
<summary>Show answers</summary>

1. **(A)** A and O are contradictories. "All dreamers are artists" is undetermined, not necessarily false.
2. **(B)** E and I are contradictories, so a false E makes I true. A and O stay undetermined.
3. **(D)** E distributes both. A distributes only the subject, O only the predicate, I neither.
4. **(B)** The second premise affirms the "then" part. The site may have failed for another reason.
5. **(C)** Soundness needs both conditions. A valid argument with a false premise is not sound.
6. **(C)** Major premise M-P is A, minor S-M is I, conclusion I. Middle is subject then predicate, which is figure 1.
7. **(A)** "Flowers" is the predicate of two A statements and is not distributed. There are only three terms.
8. **(D)** It attacks the person, not the figures. No threat is made and no argument is distorted.
9. **(B)** A property of the parts is transferred to the whole. Division goes the other way.
10. **(A)** Comparison, postulation, non-apprehension and inference respectively.
11. **(B)** Paksha is the subject. Fire is sadhya and smoke is hetu.
12. **(B)** Claim, reason, example with rule, application, conclusion.
13. **(C)** Charvakas reject inference because vyapti cannot be fully established. Buddhists accept two pramanas.
14. **(C)** Being produced proves non-eternity, the opposite of the claim. In asiddha the reason would be absent from the subject.
15. **(C)** It moves from effect to cause. Purvavat goes from cause (clouds) to effect (rain).
16. **(A)** A valid argument can have a false premise and false conclusion, precisely because validity concerns form.
17. **(D)** Subcontraries may both be true; they cannot both be false (traditional square). So A is false and R is true.
18. **(B)** E converts simply. "All mammals are non-fish" is equivalent in meaning but is the obverse of the converse, not the converse itself.
19. **(C)** Change the quality and negate the predicate. Exchanging the terms is conversion.
20. **(C)** More required attributes fit fewer objects: "tree" covers more than "tall fruit tree".
21. **(A)** Shading denotes emptiness. An x denotes at least one member.
22. **(D)** Lack of disproof is treated as proof. No expert, sympathy or threat is used.
23. **(D)** III describes the illicit major or minor. I and II are standard rules.
24. **(D)** It aims to cause an action. It reports no fact and does not mainly express feeling.
25. **(A)** Vyapti is universal concomitance. Paramarsha applies it to the present subject.

</details>
