# Data warehousing and mining

[Back to Unit 4 lessons](../unit-04.md) · [Detailed notes for this unit](../../paper-2/04-database-management-systems.md)

*A big store for analysis, and finding patterns: OLAP, association rules, classification, clustering*

**In this lesson:** the basics; OLTP and OLAP compared; Data cube and concept hierarchy; Steps of data mining (KDD); Association rules with Apriori, worked; Classification methods; Clustering, worked with k-means; Regression, hidden Markov models and sequences; Summarisation, dependency, link and social network analysis; Choosing the right mining task; Fuzzy c-means, PCA and overfitting; Data scrubbing, and rules from a decision tree; Underfitting and overfitting.

**Exam weight:** 17 questions in 13 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q54; [June 2025](../../previous-papers/sessions/june-2025.md) Q42.

## OLTP and OLAP compared

| | OLTP | OLAP |
|---|---|---|
| Used for | Daily work | Analysis |
| Example | Book a ticket | Which month sells most? |
| Data | Present | History |
| Work | Many small writes | Few large reads |
| Design | Normalised | Star schema |

**ROLAP** keeps data in tables, **MOLAP** in multi-dimensional arrays, and **HOLAP** mixes them.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q73.

## Data cube and concept hierarchy

A **cube** has dimensions such as product, city and time. A **concept hierarchy** orders the levels: day → month → quarter → year, or shop → city → state → country. Roll-up climbs it and drill-down goes down.

**Worked example.** With n dimensions there are 2ⁿ possible group-bys (**cuboids**). With 3 dimensions: 8, from "all together" to "each product, city and day".

**Measures:** **distributive** (sum, count: totals can be added), **algebraic** (average: from sum and count), **holistic** (median: needs all the data).

## Steps of data mining (KDD)

Clean → integrate → select → transform → **mine** → evaluate → present. Cleaning takes the most time: missing values, typing mistakes and duplicates.

## Association rules with Apriori, worked

Bills: {milk, bread}, {milk, butter}, {bread, butter}, {milk, bread, butter}. Minimum support 2.

1. Singles: milk 3, bread 3, butter 3. All pass.
2. Pairs: milk-bread 2, milk-butter 2, bread-butter 2. All pass.
3. Triple: 1. It fails.

Rule milk → bread: support 2/4 = 50%, confidence 2/3 = 67%. **Lift** = confidence ÷ support(bread) = 0.67/0.75 = 0.89. Below 1 means they appear together less than chance would suggest.

**FP-growth** does the same with a tree and no candidate lists.

## Classification methods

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

## Clustering, worked with k-means

Points 1, 2, 9, 10, with k = 2 and starting centres 1 and 2.

1. Nearest: {1} and {2, 9, 10}. New centres 1 and 7.
2. Nearest: {1, 2} and {9, 10}. New centres 1.5 and 9.5.
3. Nothing changes. Stop.

**Hierarchical** clustering joins the nearest groups step by step into a tree (**dendrogram**). **DBSCAN** finds crowded areas and marks lonely points as noise.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q40; [November 2020](../../previous-papers/sessions/november-2020.md) Q83; [December 2023](../../previous-papers/sessions/december-2023.md) Q85.

## Regression, hidden Markov models and sequences

**Linear regression** fits y = a + bx, the line with the least squared error. For points (1, 2), (2, 4), (3, 6) it is y = 2x. **Logistic regression** gives a probability for yes or no.

A **hidden Markov model (HMM)** has states you cannot see and signs you can. You see a friend carry an umbrella and guess the weather. **Forward algorithm:** how likely are these signs? **Viterbi:** what is the most likely hidden path? **Baum-Welch:** learn the numbers. Used in speech recognition.

**Sequence mining** finds order: "phone, then case, then earphones".

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q64.

## Summarisation, dependency, link and social network analysis

**Summarisation** gives short descriptions, such as averages for each group. **Dependency modelling** finds which facts depend on others. **Link analysis** studies connections: **PageRank** says that a page is important if important pages link to it. **Social network analysis** looks at people as dots: who has the most links (**degree centrality**), who lies on many paths (**betweenness**), and which groups are close (**communities**).

## Choosing the right mining task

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

## Fuzzy c-means, PCA and overfitting

**k-means** puts a point in one group. **Fuzzy c-means** gives it a share in every group, such as 0.8 and 0.2; the shares add up to 1.

**Manhattan distance:** ∣x₁ − x₂∣ + ∣y₁ − y₂∣. Example: (1, 2) to (4, 6): 3 + 4 = 7. Euclidean: 5. With Manhattan distance the best centre is the **median**.

**PCA (principal component analysis)** replaces many related columns by a few new ones that keep most of the variation. It is unsupervised.

**Overfitting:** good on old data, bad on new. **Apriori** uses: every subset of a frequent set is frequent.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q64; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q73.

## Data scrubbing, and rules from a decision tree

**Data scrubbing (cleaning)** improves the quality of data **before** it goes into the warehouse: spelling, duplicates, missing values. Then an **upgrade** or load follows. A warehouse also keeps **summary** data that daily systems do not have.

**Tree to rules:** follow a branch and join its tests with **AND**; join different branches with **OR**.

**Worked example.** "Rain = no AND holiday = yes → go out" OR "Rain = yes AND car = yes → go out".

**C4.5** builds decision trees. **Linear regression** gives a number; **logistic regression** gives a class.

**DBSCAN, in order:** find neighbours and mark core points → start a cluster at a core point → add everything reachable → leave the rest as noise.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q78, Q81; [December 2019](../../previous-papers/sessions/december-2019.md) Q81; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q16; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q64, Q75, Q79; [December 2024](../../previous-papers/sessions/december-2024.md) Q15.

## Underfitting and overfitting

| | Training data | New data | Cause |
|---|---|---|---|
| **Underfitting** | Bad | Bad | The model is too simple |
| Good fit | Good | Good | |
| **Overfitting** | Very good | Bad | The model has learned the noise |

**Worked example.** A straight line through points that lie on a curve underfits. A wild curve through every single point overfits.

**Against underfitting:** a richer model, better columns, longer training. **Against overfitting:** more data, a simpler model, pruning a tree, stopping early.

**Is a rule interesting?** Support (how often), confidence (how sure) and lift (better than chance) measure this.

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q13.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q47: Finding useful patterns in large databases.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q48: Which is not clustering?

---

[Previous: Enhanced data models](../unit-04/07-enhanced-data-models.md) · [Next: Big data and NoSQL](../unit-04/09-big-data-and-nosql.md)
