# Data warehousing, mining, big data and NoSQL

[Back to Unit 4](../04-database-management-systems.md)

**Syllabus covered:** data modelling for warehouses; concept hierarchy; OLAP and OLTP; association rules; classification; clustering; regression; support vector machine; k-nearest neighbour; hidden Markov model; summarisation; dependency modelling; link, sequence and social network analysis; big data; MapReduce, Hadoop and HDFS; NoSQL.

## Data warehouse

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

### Star schema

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

## Data mining

**KDD steps:** clean → integrate → select → transform → **mine** → evaluate → present.

```mermaid
flowchart TD
  Q{Are there labelled examples?} -->|Yes| A{What is predicted?}
  Q -->|No| B[Clustering, association, summarisation]
  A -->|A class| C[Classification]
  A -->|A number| D[Regression]
```

### Association rules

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

### Classification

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

### Clustering

**k-means:** choose k centres; give each point to the nearest centre; move each centre to the average; repeat.

*Example.* 2, 4, 10, 12 with centres 2 and 4. Groups {2}, {4, 10, 12}, new centres 2 and 8.67. Next {2, 4}, {10, 12}, centres **3 and 11**. Stable.

| Method | Point |
|---|---|
| k-means | Fast; needs k; round clusters; sensitive to outliers |
| k-medoids | Uses real points; handles outliers better |
| Hierarchical | Draws a tree (dendrogram); no k needed |
| DBSCAN | Finds any shape and marks noise |

### Regression

Fit y = a + bx with the least squared error. b = Σ(x − x̄)(y − ȳ)/Σ(x − x̄)². For (1, 2), (2, 4), (3, 5): b = 3/2 = **1.5**, a = 3.67 − 3 = **0.67**. *Logistic* regression predicts a class, in spite of its name.

### Hidden Markov model

**Start here.** You cannot see the weather (hidden), but you see whether a friend carries an umbrella (visible). Guess the weather day by day.

It has transition, emission and starting probabilities.

| Question | Algorithm |
|---|---|
| How likely is this sequence? | Forward |
| Which hidden path is most likely? | **Viterbi** |
| How do I learn the probabilities? | Baum-Welch |

### Others

| Task | Example |
|---|---|
| Summarisation | Average sale per region |
| Dependency modelling | Bayesian network |
| Link analysis | PageRank: a page is important if important pages link to it |
| Sequence analysis | Phone, then cover, then charger |
| Social network analysis | *Degree* (many friends), *closeness* (near to all), *betweenness* (a bridge) |

## Big data

**The Vs:** volume, velocity, variety; also veracity and value. **Types:** structured (tables), semi-structured (JSON, XML), unstructured (video, text).

### Hadoop

| Part | Job |
|---|---|
| **HDFS** | Stores files in large blocks (128 MB by default), 3 copies |
| **YARN** | Shares out CPU and memory |
| **MapReduce** | Batch processing |

The **NameNode** knows *where* the blocks are. The **DataNodes** hold them. A 500 MB file needs **4** blocks, and 1,500 MB of disk with 3 copies. The last block uses only what it needs.

```mermaid
flowchart LR
  I1["a b a"] --> M1["Map: a1 b1 a1"]
  I2["b c"] --> M2["Map: b1 c1"]
  M1 --> S["Shuffle: a[1,1] b[1,1] c[1]"]
  M2 --> S
  S --> R["Reduce: a2 b2 c1"]
```

"Move the program to the data" saves network. HDFS suits *write once, read many*; it is poor for many small files. **Spark** keeps data in memory, so repeated steps are faster.

## NoSQL

**Start here.** NoSQL gives up some relational features (joins, strict consistency) to gain scale and flexible records.

| Type | Think | Example | Use |
|---|---|---|---|
| Key-value | A huge HashMap | Redis, DynamoDB | Sessions, cache |
| Document | JSON files | MongoDB, CouchDB | Catalogues |
| Column family | Wide rows | Cassandra, HBase | Logs, time series |
| Graph | Nodes and edges | Neo4j | Friends, fraud |

**CAP.** When the network splits (P), choose **C**onsistency or **A**vailability. Without a split you can have both. **BASE:** basically available, soft state, eventual consistency.

**Quorum:** with N copies, a read surely meets the latest write if **R + W > N**. N = 3, R = 2, W = 2 works.

**Querying and ordering:** design tables from the queries. The *partition key* chooses the node, the *sort key* orders rows inside it. Secondary indexes cost extra writes. **Sharding** splits data; *consistent hashing* moves few keys when a node is added. **LSM trees** make writes fast; a *Bloom filter* says "surely not here" or "perhaps here".

**In the cloud:** managed services such as DynamoDB, Bigtable, Firestore and Cosmos DB; you pay for use, and scaling is automatic.

## Check yourself

1. How many cuboids does a cube with 5 dimensions and no hierarchies have?
2. 200 bills: 80 with tea, 50 with sugar, 40 with both. Find the confidence and lift of tea → sugar.
3. How many HDFS blocks does a 1 GB file need at 128 MB?
4. N = 5 and W = 3. What is the least R for a strong read?

<details>
<summary>Show answers</summary>

1. **32**.
2. **50% and 2**. 40/80, and 0.5/0.25.
3. **8**.
4. **3**.

</details>
