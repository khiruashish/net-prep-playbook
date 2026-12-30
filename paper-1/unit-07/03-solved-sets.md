# Data interpretation: solved sets

[Unit 7: Data Interpretation](../07-data-interpretation.md)

**Syllabus covered:** data interpretation. All data on this page are invented for practice.

## Learn

### Method

**Start here.** Five questions come from one set. The arithmetic is easy; the mistakes come from reading.

```mermaid
flowchart TD
  N0["Read the title and units"] --> N1
  N1["Read the question"] --> N2
  N2["Pick only the needed numbers"] --> N3
  N3["Estimate"] --> N4
  N4["Calculate and choose"]
```

1. Read the **title, units and notes** first. Lakhs or thousands? Per cent of what?
2. Understand *one* row fully.
3. Read the question and mark the numbers that it needs.
4. **Estimate**, then look at the options. Calculate exactly only if two are close.

| Tool | Example |
|---|---|
| Percentage change | (new − **old**)/**old** × 100 |
| Share | part/whole × 100 |
| Ratio | Divide by the common factor |
| CAGR over n years | (last/first)^(1/n) − 1 |
| Compare 17/43 and 21/52 | 17 × 52 = 884, 21 × 43 = 903: the second is larger |

Quick percentages are in [Ratio, percentage and money](../unit-05/02-ratio-percentage-money.md).

### Set 1: table (easy)

Books lent by a library, in hundreds.

| Year | Science | Arts | Law | Total |
|---|---|---|---|---|
| 2021 | 40 | 60 | 20 | 120 |
| 2022 | 50 | 54 | 26 | 130 |
| 2023 | 60 | 63 | 27 | 150 |
| 2024 | 75 | 63 | 42 | 180 |

1. What was the percentage growth of the total from 2021 to 2024?
2. In which year was the share of Science largest?
3. In which year did Law grow by the largest percentage?
4. Find the average number of Arts books lent per year.
5. Find the ratio of Science to Law in 2024.

<details>
<summary>Show answers</summary>

1. 60/120 = **50%**.
2. 33.3%, 38.5%, 40%, 41.7%: **2024**.
3. 2022: 6/20 = 30%. 2023: 1/26 = 3.8%. 2024: 15/27 = **55.6%**. So **2024**.
4. (60 + 54 + 63 + 63)/4 = 60 hundreds = **6,000**. *Do not forget the unit.*
5. 75 : 42 = **25 : 14**.

</details>

### Set 2: pie and table (medium)

A college has 2,400 students. Shares: Arts 35%, Science 25%, Commerce 30%, Law 10%. The share of women: Arts 60%, Science 45%, Commerce 40%, Law 50%.

1. How many women study Arts?
2. What angle does Commerce have in the pie chart?
3. How many more men than women study Commerce?
4. What percentage of all students are women?
5. 120 new students join Science. What is its new share?

<details>
<summary>Show answers</summary>

1. 840 × 0.6 = **504**.
2. 30 × 3.6 = **108°**.
3. 720 × (0.6 − 0.4) = **144**.
4. 0.35 × 60 + 0.25 × 45 + 0.30 × 40 + 0.10 × 50 = 21 + 11.25 + 12 + 5 = **49.25%**. *It is not the simple average of the four percentages (48.75%).*
5. (600 + 120)/(2,400 + 120) = 720/2,520 = **28.6%**. *Both numbers change.*

</details>

### Set 3: two lines (medium)

Income and expenditure of a firm, ₹ lakh.

![Line chart of income and expenditure from 2020 to 2024](../../assets/diagrams/income-expenditure.svg)

| Year | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| Income | 40 | 50 | 60 | 66 | 90 |
| Expenditure | 32 | 45 | 48 | 60 | 72 |

Profit % = (income − expenditure)/**expenditure** × 100.

1. In which years was the profit percentage the same?
2. In which year was the profit percentage the lowest?
3. By what percentage did the income grow from 2023 to 2024?
4. If expenditure in 2025 rises by 25% and the profit is 20%, what is the income?

<details>
<summary>Show answers</summary>

1. 25%, 11.1%, 25%, 10%, 25%: **2020, 2022 and 2024**.
2. **2023**, 10%.
3. 24/66 = **36.4%**.
4. 72 × 1.25 = 90; 90 × 1.2 = **₹108 lakh**.

</details>

### Set 4: is the data enough? (hard)

| State | Population (lakh) | Literate % | Urban % |
|---|---|---|---|
| P | 80 | 75 | 40 |
| Q | 120 | 60 | 25 |
| R | 50 | 90 | 60 |

1. Which state has the most literate people?
2. Find the literacy of the three states together.
3. How many people live in the towns of Q?
4. How many literate people live in the towns of P?

<details>
<summary>Show answers</summary>

1. P 60, Q **72**, R 45. **Q**, though it has the lowest rate.
2. (60 + 72 + 45)/250 = 177/250 = **70.8%**. *Not the average of 75, 60, 90, which is 75.*
3. 120 × 0.25 = **30 lakh**.
4. **It cannot be found.** The table does not say how literacy is divided between town and village. At least 60 + 32 − 80 = 12 lakh and at most 32 lakh.

</details>

### Set 5: growth (hard)

| Year | Production (tonnes) | Growth over the year before |
|---|---|---|
| 2021 | 500 | – |
| 2022 | ? | +20% |
| 2023 | ? | −10% |
| 2024 | ? | +25% |

1. Find the production of 2024.
2. What is the total growth from 2021 to 2024?
3. Growth fell from 20% to −10% in 2023. Did production fall in 2023? And does "growth falls" always mean that production falls?

<details>
<summary>Show answers</summary>

1. 500 × 1.2 = 600; × 0.9 = 540; × 1.25 = **675**.
2. 175/500 = **35%** (20 − 10 + 25 = 35 only by chance here).
3. **Yes**, from 600 to 540. But in general **no**: if growth falls from 20% to 5%, production still rises.

</details>

### The five usual mistakes

| Mistake | Cure |
|---|---|
| Wrong base for a percentage | Ask "per cent of what?" |
| Averaging averages | Go back to totals |
| Forgetting lakh, thousand | Write the unit |
| Percentage and percentage points | 40% to 50% is 10 *points*, or 25% |
| Reading the wrong line of the chart | Put a finger on the legend |

## Practice

### Questions

Original practice questions, not previous-year questions.

**Table: Visitors to three museums**

The table shows the visitors in thousands.

| Year | Art | Science | Rail |
|---|---|---|---|
| 2022 | 40 | 60 | 20 |
| 2023 | 50 | 66 | 24 |
| 2024 | 60 | 54 | 36 |

**Q1.** *Total.* What was the total number of visitors in 2023, in thousands?

- (A) 140
- (B) 136
- (C) 150
- (D) 120

<details><summary>Show answer</summary>

**(A)** 140

50 + 66 + 24 = 140.

</details>

**Q2.** *Growth.* By what percentage did the visitors of the Rail museum grow from 2022 to 2024?

- (A) 180%
- (B) 16%
- (C) 80%
- (D) 44%

<details><summary>Show answer</summary>

**(C)** 80%

(36 − 20)/20 = 0.8.

</details>

**Q3.** *Share.* What was the share of Science in the visitors of 2024?

- (A) 36%
- (B) 33%
- (C) 54%
- (D) 40%

<details><summary>Show answer</summary>

**(A)** 36%

54 of 150 = 0.36.

</details>

**Q4.** *Ratio.* What is the ratio of Art to Science over all three years?

- (A) 10 : 11
- (B) 5 : 6
- (C) 2 : 3
- (D) 6 : 5

<details><summary>Show answer</summary>

**(B)** 5 : 6

150 : 180 = 5 : 6.

</details>

**Q5.** *Largest change.* Which museum had the largest **percentage** rise from 2023 to 2024?

- (A) Art
- (B) Art and Rail were equal
- (C) Science
- (D) Rail

<details><summary>Show answer</summary>

**(D)** Rail

Rail: 12/24 = 50%. Art: 10/50 = 20%. Science fell.

</details>
