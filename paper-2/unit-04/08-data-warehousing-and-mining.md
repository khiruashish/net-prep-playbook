# Data warehousing and mining

[Unit 4: Database Management Systems](../04-database-management-systems.md)

*A big store for analysis, and finding patterns: OLAP, association rules, classification, clustering*

**Exam weight:** 17 questions in 13 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

Daily systems (**OLTP**) handle many small updates, such as ticket booking. A **data warehouse** is a separate, large store of history used for analysis (**OLAP**).

A warehouse is **subject-oriented** (about sales or customers), **integrated** (one format), **time-variant** (keeps history) and **non-volatile** (loaded, rarely changed). **ETL** means extract, transform, load. A **data mart** is a small warehouse for one department.

**Star schema:** a central **fact table** (sales amounts) with **dimension tables** around it (time, place, product). **Snowflake schema:** the dimensions are normalised further.

**OLAP actions:** **roll-up** (day to month), **drill-down** (month to day), **slice** (fix one dimension), **dice** (choose ranges on several), **pivot** (turn the table).

**Data mining** finds hidden patterns:

- **Association rules:** "who buys bread also buys butter".
- **Classification:** put items into known groups (spam or not). Learns from labelled examples.
- **Clustering:** find groups with no labels. **k-means** is common.
- **Regression:** predict a number.

**Worked example.** 100 bills: 40 have bread, 30 have bread and butter. For bread → butter: **support** = 30/100 = 30%, **confidence** = 30/40 = 75%.

**Apriori rule:** if an item set is not frequent, no larger set containing it can be frequent.

**Exam tip.** Classification is supervised. Clustering is unsupervised.

**Quick check.** Moving from yearly to monthly sales is which OLAP action?

<details>
<summary>Show the answer</summary>

Drill-down.

</details>

**Asked in:** [December 2024](../../previous-papers/2024.md?id=december-2024) Q54; [June 2025](../../previous-papers/2025.md?id=june-2025) Q42.

### OLTP and OLAP compared

| | OLTP | OLAP |
|---|---|---|
| Used for | Daily work | Analysis |
| Example | Book a ticket | Which month sells most? |
| Data | Present | History |
| Work | Many small writes | Few large reads |
| Design | Normalised | Star schema |

**ROLAP** keeps data in tables, **MOLAP** in multi-dimensional arrays, and **HOLAP** mixes them.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q73.

### Data cube and concept hierarchy

A **cube** has dimensions such as product, city and time. A **concept hierarchy** orders the levels: day → month → quarter → year, or shop → city → state → country. Roll-up climbs it and drill-down goes down.

```mermaid
flowchart LR
  R["Moves in a data cube"] --> N0["Roll-up: day to month"]
  R --> N1["Drill-down: month to day"]
  R --> N2["Slice: fix one side"]
  R --> N3["Dice: pick a small cube"]
  R --> N4["Pivot: turn it"]
```

**Worked example.** With n dimensions there are 2ⁿ possible group-bys (**cuboids**). With 3 dimensions: 8, from "all together" to "each product, city and day".

**Measures:** **distributive** (sum, count: totals can be added), **algebraic** (average: from sum and count), **holistic** (median: needs all the data).

### Steps of data mining (KDD)

```mermaid
flowchart TD
  N0["Select data"] --> N1
  N1["Clean it"] --> N2
  N2["Transform it"] --> N3
  N3["Mine: find patterns"] --> N4
  N4["Judge and show the knowledge"]
```

Clean → integrate → select → transform → **mine** → evaluate → present. Cleaning takes the most time: missing values, typing mistakes and duplicates.

### Choosing the right mining task

| Question | Task |
|---|---|
| Is this mail spam? | Classification |
| Which customers are alike? (no labels) | Clustering |
| What will the price be? | Regression |
| What sells together? | Association |
| Which payment looks strange? | Outlier (anomaly) detection |

**Clustering families:** partitioning (k-means, k-medoids), hierarchical (AGNES joins, DIANA splits), density (DBSCAN), grid (STING), model (EM). Decision trees and k-NN are **not** clustering.

**Ensembles:** **bagging** trains on random samples and votes (random forest). **Boosting** gives more weight to earlier mistakes.

**Data mining** finds useful patterns in large data; it is one step of **KDD**.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q47; [November 2017](../../previous-papers/november-2017-paper-2.md) Q48.

### Association rules with Apriori, worked

Bills: {milk, bread}, {milk, butter}, {bread, butter}, {milk, bread, butter}. Minimum support 2.

1. Singles: milk 3, bread 3, butter 3. All pass.
2. Pairs: milk-bread 2, milk-butter 2, bread-butter 2. All pass.
3. Triple: 1. It fails.

Rule milk → bread: support 2/4 = 50%, confidence 2/3 = 67%. **Lift** = confidence ÷ support(bread) = 0.67/0.75 = 0.89. Below 1 means they appear together less than chance would suggest.

**FP-growth** does the same with a tree and no candidate lists.

### Classification methods

- **Decision tree:** questions like a quiz. Choose the question that reduces mixing most (**information gain**, Gini).

**Worked example.** A box has 4 yes and 4 no: entropy = 1 (fully mixed). A box with only yes: entropy = 0.

- **Naive Bayes:** uses Bayes' theorem and treats features as independent.
- **k-nearest neighbour (k-NN):** ask the k closest examples and take the majority. No training, but slow when answering. Use an odd k for two classes.
- **Support vector machine (SVM):** draws the line with the widest gap (**margin**) between two groups. The closest points are the **support vectors**. A **kernel** handles groups that a straight line cannot separate.

| | Said yes | Said no |
|---|---|---|
| **Really yes** | 40 (TP) | 10 (FN) |
| **Really no** | 20 (FP) | 30 (TN) |

Accuracy = 70/100. **Precision** = 40/60 = 67%. **Recall** = 40/50 = 80%.

### Clustering, worked with k-means

Points 1, 2, 9, 10, with k = 2 and starting centres 1 and 2.

```mermaid
flowchart TD
  N0["Choose k centres"] --> N1
  N1["Put each point with the nearest centre"] --> N2
  N2["Move each centre to the mean"] --> N0
```

1. Nearest: {1} and {2, 9, 10}. New centres 1 and 7.
2. Nearest: {1, 2} and {9, 10}. New centres 1.5 and 9.5.
3. Nothing changes. Stop.

**Hierarchical** clustering joins the nearest groups step by step into a tree (**dendrogram**). **DBSCAN** finds crowded areas and marks lonely points as noise.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q40; [November 2020](../../previous-papers/2020.md?id=november-2020) Q83; [December 2023](../../previous-papers/2023.md?id=december-2023) Q85.

### Fuzzy c-means, PCA and overfitting

**k-means** puts a point in one group. **Fuzzy c-means** gives it a share in every group, such as 0.8 and 0.2; the shares add up to 1.

**Manhattan distance:** ∣x₁ − x₂∣ + ∣y₁ − y₂∣. Example: (1, 2) to (4, 6): 3 + 4 = 7. Euclidean: 5. With Manhattan distance the best centre is the **median**.

**PCA (principal component analysis)** replaces many related columns by a few new ones that keep most of the variation. It is unsupervised.

**Overfitting:** good on old data, bad on new. **Apriori** uses: every subset of a frequent set is frequent.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q64; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q73.

### Regression, hidden Markov models and sequences

**Linear regression** fits y = a + bx, the line with the least squared error. For points (1, 2), (2, 4), (3, 6) it is y = 2x. **Logistic regression** gives a probability for yes or no.

A **hidden Markov model (HMM)** has states you cannot see and signs you can. You see a friend carry an umbrella and guess the weather. **Forward algorithm:** how likely are these signs? **Viterbi:** what is the most likely hidden path? **Baum-Welch:** learn the numbers. Used in speech recognition.

**Sequence mining** finds order: "phone, then case, then earphones".

**Asked in:** [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q64.

### Summarisation, dependency, link and social network analysis

**Summarisation** gives short descriptions, such as averages for each group. **Dependency modelling** finds which facts depend on others. **Link analysis** studies connections: **PageRank** says that a page is important if important pages link to it. **Social network analysis** looks at people as dots: who has the most links (**degree centrality**), who lies on many paths (**betweenness**), and which groups are close (**communities**).

### Data scrubbing, and rules from a decision tree

**Data scrubbing (cleaning)** improves the quality of data **before** it goes into the warehouse: spelling, duplicates, missing values. Then an **upgrade** or load follows. A warehouse also keeps **summary** data that daily systems do not have.

**Tree to rules:** follow a branch and join its tests with **AND**; join different branches with **OR**.

**Worked example.** "Rain = no AND holiday = yes → go out" OR "Rain = yes AND car = yes → go out".

**C4.5** builds decision trees. **Linear regression** gives a number; **logistic regression** gives a class.

**DBSCAN, in order:** find neighbours and mark core points → start a cluster at a core point → add everything reachable → leave the rest as noise.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q78, Q81; [December 2019](../../previous-papers/2019.md?id=december-2019) Q81; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q16; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q64, Q75, Q79; [December 2024](../../previous-papers/2024.md?id=december-2024) Q15.

### Underfitting and overfitting

| | Training data | New data | Cause |
|---|---|---|---|
| **Underfitting** | Bad | Bad | The model is too simple |
| Good fit | Good | Good | |
| **Overfitting** | Very good | Bad | The model has learned the noise |

**Worked example.** A straight line through points that lie on a curve underfits. A wild curve through every single point overfits.

**Against underfitting:** a richer model, better columns, longer training. **Against overfitting:** more data, a simpler model, pruning a tree, stopping early.

**Is a rule interesting?** Support (how often), confidence (how sure) and lift (better than chance) measure this.

**Asked in:** [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q13.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Data warehouse

**Start here.** The billing counter needs *today's bill now*. The manager needs *sales of five years by region*. One database cannot serve both well. The warehouse is built for the manager.

Inmon's four words: **subject-oriented, integrated, time-variant, non-volatile**.

| | OLTP | OLAP |
|---|---|---|
| User | Clerk | Analyst |
| Work | Many short updates | Few large reads |
| Data | Current, detailed | Historical, summarised |
| Design | Normalised | Star or snowflake |

```mermaid
flowchart LR
  S1[(Sales)] --> E[Extract, transform, load]
  S2[(Stock)] --> E
  E --> W[(Warehouse)]
  W --> M1[(Data mart)]
  W --> O[OLAP and reports]
  M1 --> O
```

#### Star schema

```mermaid
erDiagram
  TIME ||--o{ SALES : when
  PRODUCT ||--o{ SALES : what
  STORE ||--o{ SALES : where
  SALES {
    int time_id FK
    int product_id FK
    int store_id FK
    decimal amount
  }
```

The **fact table** has numbers and foreign keys. The **dimensions** describe them. *Snowflake:* dimensions are normalised into more tables. *Fact constellation:* several fact tables share dimensions.

**Concept hierarchy:** day < month < quarter < year.

| OLAP step | Meaning |
|---|---|
| Roll-up | Climb: month to quarter |
| Drill-down | Go down: year to month |
| Slice | Fix **one** dimension: year = 2025 |
| Dice | Choose ranges on **several** |
| Pivot | Turn rows into columns |

n dimensions give **2ⁿ** cuboids. With hierarchies of Lᵢ levels: Π(Lᵢ + 1).

### Data mining

**KDD steps:** clean → integrate → select → transform → **mine** → evaluate → present.

```mermaid
flowchart TD
  Q{Are there labelled examples?} -->|Yes| A{What is predicted?}
  Q -->|No| B[Clustering, association, summarisation]
  A -->|A class| C[Classification]
  A -->|A number| D[Regression]
```

#### Association rules

**Start here.** "People who buy bread also buy butter."

| Bill | Items |
|---|---|
| 1 | bread, butter, milk |
| 2 | bread, butter |
| 3 | bread, jam |
| 4 | milk, jam |

For bread → butter:

- **Support** = bills with both ÷ all = 2/4 = **50%**.
- **Confidence** = bills with both ÷ bills with bread = 2/3 = **67%**.
- **Lift** = confidence ÷ support of butter = 0.667/0.5 = **1.33**. Above 1 means that they go together.

**Apriori:** if {bread, jam} is rare, every larger set with it is rare too, so skip those. **FP-growth** avoids making candidates by using a tree.

d items give 3ᵈ − 2ᵈ⁺¹ + 1 possible rules: for d = 3, **12**.

#### Classification

| Method | Idea |
|---|---|
| Decision tree | Ask the question that best separates the classes |
| Naive Bayes | Bayes' theorem; assumes independent features |
| k-NN | Vote of the k nearest examples; no training ("lazy") |
| SVM | The widest street between two classes |

**Decision tree measure.** Entropy = −Σ p log₂ p. For 9 yes and 5 no it is 0.940; for an even split 1; for a pure group 0. ID3 takes the largest *information gain*, C4.5 the *gain ratio*, CART the *Gini index* 1 − Σp².

**SVM.** The nearest points, the *support vectors*, alone fix the boundary. A **kernel** lifts the data to a higher dimension, where a straight cut works.

**Testing.** From true and false positives and negatives:

| | Predicted yes | Predicted no |
|---|---|---|
| Actual yes | TP 40 | FN 10 |
| Actual no | FP 20 | TN 30 |

Accuracy 70/100 = **70%**. Precision 40/60 = **67%**. Recall 40/50 = **80%**. F1 = 2PR/(P + R) = **73%**.

**Overfitting:** good on training data, poor on new data. Use cross-validation, pruning or more data.

#### Clustering

**k-means:** choose k centres; give each point to the nearest centre; move each centre to the average; repeat.

*Example.* 2, 4, 10, 12 with centres 2 and 4. Groups {2}, {4, 10, 12}, new centres 2 and 8.67. Next {2, 4}, {10, 12}, centres **3 and 11**. Stable.

| Method | Point |
|---|---|
| k-means | Fast; needs k; round clusters; sensitive to outliers |
| k-medoids | Uses real points; handles outliers better |
| Hierarchical | Draws a tree (dendrogram); no k needed |
| DBSCAN | Finds any shape and marks noise |

#### Regression

Fit y = a + bx with the least squared error. b = Σ(x − x̄)(y − ȳ)/Σ(x − x̄)². For (1, 2), (2, 4), (3, 5): b = 3/2 = **1.5**, a = 3.67 − 3 = **0.67**. *Logistic* regression predicts a class, in spite of its name.

#### Hidden Markov model

**Start here.** You cannot see the weather (hidden), but you see whether a friend carries an umbrella (visible). Guess the weather day by day.

It has transition, emission and starting probabilities.

| Question | Algorithm |
|---|---|
| How likely is this sequence? | Forward |
| Which hidden path is most likely? | **Viterbi** |
| How do I learn the probabilities? | Baum-Welch |

#### Others

| Task | Example |
|---|---|
| Summarisation | Average sale per region |
| Dependency modelling | Bayesian network |
| Link analysis | PageRank: a page is important if important pages link to it |
| Sequence analysis | Phone, then cover, then charger |
| Social network analysis | *Degree* (many friends), *closeness* (near to all), *betweenness* (a bridge) |

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. How many cuboids does a cube with 5 dimensions and no hierarchies have?
2. 200 bills: 80 with tea, 50 with sugar, 40 with both. Find the confidence and lift of tea → sugar.

<details>
<summary>Show answers</summary>

1. **32**.
2. **50% and 2**. 40/80, and 0.5/0.25.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Warehouse words.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Fact table | **I** | Describes who, what, when and where |
| **B** | Dimension table | **II** | Holds the measured numbers |
| **C** | Star schema | **III** | Dimensions are split into further tables |
| **D** | Snowflake schema | **IV** | One fact table with simple dimensions around it |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-II, B-IV, C-I, D-III
- (C) A-II, B-I, C-IV, D-III
- (D) A-III, B-I, C-IV, D-II

<details><summary>Show answer</summary>

**(C)** A-II, B-I, C-IV, D-III

A galaxy (fact constellation) has several fact tables.

</details>

**Q2.** *Support.* Of 500 baskets, 60 hold bread and jam. What is the support of {bread, jam}?

- (A) 8.3%
- (B) 12%
- (C) 60%
- (D) 30%

<details><summary>Show answer</summary>

**(B)** 12%

60/500 = 0.12.

</details>

**Q3.** *Tasks of mining.* Match each task with a question.

| | List I | | List II |
|---|---|---|---|
| **A** | Classification | **I** | Which customers are alike? |
| **B** | Regression | **II** | What is bought together? |
| **C** | Clustering | **III** | What will the house cost? |
| **D** | Association | **IV** | Is this mail spam or not? |

Options:

- (A) A-IV, B-III, C-I, D-II
- (B) A-IV, B-I, C-II, D-III
- (C) A-III, B-II, C-I, D-IV
- (D) A-I, B-III, C-II, D-IV

<details><summary>Show answer</summary>

**(A)** A-IV, B-III, C-I, D-II

The first two learn from examples with answers.

</details>

**Q4.** *k-means.* The points 2, 4, 10, 12 are grouped with the centres 3 and 6. What are the centres after one round?

- (A) 3 and 11
- (B) 5.3 and 12
- (C) 3 and 6
- (D) 2 and 12

<details><summary>Show answer</summary>

**(A)** 3 and 11

2 and 4 are nearer to 3, and 10 and 12 nearer to 6. The new means are 3 and 11.

</details>

**Q5.** *Support vector machine.* A support vector machine chooses the separating hyperplane that

- (A) Passes through the support vectors
- (B) Has the largest margin to the nearest points of the classes
- (C) Passes through the mean of all points
- (D) Has the smallest distance to all points

<details><summary>Show answer</summary>

**(B)** The nearest points are the support vectors. They lie on the edges of the margin, not on the hyperplane.

</details>

**Q6.** *k-nearest neighbour.* The neighbours of a new point, from nearest to farthest, have classes A, B, B, A, A. The classes given by k = 3 and k = 5 are

- (A) A and B
- (B) B and A
- (C) A and A
- (D) B and B

<details><summary>Show answer</summary>

**(B)** For k = 3 the votes are A, B, B. For k = 5 there are three A and two B.

</details>

**Q7.** *Hidden Markov model.* Which algorithm finds the most likely sequence of hidden states for a given series of observations?

- (A) Viterbi
- (B) Apriori
- (C) Forward
- (D) Baum-Welch

<details><summary>Show answer</summary>

**(A)** The forward algorithm gives the probability of the observations and Baum-Welch learns the parameters. Apriori finds frequent item sets.

</details>

**Q8.** *Link analysis.* In PageRank, a link from page P gives page Q more rank when P

- (A) Has a low rank and few outgoing links
- (B) Has a high rank and many outgoing links
- (C) Is longer than Q
- (D) Has a high rank and few outgoing links

<details><summary>Show answer</summary>

**(D)** A page divides its rank among its outgoing links, so each link from an important page with few links is worth more.

</details>

## Past papers

15 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 73 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 42 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 54 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 85 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 64 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 13, 64, 75, 79 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 16 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 83 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 81 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 40 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 78, 81 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q47: Finding useful patterns in large databases.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q48: Which is not clustering?
