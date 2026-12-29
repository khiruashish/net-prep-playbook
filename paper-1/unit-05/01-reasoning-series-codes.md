# Reasoning, series, codes and relationships

[Unit 5: Mathematical Reasoning and Aptitude](../05-mathematical-reasoning-aptitude.md)

**Syllabus covered:** types of reasoning; number series; letter series; codes; relationships.

## Learn

### Types of reasoning

**Start here.** Reasoning means moving from what you know to something new. The types differ in the direction you move and in how sure the result is.

```mermaid
flowchart LR
  G[General rule] -->|Deductive: certain| C[Particular case]
  C -->|Inductive: probable| G
  O[Surprising observation] -->|Abductive: best guess| H[Likely cause]
  X[Known case] -->|Analogical: similar| Y[New case]
```

| Type | Example | If the premises are true, the conclusion is |
|---|---|---|
| Deductive | All mammals breathe air. A whale is a mammal. So a whale breathes air. | Certain, if the form is valid |
| Inductive | Every swan I saw was white. So all swans are white. | Probable; one black swan breaks it |
| Abductive | The grass is wet. Rain would explain it. So it probably rained. | The best explanation so far |
| Analogical | A heart is like a pump, so it may fail when a valve leaks. | As strong as the similarity |

**Exam level.** Look at the *claim*, not the topic. "Probably", "most" and "in all cases seen" signal induction. "Must" and "therefore, necessarily" signal deduction.

**Expert note.** Mathematical induction is **deductive**, despite its name. It proves a result for every natural number with certainty.

### Number series

**Start here.** A series follows a hidden rule. Your job is to find it with a fixed order of checks, not by staring.

```mermaid
flowchart TD
  S[Write the differences] --> A{Constant or a clear pattern?}
  A -->|Yes| D[Extend the differences]
  A -->|No| B{Do terms grow very fast?}
  B -->|Yes| R[Try ratios, then ×k + c]
  B -->|No| Q{Near squares, cubes or primes?}
  Q -->|Yes| N[Write each term as n² ± c or n³ ± c]
  Q -->|No| M[Split into two alternate series]
```

| Pattern | Series | Next | Rule |
|---|---|---|---|
| Constant difference | 7, 12, 17, 22 | 27 | +5 |
| Growing difference | 2, 5, 10, 17 | 26 | +3, +5, +7, +9, or n² + 1 |
| Second difference | 1, 4, 10, 20 | 35 | differences 3, 6, 10, 15 |
| Ratio | 3, 6, 12, 24 | 48 | ×2 |
| Ratio and constant | 4, 9, 19, 39 | 79 | ×2 + 1 |
| Rising multiplier | 2, 4, 12, 48 | 240 | ×2, ×3, ×4, ×5 |
| n³ − n | 0, 6, 24, 60 | 120 | 5³ − 5 |
| Alternate series | 3, 20, 6, 17, 9 | 14 | 3, 6, 9 and 20, 17, 14 |
| Sum of the last two | 2, 3, 5, 8, 13 | 21 | 8 + 13 |

**Worked example.** 6, 13, 28, 59, ? Differences are 7, 15, 31, which are 2³ − 1, 2⁴ − 1, 2⁵ − 1. The next is 63, so the answer is **122**. The rule ×2 + 1, ×2 + 2, ×2 + 3 gives 59 × 2 + 4 = 122 too.

**Wrong-term questions.** Find the rule from most terms, then see which one breaks it. In 2, 6, 12, 20, 32, 42 the differences are 4, 6, 8, 12, 10. With n(n + 1) the fifth term must be 30, so **32** is wrong.

**Trap.** Three terms fit many rules. Always test your rule on *every* given term.

### Letter series

**Start here.** Change letters to numbers (A = 1 to Z = 26) and solve a number series.

- Anchor letters: **E 5, J 10, O 15, T 20, Y 25**.
- Opposite letter: 27 − position. D (4) becomes W (23).
- After Z, start again at A: subtract 26.

**Worked example.** C, F, K, R, ? Positions are 3, 6, 11, 18. The differences 3, 5, 7 lead to 9, so 27. Now 27 − 26 = 1, which is **A**.

**Groups of letters.** Solve each place separately. In AZ, CX, EV the first letters go +2 and the second go −2. The next group is **GT**.

### Codes

| Type | How it works | Example |
|---|---|---|
| Fixed shift | Each letter moves by k | CODE with +2 is EQFG |
| Growing shift | +1, +2, +3 … | BAD is CCG |
| Opposite letters | Position becomes 27 − position | GO is TL |
| Reversed word | Written backwards, then perhaps shifted | NET is TEN |
| Number code | Sum or list of positions | CAB is 3 + 1 + 2 = 6 |
| Substitution | Words are swapped | "Sky is called sea": where do birds fly? **Sea** |

**Method.** Write the word above its code, write the position of each letter, and find the shift for each place.

**Worked example.** If TEACH is coded UGDGM, the shifts are +1, +2, +3, +4, +5. So LEARN becomes M, G, D, V, S = **MGDVS**.

### Relationships

#### Blood relations

**Start here.** Draw a tree. Put each generation on its own row and mark gender only when it is given.

```mermaid
flowchart TD
  GF[Grandfather and grandmother] --> F[Father]
  GF --> U[Uncle or aunt]
  F --> M[Me]
  F --> S[Brother or sister]
  U --> K[Cousin]
  S --> N[Nephew or niece]
```

| Phrase | Relation |
|---|---|
| Father's or mother's brother | Uncle |
| Brother's or sister's son | Nephew |
| Only daughter of my mother (a woman speaking) | Myself |
| Only son of my father (a man speaking) | Myself |
| Spouse's mother | Mother-in-law |

**Worked example.** Pointing to a man, a woman says, "His mother is the only daughter of my mother." The only daughter of her mother is the woman herself. So she is the man's **mother**.

**Coded relations.** If P + Q means "P is the father of Q" and P × Q means "P is the sister of Q", then A × B + C means A is the sister of B, and B is the father of C. A is the **aunt** of C.

#### Directions

Draw every move. Right turns go north, east, south, west. Left turns go the other way. Use Pythagoras for the straight distance.

**Worked example.** Walk 5 km south, turn left and walk 12 km. A left turn from south is east. The distance is √(25 + 144) = **13 km**, to the south-east.

#### Order and ranking

Total = rank from the left + rank from the right − 1. If Ravi is 9th from the left and 14th from the right, there are 9 + 14 − 1 = **22** people.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. 5, 11, 24, 51, ?
2. D, H, L, P, ?
3. If RIVER is coded SJWFS, what is the code for BOOK?
4. Asha is 7th from the top and 28th from the bottom. How many students are there?
5. "All past monsoons reached here by June 10, so this one will too." Which type of reasoning is this?

<details>
<summary>Show answers</summary>

1. **106**. The rule is ×2 + 1, ×2 + 2, ×2 + 3, so 51 × 2 + 4.
2. **T**. The positions go up by 4: 4, 8, 12, 16, 20.
3. **CPPL**. Each letter moves by +1.
4. **34**. 7 + 28 − 1.
5. **Inductive**. It moves from past cases to a probable claim.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Number series.* Find the next number: 2, 3, 5, 9, 17, ?

- (A) 27
- (B) 33
- (C) 34
- (D) 31

<details><summary>Show answer</summary>

**(B)** 33

Each step is × 2 − 1: 17 × 2 − 1 = 33.

</details>

**Q2.** *Letter series.* Find the next term: B, D, G, K, ?

- (A) P
- (B) Q
- (C) N
- (D) O

<details><summary>Show answer</summary>

**(A)** P

The jumps are 2, 3, 4 and 5: K (11) + 5 = 16 = P.

</details>

**Q3.** *Coding.* If ROAD is written as URDG, how is LAMP written?

- (A) OCPS
- (B) ODPS
- (C) PDPS
- (D) NCOR

<details><summary>Show answer</summary>

**(B)** ODPS

Each letter moves 3 places: L → O, A → D, M → P, P → S.

</details>

**Q4.** *Blood relation.* A is the brother of B. B is the daughter of C. D is the father of C. What is D to A?

- (A) Grandfather
- (B) Brother
- (C) Uncle
- (D) Father

<details><summary>Show answer</summary>

**(A)** Grandfather

A and B are children of C, and D is C's father.

</details>

**Q5.** *Directions.* Meera walks 9 m east, then 12 m north. How far is she from the start?

- (A) 21 m
- (B) 13 m
- (C) 15 m
- (D) 3 m

<details><summary>Show answer</summary>

**(C)** 15 m

√(81 + 144) = √225 = 15.

</details>
