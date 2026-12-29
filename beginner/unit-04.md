# Unit 4 from zero: Database Management Systems

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/04-database-management-systems.md)

This unit has 9 lessons and 82 detailed sub-topics.

**Practise the whole unit:** [48 questions in the same order](../practice/units/paper-2-unit-04.md).

## [1. Database concepts and architecture](unit-04/01-database-concepts-and-architecture.md)

A database is an organised store of facts: schemas, instances, three levels, data independence

- Data models
- Three-schema architecture, with an example
- Database languages and interfaces
- People who use a database
- Centralised and client-server architecture
- Phases of database design

## [2. Data modelling](unit-04/02-data-modelling.md)

Planning tables: ER diagrams, relational model, keys, constraints, relational algebra and calculus

- Attributes in an ER diagram
- Weak entities and extended ER
- From ER diagram to tables, worked
- Constraints and what breaks them
- Counting super keys
- Relational algebra, worked
- Relational calculus and Codd's rules
- How the kinds of keys relate
- Specialisation and generalisation, in exam words
- Kinds of attributes, and counting join rows
- Kinds of join

## [3. SQL](unit-04/03-sql.md)

The language for asking a database questions: create, insert, select, join, views, triggers, injection

- Data types and constraints
- Queries on a sample table
- Joins
- Subqueries: IN, EXISTS, ANY, ALL
- Views, procedures, functions and triggers
- SQL injection and how to stop it
- Storage, aggregates and nested queries
- Query language facts
- Changing tables, comparing with ALL, and "every"

## [4. Normalisation](unit-04/04-normalisation.md)

Splitting tables to avoid repeated facts: functional dependency, 1NF to 5NF, BCNF

- Why bad tables hurt: anomalies
- Rules for functional dependencies
- Finding candidate keys, worked
- Minimal (canonical) cover, worked
- Testing the normal form, worked
- Lossless join and dependency preservation
- Fourth and fifth normal forms
- Lossless or not? Three quick cases
- Several candidate keys, worked
- Minimal cover, worked

## [5. Transactions and concurrency](unit-04/05-transactions-and-concurrency.md)

Many users at once without mistakes: ACID, serializability, locks, recovery

- Transaction states
- Schedules: view and conflict serialisable
- Recoverable, cascadeless and strict
- Locking in detail
- Timestamp, optimistic and multiversion methods
- Recovery with logs, worked
- Isolation levels and security
- The phantom problem and predicate locks
- Drawing the precedence graph, worked
- Intention locks
- The phantom, and Thomas's write rule

## [6. Query processing and optimization](unit-04/06-query-processing-and-optimization.md)

How the database finds the fastest way to answer

- Steps of query processing
- Heuristic optimisation, worked
- Cost of selections and joins
- External sorting
- Indexes: dense, sparse and multilevel
- Clustered and unclustered index cost
- How many pointers fit in one index block?
- Hash files that can grow

## [7. Enhanced data models](unit-04/07-enhanced-data-models.md)

Time-based, multimedia, deductive, XML, mobile, geographic and distributed databases

- Object and object-relational databases
- Temporal data, worked
- Multimedia and spatial data
- Deductive databases and Datalog
- XML and internet databases
- Mobile and genome databases
- Distributed databases in detail

## [8. Data warehousing and mining](unit-04/08-data-warehousing-and-mining.md)

A big store for analysis, and finding patterns: OLAP, association rules, classification, clustering

- OLTP and OLAP compared
- Data cube and concept hierarchy
- Steps of data mining (KDD)
- Association rules with Apriori, worked
- Classification methods
- Clustering, worked with k-means
- Regression, hidden Markov models and sequences
- Summarisation, dependency, link and social network analysis
- Choosing the right mining task
- Fuzzy c-means, PCA and overfitting
- Data scrubbing, and rules from a decision tree
- Underfitting and overfitting

## [9. Big data and NoSQL](unit-04/09-big-data-and-nosql.md)

Data too large for ordinary databases: Hadoop, MapReduce, CAP, key-value, document and graph stores

- Characteristics and types of big data
- HDFS in detail
- MapReduce, worked
- NoSQL types with examples
- Querying, indexing and scaling NoSQL
- CAP theorem with an example
- Tools around Hadoop
- More names to match
