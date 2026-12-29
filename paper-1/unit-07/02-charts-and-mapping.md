# Charts and mapping of data

[Unit 7: Data Interpretation](../07-data-interpretation.md)

**Syllabus covered:** graphical representation: bar chart, histogram, pie chart, table chart and line chart; mapping of data.

## Learn

### Which chart?

```mermaid
flowchart TD
  Q{What do you want to show?} -->|Compare groups| B[Bar chart]
  Q -->|Change over time| L[Line chart]
  Q -->|Parts of one whole| P[Pie chart]
  Q -->|How values are spread| H[Histogram]
  Q -->|Relation of two measures| S[Scatter plot]
  Q -->|Exact values| T[Table]
  Q -->|Places| M[Map]
```

![Four chart types with small examples](../../assets/diagrams/chart-types.svg)

### Bar chart and histogram

| | Bar chart | Histogram |
|---|---|---|
| Data | Categories | Continuous classes |
| Gaps | **Yes** | **No** |
| Order of bars | Can be changed | Fixed |
| Frequency is shown by | Height | **Area** |

If classes have *different* widths, the height of a histogram must be the **frequency density** = frequency ÷ width. *Example:* 20 people in 0–10 and 20 in 10–30: heights **2** and **1**.

| Bar chart kind | Use |
|---|---|
| Grouped (multiple) | Compare several things side by side |
| Stacked (component) | Parts and totals |
| Percentage | Only the shares; every bar is equal |

**Frequency polygon:** join the tops at the class marks. **Ogive:** the *cumulative* curve; it gives the **median**. The "less than" and "more than" ogives cross at the median. The **mode** comes from the histogram.

### Pie chart

> Angle = share × 360°. So 1% = **3.6°**.

| Item | Spend | Share | Angle |
|---|---|---|---|
| Food | ₹9,000 | 30% | 108° |
| Rent | ₹12,000 | 40% | 144° |
| Other | ₹9,000 | 30% | 108° |

**From angle to value:** 72° of ₹45,000 = 72/360 × 45,000 = **₹9,000**.

**Trap.** Two pies with different totals cannot be compared by angle. 30% of a large pie may be more than 50% of a small one.

### Line chart

Shows a *trend*. A steeper line means a quicker change. On a **log scale** a straight line means a constant *percentage* growth.

### Table

Parts: number, title, *stub* (row names), *caption* (column names), body, head note, foot note, source.

### Others

| Chart | Shows |
|---|---|
| Scatter | Correlation |
| Box plot | Minimum, Q1, median, Q3, maximum |
| Stem and leaf | Spread, with the values kept |
| Pictogram | Small pictures |
| Radar | One unit on many measures |
| Pareto | Bars from large to small with a cumulative line |

**Outlier rule:** below Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR.

### Mapping of data

| Map | Shows by | Good for |
|---|---|---|
| **Choropleth** | Shades of areas | Rates: literacy by state |
| **Dot** | Dots, each a fixed number | Population |
| **Isopleth** | Lines of equal value | Rain (*isohyet*), temperature (*isotherm*), pressure (*isobar*), height (*contour*) |
| Proportional symbol | Size of a circle | Cities |
| Flow | Thickness of arrows | Trade, migration |
| Cartogram | Areas drawn in proportion to a value | Seats, population |

**Trap.** A choropleth map should show *rates*, not totals. Otherwise large states look important only because they are large.

**GIS** joins maps with tables in layers. *Data mapping* in computing has another meaning: matching the fields of two systems.

### Charts that mislead

| Trick | Effect |
|---|---|
| The axis does not start at 0 | A small difference looks huge |
| 3-D pie | The front piece looks larger |
| Unequal time steps | False trend |
| A picture doubled in height *and* width | Looks 4 times as large |
| Only the good years | Cherry picking |

*Example.* Values 50 and 52 with an axis from 48: the bars look like 2 and 4, twice as high. The real difference is **4%**.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. What percentage is an angle of 54°?
2. Which chart has no gaps between the bars?
3. Which lines join places of equal rainfall?
4. Which curve gives the median?

<details>
<summary>Show answers</summary>

1. **15%**.
2. **Histogram**.
3. **Isohyets**.
4. **Ogive**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Charts.* Match each chart with its best use.

| | List I | | List II |
|---|---|---|---|
| **A** | Pie chart | **I** | Link between two measured things |
| **B** | Line chart | **II** | Shares of a whole |
| **C** | Histogram | **III** | How often values fall into classes |
| **D** | Scatter plot | **IV** | Change over time |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-I, B-IV, C-III, D-II
- (C) A-I, B-IV, C-II, D-III
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(D)** A-II, B-IV, C-III, D-I

A bar chart compares separate things.

</details>

**Q2.** *Pie chart.* Of 720 students, 180 study science. What angle does science get in a pie chart?

- (A) 25°
- (B) 90°
- (C) 45°
- (D) 180°

<details><summary>Show answer</summary>

**(B)** 90°

180/720 = 1/4 of 360°.

</details>

**Q3.** *Ogive.* A curve of cumulative frequencies (ogive) is useful for reading

- (A) the mode only
- (B) the range only
- (C) the correlation
- (D) the median

<details><summary>Show answer</summary>

**(D)** the median

Go to half of the total on the vertical axis and read the value below.

</details>

**Q4.** *Histogram.* Read the assertion and the reason, then choose.

- **Assertion A:** A bar chart has gaps between the bars and a histogram has none.
- **Reason R:** A histogram shows continuous classes that touch each other.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

In a bar chart the things are separate, so the gaps are right.

</details>
