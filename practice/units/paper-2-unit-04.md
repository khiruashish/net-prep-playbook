# Paper 2, Unit 4: questions on Database Management Systems

[All question sets](../README.md) · [Lessons for this unit](../../beginner/unit-04.md)

48 questions in the order of the syllabus. They are original practice questions, **not** previous-year questions. Choose your answer first, then open the solution.

**Topics**

- 1. Database concepts and architecture: Q1 to Q4
- 2. Data modelling: Q5 to Q12
- 3. SQL: Q13 to Q20
- 4. Normalisation: Q21 to Q28
- 5. Transactions and concurrency: Q29 to Q32
- 6. Query processing and optimization: Q33 to Q36
- 7. Enhanced data models: Q37 to Q40
- 8. Data warehousing and mining: Q41 to Q44
- 9. Big data and NoSQL: Q45 to Q48

## 1. Database concepts and architecture

[Read the lesson first](../../beginner/unit-04/01-database-concepts-and-architecture.md)

**Q1.** *Why a DBMS?.* Which are advantages of a DBMS over simple files?

- **A.** Less repeated data
- **B.** Several users can work safely at the same time
- **C.** No need for any backup
- **D.** Access rights can be set

Options:

- (A) D only
- (B) A, B and C only
- (C) B, C and D only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

A DBMS makes backup and recovery easier, but not needless.

</details>

**Q2.** *Languages.* Match each language with its job.

| | List I | | List II |
|---|---|---|---|
| **A** | DDL | **I** | Describes the storage |
| **B** | DML | **II** | Defines tables |
| **C** | DCL | **III** | Gives and takes rights |
| **D** | SDL | **IV** | Changes and reads rows |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-II, B-IV, C-III, D-I
- (C) A-II, B-III, C-I, D-IV
- (D) A-II, B-III, C-IV, D-I

<details><summary>Show answer</summary>

**(B)** A-II, B-IV, C-III, D-I

SQL covers most of these jobs in one language.

</details>

**Q3.** *Schema and instance.* The present content of a database at one moment is its

- (A) model
- (B) view
- (C) instance
- (D) schema

<details><summary>Show answer</summary>

**(C)** instance

The schema changes rarely, the instance all the time.

</details>

**Q4.** *Design phases.* Put the phases of database design in order.

- **A.** Collect the requirements
- **B.** Logical design (tables)
- **C.** Physical design (files and indexes)
- **D.** Conceptual design (ER diagram)

Options:

- (A) A, D, B, C
- (B) D, A, B, C
- (C) C, D, A, B
- (D) B, D, A, C

<details><summary>Show answer</summary>

**(A)** A, D, B, C

Between the second and the third phase the DBMS is chosen.

</details>


## 2. Data modelling

[Read the lesson first](../../beginner/unit-04/02-data-modelling.md)

**Q5.** *Natural join size.* R(A, B) has 40 rows and S(B, C) has 12 rows. B is the primary key of S, and a non-null foreign key in R. How many rows does the natural join have?

- (A) 52
- (B) 40
- (C) 480
- (D) 12

<details><summary>Show answer</summary>

**(B)** 40

Each row of R finds exactly one partner in S, so the join has as many rows as R.

</details>

**Q6.** *Outer join.* Table X has keys 1, 2, 3, 4. Table Y has keys 3, 4, 5. How many rows has the full outer join on the key?

- (A) 2
- (B) 12
- (C) 7
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

Two keys match (3, 4). Add the lonely rows 1, 2 from X and 5 from Y: 2 + 2 + 1 = 5.

</details>

**Q7.** *Tables from an ER diagram.* Two entity sets E and F are linked by a many-to-many relationship that has one attribute. What is the smallest number of tables?

- (A) 1
- (B) 4
- (C) 3
- (D) 2

<details><summary>Show answer</summary>

**(C)** 3

One table for E, one for F and one for the relationship, which holds both keys and its attribute.

</details>

**Q8.** *Keys.* Which statements are true?

- **A.** Every candidate key is a superkey
- **B.** Every superkey is a candidate key
- **C.** A table can have several candidate keys
- **D.** A primary key may contain a null value

Options:

- (A) A and D only
- (B) C and D only
- (C) A and C only
- (D) B and C only

<details><summary>Show answer</summary>

**(C)** A and C only

A candidate key is a smallest superkey. One candidate key becomes the primary key, which can never be null.

</details>

**Q9.** *Attributes.* Match each kind of attribute with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | Composite | **I** | Languages a person speaks |
| **B** | Multivalued | **II** | Full name: first and last |
| **C** | Derived | **III** | Years of service, from the joining date |
| **D** | Key | **IV** | Employee number |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-I, B-IV, C-III, D-II
- (C) A-IV, B-II, C-III, D-I
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-III, D-IV

Derived values are worked out, so they are usually not stored.

</details>

**Q10.** *Algebra signs.* Match each operation with its result.

| | List I | | List II |
|---|---|---|---|
| **A** | Selection σ | **I** | Some of the rows |
| **B** | Projection π | **II** | Same rows, new names |
| **C** | Division ÷ | **III** | Some of the columns |
| **D** | Renaming ρ | **IV** | Rows linked with **every** row of another table |

Options:

- (A) A-II, B-III, C-I, D-IV
- (B) A-I, B-III, C-IV, D-II
- (C) A-III, B-II, C-IV, D-I
- (D) A-II, B-I, C-IV, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-III, C-IV, D-II

Division answers questions with the word "every", such as students who took every course.

</details>

**Q11.** *Division.* Took = {(s1, c1), (s1, c2), (s2, c1), (s3, c1), (s3, c2), (s3, c3)}. Need = {c1, c2}. What is Took ÷ Need?

- (A) {s1}
- (B) {s3}
- (C) {s1, s2, s3}
- (D) {s1, s3}

<details><summary>Show answer</summary>

**(D)** {s1, s3}

s1 has both c1 and c2. s3 has both and one more, which is fine. s2 misses c2.

</details>

**Q12.** *Foreign key.* Read the assertion and the reason, then choose.

- **Assertion A:** A foreign key can never hold a null value.
- **Reason R:** A foreign key value that is not null must exist in the table it refers to.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

A foreign key may be null unless NOT NULL is added. R states the rule correctly.

</details>


## 3. SQL

[Read the lesson first](../../beginner/unit-04/03-sql.md)

**Q13.** *Count.* Column bonus holds 100, NULL, 300, NULL, 200. What do COUNT(\*) and AVG(bonus) give?

- (A) 3 and 120
- (B) 5 and 200
- (C) 3 and 200
- (D) 5 and 120

<details><summary>Show answer</summary>

**(B)** 5 and 200

COUNT(\*) counts rows. AVG leaves out NULLs: 600/3 = 200.

</details>

**Q14.** *WHERE or HAVING.* Which query lists departments with more than 10 workers?

- (A) `SELECT dept FROM emp HAVING dept > 10`
- (B) `SELECT dept FROM emp GROUP BY dept WHERE COUNT(*) > 10`
- (C) `SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > 10`
- (D) `SELECT dept FROM emp WHERE COUNT(*) > 10 GROUP BY dept`

<details><summary>Show answer</summary>

**(C)** `SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > 10`

WHERE tests single rows before grouping. HAVING tests groups.

</details>

**Q15.** *SQL families.* Match each command with its family.

| | List I | | List II |
|---|---|---|---|
| **A** | CREATE | **I** | DML |
| **B** | INSERT | **II** | DCL |
| **C** | GRANT | **III** | DDL |
| **D** | COMMIT | **IV** | TCL |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-III, B-IV, C-I, D-II
- (C) A-III, B-I, C-IV, D-II
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(A)** A-III, B-I, C-II, D-IV

DDL shapes tables, DML handles rows, DCL gives rights, TCL handles transactions.

</details>

**Q16.** *Removing things.* Match each command with its effect.

| | List I | | List II |
|---|---|---|---|
| **A** | DELETE | **I** | Removes one column |
| **B** | TRUNCATE | **II** | Removes chosen rows |
| **C** | DROP | **III** | Removes the table itself |
| **D** | ALTER … DROP COLUMN | **IV** | Removes all rows, keeps the table |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-IV, B-I, C-III, D-II
- (C) A-IV, B-II, C-III, D-I
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(D)** A-II, B-IV, C-III, D-I

Only DELETE takes a WHERE part.

</details>

**Q17.** *UNION.* Which statements are true?

- **A.** UNION removes repeated rows
- **B.** UNION ALL keeps repeated rows
- **C.** The two queries may have different numbers of columns
- **D.** INTERSECT keeps rows found in both results

Options:

- (A) A only
- (B) A, B and D only
- (C) B, C and D only
- (D) All of them

<details><summary>Show answer</summary>

**(B)** A, B and D only

Both queries must have the same number of columns with matching types.

</details>

**Q18.** *Logical order.* In which order does SQL work out these parts of a query?

- **A.** SELECT
- **B.** WHERE
- **C.** GROUP BY
- **D.** HAVING
- **E.** FROM

Options:

- (A) E, C, D, A, B
- (B) D, B, C, A, E
- (C) E, B, C, D, A
- (D) C, E, D, B, A

<details><summary>Show answer</summary>

**(C)** E, B, C, D, A

SELECT is written first but worked out late. ORDER BY comes after it.

</details>

**Q19.** *Not equal to all.* Prices in shop S: 40, 55, 70. Which prices satisfy price > ALL (prices in S)?

- (A) Those above 40
- (B) None, because ALL needs equality
- (C) Those above 55
- (D) Only those above 70

<details><summary>Show answer</summary>

**(D)** Only those above 70

Larger than all means larger than the largest. > ANY would mean above 40.

</details>

**Q20.** *NULL.* Read the assertion and the reason, then choose.

- **Assertion A:** WHERE phone = NULL finds the rows without a phone number.
- **Reason R:** Comparing anything with NULL gives "unknown", not true.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

Use IS NULL. Because of the rule in R, "= NULL" never finds a row.

</details>


## 4. Normalisation

[Read the lesson first](../../beginner/unit-04/04-normalisation.md)

**Q21.** *Closure.* R(A, B, C, D, E) with A → B, B → C, CD → E. What is {A, D}⁺?

- (A) {A, B, C, D, E}
- (B) {A, B, C, D}
- (C) {A, B, D, E}
- (D) {A, D}

<details><summary>Show answer</summary>

**(A)** {A, B, C, D, E}

A gives B, B gives C, and C with D gives E. So AD is a key.

</details>

**Q22.** *Candidate keys.* R(P, Q, R, S) with P → Q, Q → P, P → R, R → S. How many candidate keys are there?

- (A) 4
- (B) 3
- (C) 2
- (D) 1

<details><summary>Show answer</summary>

**(C)** 2

P gives Q, R, S. Q gives P and then everything. R and S cannot give P, so the keys are P and Q.

</details>

**Q23.** *Highest normal form.* R(A, B, C) with key AB and also C → B. In which normal form is R at most?

- (A) BCNF
- (B) 3NF
- (C) 1NF
- (D) 2NF

<details><summary>Show answer</summary>

**(B)** 3NF

C is not a superkey, so BCNF fails. But B is part of a key (prime), so 3NF holds.

</details>

**Q24.** *Second normal form.* Marks(roll, subject, teacher, marks) has key (roll, subject), and subject → teacher. What is the problem?

- (A) A partial dependency, so it is not in 2NF
- (B) A transitive dependency, so it is not in 3NF only
- (C) There is no problem
- (D) A multivalued dependency

<details><summary>Show answer</summary>

**(A)** A partial dependency, so it is not in 2NF

teacher depends on only a part of the key.

</details>

**Q25.** *Lossless join.* R(A, B, C) has only A → B. Which splits are lossless?

- **A.** (A, B) and (A, C)
- **B.** (A, B) and (B, C)
- **C.** (A, C) and (B, C)

Options:

- (A) All of them
- (B) B only
- (C) A and B only
- (D) A only

<details><summary>Show answer</summary>

**(D)** A only

The common column must be a key of one part. A is a key of (A, B). B and C are not keys of anything here.

</details>

**Q26.** *Normal forms.* Match each normal form with what it removes.

| | List I | | List II |
|---|---|---|---|
| **A** | 2NF | **I** | Transitive dependencies of non-key columns |
| **B** | 3NF | **II** | Join dependencies that do not come from keys |
| **C** | 4NF | **III** | Partial dependencies on a key |
| **D** | 5NF | **IV** | Non-trivial multivalued dependencies |

Options:

- (A) A-IV, B-I, C-II, D-III
- (B) A-III, B-I, C-IV, D-II
- (C) A-III, B-IV, C-II, D-I
- (D) A-II, B-I, C-III, D-IV

<details><summary>Show answer</summary>

**(B)** A-III, B-I, C-IV, D-II

Each step assumes that the earlier forms already hold.

</details>

**Q27.** *Steps of normalising.* Put the normal forms in order, from weakest to strongest.

- **A.** BCNF
- **B.** 1NF
- **C.** 3NF
- **D.** 2NF

Options:

- (A) B, D, C, A
- (B) D, A, C, B
- (C) B, A, D, C
- (D) A, D, B, C

<details><summary>Show answer</summary>

**(A)** B, D, C, A

BCNF is a stricter 3NF. Then come 4NF and 5NF.

</details>

**Q28.** *BCNF.* Read the assertion and the reason, then choose.

- **Assertion A:** A table can be in 3NF but not in BCNF.
- **Reason R:** Every dependency X → A that 3NF allows has a superkey as X.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

3NF also allows X → A when A is part of a candidate key. That exception is the only difference between the two.

</details>


## 5. Transactions and concurrency

[Read the lesson first](../../beginner/unit-04/05-transactions-and-concurrency.md)

**Q29.** *ACID.* Match each property with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Atomicity | **I** | All or nothing |
| **B** | Consistency | **II** | Transactions do not disturb each other |
| **C** | Isolation | **III** | Results survive a crash |
| **D** | Durability | **IV** | From one correct state to another |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-II, B-I, C-IV, D-III
- (C) A-I, B-IV, C-II, D-III
- (D) A-II, B-IV, C-I, D-III

<details><summary>Show answer</summary>

**(C)** A-I, B-IV, C-II, D-III

The recovery part looks after the first and the last.

</details>

**Q30.** *Conflict.* Which pair of operations is **in conflict**?

- (A) T1 writes X, T2 writes Y
- (B) T1 reads X, T1 writes X
- (C) T1 reads X, T2 reads X
- (D) T1 reads X, T2 writes X

<details><summary>Show answer</summary>

**(D)** T1 reads X, T2 writes X

There must be different transactions, the same item and at least one write.

</details>

**Q31.** *Serialisable?.* The schedule is r1(X), w2(X), w1(X). What is it?

- (A) Conflict serialisable as T2, T1
- (B) Not conflict serialisable
- (C) Serial
- (D) Conflict serialisable as T1, T2

<details><summary>Show answer</summary>

**(B)** Not conflict serialisable

r1 before w2 gives T1 → T2, and w2 before w1 gives T2 → T1: a loop.

</details>

**Q32.** *Problems.* Match each problem with its picture.

| | List I | | List II |
|---|---|---|---|
| **A** | Dirty read | **I** | The same row changes between two reads |
| **B** | Lost update | **II** | Two writers, and one result vanishes |
| **C** | Unrepeatable read | **III** | Reading a value that is later taken back |
| **D** | Phantom | **IV** | New rows appear between two reads |

Options:

- (A) A-III, B-II, C-I, D-IV
- (B) A-III, B-I, C-IV, D-II
- (C) A-II, B-I, C-III, D-IV
- (D) A-IV, B-III, C-I, D-II

<details><summary>Show answer</summary>

**(A)** A-III, B-II, C-I, D-IV

Higher isolation levels remove these problems one by one.

</details>


## 6. Query processing and optimization

[Read the lesson first](../../beginner/unit-04/06-query-processing-and-optimization.md)

**Q33.** *Query processing.* Put the steps in order.

- **A.** Choose a cheap plan
- **B.** Turn it into relational algebra
- **C.** Run the plan
- **D.** Parse and check the query

Options:

- (A) C, B, A, D
- (B) A, B, C, D
- (C) D, B, A, C
- (D) D, A, B, C

<details><summary>Show answer</summary>

**(C)** D, B, A, C

The third step is the work of the optimiser.

</details>

**Q34.** *Heuristic.* Which rule usually makes a query quicker?

- (A) Join the largest tables first
- (B) Do Cartesian products first
- (C) Do projections last
- (D) Do selections as early as possible

<details><summary>Show answer</summary>

**(D)** Do selections as early as possible

Early selection makes all later steps smaller.

</details>

**Q35.** *Nested loops.* Table R has 40 blocks and S has 300 blocks. Block nested loops use one block for each. How many block reads are needed at least?

- (A) 12,300
- (B) 12,040
- (C) 12,000
- (D) 340

<details><summary>Show answer</summary>

**(B)** 12,040

Smaller table outside: 40 + 40 × 300 = 12,040.

</details>

**Q36.** *Dense and sparse.* Read the assertion and the reason, then choose.

- **Assertion A:** A sparse index can be used only if the file is ordered by the key.
- **Reason R:** A sparse index has one entry for each block and not for each row.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

The rows between two entries can be found only if they lie in order.

</details>


## 7. Enhanced data models

[Read the lesson first](../../beginner/unit-04/07-enhanced-data-models.md)

**Q37.** *Special databases.* Match each kind with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Temporal | **I** | Pictures, sound and films |
| **B** | Spatial | **II** | Points, lines and areas on a map |
| **C** | Deductive | **III** | Keeps the time when a fact was valid |
| **D** | Multimedia | **IV** | Finds new facts by rules |

Options:

- (A) A-II, B-III, C-IV, D-I
- (B) A-II, B-I, C-IV, D-III
- (C) A-III, B-II, C-IV, D-I
- (D) A-III, B-IV, C-I, D-II

<details><summary>Show answer</summary>

**(C)** A-III, B-II, C-IV, D-I

A geographic information system uses spatial data.

</details>

**Q38.** *Distributed databases.* Which are true?

- **A.** Horizontal fragments hold some of the rows
- **B.** Vertical fragments hold some of the columns and the key
- **C.** Replication makes writing cheaper
- **D.** Two-phase commit makes all sites decide the same

Options:

- (A) A and D only
- (B) B only
- (C) B and D only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

Replication speeds up reading, but every copy must be written.

</details>

**Q39.** *Datalog.* grand(X, Z) :- parent(X, Y), parent(Y, Z). With parent(a, b), parent(b, c) and parent(c, d), how many grand facts follow?

- (A) 2
- (B) 3
- (C) 0
- (D) 1

<details><summary>Show answer</summary>

**(A)** 2

grand(a, c) and grand(b, d).

</details>

**Q40.** *Object-relational.* Which feature is typical of an **object-relational** database?

- (A) Tables without rows
- (B) No use of SQL
- (C) Only plain numbers and texts
- (D) Own data types and inheritance of tables

<details><summary>Show answer</summary>

**(D)** Own data types and inheritance of tables

It extends the relational model and keeps SQL.

</details>


## 8. Data warehousing and mining

[Read the lesson first](../../beginner/unit-04/08-data-warehousing-and-mining.md)

**Q41.** *Warehouse words.* Match each word with its meaning.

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

**Q42.** *Support.* Of 500 baskets, 60 hold bread and jam. What is the support of {bread, jam}?

- (A) 8.3%
- (B) 12%
- (C) 60%
- (D) 30%

<details><summary>Show answer</summary>

**(B)** 12%

60/500 = 0.12.

</details>

**Q43.** *Tasks of mining.* Match each task with a question.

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

**Q44.** *k-means.* The points 2, 4, 10, 12 are grouped with the centres 3 and 6. What are the centres after one round?

- (A) 3 and 11
- (B) 5.3 and 12
- (C) 3 and 6
- (D) 2 and 12

<details><summary>Show answer</summary>

**(A)** 3 and 11

2 and 4 are nearer to 3, and 10 and 12 nearer to 6. The new means are 3 and 11.

</details>


## 9. Big data and NoSQL

[Read the lesson first](../../beginner/unit-04/09-big-data-and-nosql.md)

**Q45.** *Vs of big data.* Match each V with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Volume | **I** | Tables, texts, pictures, sound |
| **B** | Velocity | **II** | Data arrive quickly |
| **C** | Variety | **III** | Can we trust the data? |
| **D** | Veracity | **IV** | Very much data |

Options:

- (A) A-IV, B-III, C-I, D-II
- (B) A-I, B-IV, C-II, D-III
- (C) A-II, B-III, C-I, D-IV
- (D) A-IV, B-II, C-I, D-III

<details><summary>Show answer</summary>

**(D)** A-IV, B-II, C-I, D-III

Value is often named as the fifth V.

</details>

**Q46.** *HDFS blocks.* A file of 500 MB is stored in blocks of 128 MB with 3 copies. How many blocks are stored in all?

- (A) 4
- (B) 15
- (C) 12
- (D) 9

<details><summary>Show answer</summary>

**(C)** 12

500/128 needs 4 blocks, and 4 × 3 = 12.

</details>

**Q47.** *NoSQL kinds.* Match each kind with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | Key-value | **I** | Redis |
| **B** | Document | **II** | Neo4j |
| **C** | Wide column | **III** | MongoDB |
| **D** | Graph | **IV** | Cassandra |

Options:

- (A) A-II, B-III, C-I, D-IV
- (B) A-I, B-III, C-IV, D-II
- (C) A-IV, B-I, C-III, D-II
- (D) A-I, B-IV, C-II, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-III, C-IV, D-II

Graph databases are good for networks of friends.

</details>

**Q48.** *CAP.* During a break in the network, a distributed store must choose between

- (A) reading and writing
- (B) partitions and copies
- (C) consistency and availability
- (D) speed and size

<details><summary>Show answer</summary>

**(C)** consistency and availability

The break (P) has happened, so only one of C and A can be kept fully.

</details>

---

[Previous: Unit 3](paper-2-unit-03.md) · [Next: Unit 5](paper-2-unit-05.md)
