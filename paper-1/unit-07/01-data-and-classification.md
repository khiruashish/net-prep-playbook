# Data: sources, acquisition and classification

[Unit 7: Data Interpretation](../07-data-interpretation.md)

**Syllabus covered:** sources, acquisition and classification of data; quantitative and qualitative data; data and governance.

## Learn

### What is data?

**Start here.** 38, 41, 39, 45 are only numbers: *data*. "Maximum temperature in four days" makes them *information*. "It is getting hotter, so start watering earlier" is *knowledge*.

```mermaid
flowchart LR
  D[Data] --> I[Information] --> K[Knowledge] --> W[Wisdom]
```

### Sources

```mermaid
flowchart LR
  R["Sources of data"] --> N0["Primary: collected by you"]
  R --> N1["Secondary: collected by others earlier"]
```

| | Primary | Secondary |
|---|---|---|
| Collected | By you, for this purpose | By others, for another purpose |
| Cost and time | High | Low |
| Fits your question | Yes | Perhaps not |
| Examples | Survey, experiment, observation | Census tables, reports, journals |

**Trap.** The same data can be both. Census figures are *primary* for the Census office and *secondary* for you.

**Check secondary data for:** reliability (who collected it?), suitability (same definitions?), adequacy (same area and time?).

**Acquisition:** observation, interview, questionnaire, schedule, experiment, sensors, records, web. More in [Research methods](../unit-02/02-research-methods.md).

| Mistake in questions | Example |
|---|---|
| Leading | "Don't you agree that …?" |
| Double | "Is the food cheap and good?" |
| Vague | "Do you often read?" |

### Kinds of data

```mermaid
flowchart TD
  D[Data] --> Q[Qualitative]
  D --> N[Quantitative]
  Q --> Q1["Nominal: blood group"]
  Q --> Q2["Ordinal: small, medium, large"]
  N --> N1["Discrete: number of children"]
  N --> N2["Continuous: height"]
```

| Qualitative | Quantitative |
|---|---|
| Kind, quality | Amount |
| Mode; themes | Mean, spread |
| Bar chart, pie chart | Histogram, line chart |

A phone number is made of digits but is **qualitative**: adding two of them has no sense.

| Also | Means |
|---|---|
| Cross-sectional | Many units at one time |
| Time series | One unit at many times |
| Panel | Many units at many times |

### Classification

```mermaid
flowchart TD
  N0["Raw data"] --> N1
  N1["Group by time, place, quality or size"] --> N2
  N2["Table"] --> N3
  N3["Chart"] --> N4
  N4["Meaning"]
```

Putting data in groups that are alike. Bases:

| Basis | Example |
|---|---|
| Geographical | By state |
| Chronological | By year |
| Qualitative | By sex, by language |
| Quantitative | By income group |

**Good classes** cover all cases, do not overlap, suit the purpose and stay the same.

#### Frequency table

| Marks | Students | Cumulative |
|---|---|---|
| 0–10 | 4 | 4 |
| 10–20 | 6 | 10 |
| 20–30 | 10 | 20 |
| 30–40 | 5 | 25 |

- **Exclusive** classes (10–20, 20–30): 20 goes to the **next** class. **Inclusive** (10–19, 20–29): both ends belong. To change to exclusive, use 9.5–19.5.
- **Class mark** = middle: 25 for 20–30.
- **Number of classes** (Sturges): 1 + 3.322 log₁₀ n. For 100 values about 8.

**Mean** = (5 × 4 + 15 × 6 + 25 × 10 + 35 × 5)/25 = 535/25 = **21.4**.

**Median** class holds the 12.5th value: 20–30. Median = 20 + (12.5 − 10)/10 × 10 = **22.5**.

**Mode** = 20 + (10 − 6)/(2 × 10 − 6 − 5) × 10 = 20 + 40/9 = **24.4**.

*Empirical rule* for a slightly skewed curve: mode ≈ 3 median − 2 mean = 67.5 − 42.8 = 24.7: close.

### Data and governance

**Start here.** A district officer has money for ten health centres. Without data she must guess. With a map of disease, distance and population, she can put them where they save most lives.

| Use | Example |
|---|---|
| Planning | Census, for schools and seats |
| Targeting | Direct benefit transfer to the right person |
| Watching | Dashboards of schemes |
| Openness | data.gov.in; Right to Information Act, 2005 |
| Taking part | Citizens' ideas on MyGov |

| Indian source | Gives |
|---|---|
| Census | Population, every ten years; the last completed one was in 2011; **Census 2027** is going on † |
| **NSO** (Ministry of Statistics) | Sample surveys, national accounts, prices |
| NFHS | Health and family |
| AISHE | Higher education |
| UDISE+ | Schools |
| NCRB | Crime |
| Open Government Data platform | data.gov.in |

† Checked on 29 December 2026. Census 2027 is the first **digital** census, with a mobile app and self-enumeration. Houselisting took place from April to September 2026. The count of people began on 1 December 2026 in Goa, Punjab, Uttar Pradesh and most of Uttarakhand; most other places follow in January and February 2027. Sources: [PIB, April 2026](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/apr/doc2026425856601.pdf), [Siasat, December 2026](https://www.siasat.com/census-2027-door-to-door-count-begins-in-four-states-3591456/).

**Risks:** loss of privacy, old or wrong data, *exclusion* (a person without the right record gets nothing), bias in automatic decisions, digital divide. The **Digital Personal Data Protection Act, 2023** deals with personal data: consent, stated purpose, duties of the holder. Its Rules were notified in November 2025 and come into force in steps up to May 2027 † ([PIB](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf)).

**Good governance (UN):** participation, rule of law, transparency, responsiveness, consensus, equity and inclusion, effectiveness and efficiency, accountability.

**Expert note.** *Goodhart's law:* when a measure becomes a target, it stops being a good measure. If schools are judged only by pass rates, weak pupils may be pushed out.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. Is a car's number plate qualitative or quantitative?
2. In exclusive classes 10–20 and 20–30, where does 20 belong?
3. You use rainfall tables of the weather department. Which kind of source is it for you?
4. Which chart suits a frequency table of heights?

<details>
<summary>Show answers</summary>

1. **Qualitative** (nominal).
2. In **20–30**.
3. **Secondary**.
4. **Histogram**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Data.* Match each kind of data with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | Primary | **I** | Answers from your own survey |
| **B** | Secondary | **II** | Colours of cars |
| **C** | Qualitative | **III** | Height of students |
| **D** | Continuous | **IV** | Numbers from a Census report |

Options:

- (A) A-I, B-IV, C-II, D-III
- (B) A-I, B-IV, C-III, D-II
- (C) A-II, B-IV, C-I, D-III
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(A)** A-I, B-IV, C-II, D-III

Discrete data can only be counted, such as the number of books.

</details>

**Q2.** *Collecting data.* Which are true?

- **A.** A pilot study tests the questions on a few people
- **B.** An interview can explain an unclear question
- **C.** Secondary data are always cheaper **and** always more exact
- **D.** Leading questions make the answers unreliable

Options:

- (A) A, C and D only
- (B) A and B only
- (C) A, B and D only
- (D) A only

<details><summary>Show answer</summary>

**(C)** A, B and D only

Secondary data are cheap, but they were collected for another purpose.

</details>

**Q3.** *Class interval.* In the exclusive classes 10–20, 20–30, 30–40, where does the value 20 belong?

- (A) Both
- (B) 20–30
- (C) 10–20
- (D) Neither

<details><summary>Show answer</summary>

**(B)** 20–30

In the exclusive method the upper limit does not belong to the class.

</details>

**Q4.** *Census.* The Census of India is normally taken every

- (A) 4 years
- (B) 5 years
- (C) 10 years
- (D) 20 years

<details><summary>Show answer</summary>

**(C)** 10 years

The first complete one was in 1881. The round planned for 2021 was postponed.

</details>

**Q5.** *Purpose.* Which use of data is **governance** in the best sense?

- (A) Collecting data without any purpose
- (B) Hiding numbers that look bad
- (C) Selling private addresses
- (D) Finding villages without a school and planning new ones

<details><summary>Show answer</summary>

**(D)** Finding villages without a school and planning new ones

Data should guide decisions and make them open to checking.

</details>

**Q6.** *Good use.* Which support open and fair use of public data?

- **A.** Publishing in a machine-readable form
- **B.** Removing names of private persons
- **C.** Changing old figures without a note
- **D.** Stating how the data were collected

Options:

- (A) A, B and D only
- (B) B only
- (C) All of them
- (D) B, C and D only

<details><summary>Show answer</summary>

**(A)** A, B and D only

Users must be able to trust the figures and to see their limits.

</details>
