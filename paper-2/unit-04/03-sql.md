# SQL

[Unit 4: Database Management Systems](../04-database-management-systems.md)

*The language for asking a database questions: create, insert, select, join, views, triggers, injection*

**Exam weight:** 26 questions in 13 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

You ask a librarian, "All books by Tagore after 1910, newest first." You do not say which shelf to walk to. SQL is such a request written in fixed words.

### Words you need first

| Word | Meaning |
|---|---|
| **Table** | rows and columns |
| **Clause** | a part of a command |
| **NULL** | value unknown |
| **Join** | put matching rows together |
| **Aggregate** | one number from many rows |

### The whole picture

```mermaid
flowchart LR
N0["FROM"]
N1["WHERE"]
N2["GROUP BY"]
N3["HAVING"]
N4["SELECT"]
N5["ORDER BY"]
N0 --> N1
N1 --> N2
N2 --> N3
N3 --> N4
N4 --> N5
```

### Data definition and data types

CREATE makes, ALTER changes, DROP removes a table. Types: INT, DECIMAL, CHAR, VARCHAR, DATE.

**Where it is used**

- Making a new system or adding a column

> **Common mistake:** CHAR(10) always uses 10 places. VARCHAR(10) uses only what is needed.

> **Common mistake:** DROP removes the table, TRUNCATE all rows, DELETE chosen rows.

### Constraints

PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL, CHECK, DEFAULT.

**Advantages**

- Wrong data is stopped at the door

**Disadvantages and limits**

- Each check takes a little time

### Queries

SELECT columns FROM table WHERE condition. GROUP BY makes groups and HAVING keeps some groups.

**Example:** SELECT dept, COUNT(`*`) FROM staff GROUP BY dept HAVING COUNT(`*`) > 5

**Advantages**

- Short and close to English
- The system finds the best way

**Disadvantages and limits**

- Large nested queries are hard to read
- Dialects differ

> **Common mistake:** Comparing with NULL gives "unknown". Use IS NULL.

### Insert, delete, update

INSERT INTO adds rows, UPDATE ... SET changes, DELETE FROM removes.

**Where it is used**

- Every form you save on a website

> **Common mistake:** Without WHERE, UPDATE and DELETE touch every row.

### Views: the basics

A saved query that looks like a table.

**Advantages**

- Hides secret columns
- Makes long queries simple

**Disadvantages and limits**

- Not every view can be updated
- Slow if it is complicated

### Stored procedures and functions

Named programs kept inside the database. A function returns a value for use in a query; a procedure is called.

**Advantages**

- Less network traffic
- One place for rules

**Disadvantages and limits**

- Hard to move to another database product

### Database triggers

Code that runs by itself when a row is inserted, changed or deleted.

**Advantages**

- Automatic logs and checks

**Disadvantages and limits**

- Hidden actions surprise people
- May start each other in a chain

**Where it is used**

- Stock count goes down when a sale is stored

### SQL injection: the basics

An attacker types SQL into a form, and a careless program runs it.

**Example:** Typing ' OR '1'='1 may make the condition always true.

**Where it is used**

- **Defence:** parameterised queries, input checks, few rights

## Learn

### The basics

**SQL** is the language for talking to a relational database. It reads almost like English.

```mermaid
flowchart LR
  R["SQL commands"] --> N0["DDL: CREATE, ALTER, DROP"]
  R --> N1["DML: INSERT, UPDATE, DELETE, SELECT"]
  R --> N2["DCL: GRANT, REVOKE"]
  R --> N3["TCL: COMMIT, ROLLBACK"]
```

- Make a table: CREATE TABLE Student (id INT PRIMARY KEY, name VARCHAR(30), marks INT);
- Add: INSERT INTO Student VALUES (1, 'Asha', 82);
- Change: UPDATE Student SET marks = 85 WHERE id = 1;
- Remove: DELETE FROM Student WHERE id = 1;
- Ask: SELECT name FROM Student WHERE marks > 80;

**Order of working:** FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY. **WHERE** filters rows. **HAVING** filters groups.

**Totals:** COUNT, SUM, AVG, MIN, MAX.

**Worked example.** Departments with more than 10 students: SELECT dept, COUNT(\*) FROM Student GROUP BY dept HAVING COUNT(\*) > 10;

**Joins:** **inner** keeps only matches. **Left outer** keeps all left rows too. **Full outer** keeps everything.

**View:** a saved question that acts like a table. **Trigger:** an action that runs by itself when data changes. **Index:** speeds up search, slows down inserts a little. **Subquery:** a question inside a question.

**NULL** means unknown. Test it with IS NULL, never with = NULL.

**SQL injection:** an attacker types SQL into a form box to trick the database. Prevent it with **prepared statements**, which treat input only as data.

**Exam tip.** DELETE removes rows, TRUNCATE empties the table, DROP removes the table itself. COUNT(\*) counts all rows; COUNT(col) skips NULLs.

**Quick check.** Which clause filters after grouping?

<details>
<summary>Show the answer</summary>

HAVING.

</details>

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q84; [December 2019](../../previous-papers/2019.md?id=december-2019) Q22; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q99; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q28; [December 2024](../../previous-papers/2024.md?id=december-2024) Q55.

### Data types and constraints

```sql
CREATE TABLE Employee (
  id     INT PRIMARY KEY,
  name   VARCHAR(40) NOT NULL,
  email  VARCHAR(60) UNIQUE,
  salary DECIMAL(10,2) CHECK (salary > 0),
  city   VARCHAR(20) DEFAULT 'Bengaluru',
  dept   INT REFERENCES Dept(id) ON DELETE SET NULL
);
```

**CHAR(10)** always uses 10 places. **VARCHAR(10)** uses only what is needed. ALTER TABLE changes a table; DROP TABLE removes it.

### Queries on a sample table

Emp:

| id | name | dept | salary |
|---|---|---|---|
| 1 | Asha | HR | 40000 |
| 2 | Ravi | IT | 60000 |
| 3 | Meena | IT | 50000 |
| 4 | John | HR | NULL |

Some questions and their answers:

| Query | Result |
|---|---|
| SELECT COUNT(\*) FROM Emp | 4 |
| SELECT COUNT(salary) FROM Emp | 3 |
| SELECT AVG(salary) FROM Emp | 50000 (NULL is ignored) |
| SELECT name FROM Emp WHERE name LIKE 'M%' | Meena |
| SELECT dept, MAX(salary) FROM Emp GROUP BY dept | HR 40000, IT 60000 |

% means any text; _ means exactly one letter. DISTINCT removes repeats.

### Joins

```mermaid
flowchart LR
  R["Joins"] --> N0["INNER: only matches"]
  R --> N1["LEFT: all of the left table"]
  R --> N2["RIGHT: all of the right table"]
  R --> N3["FULL: all of both"]
  R --> N4["CROSS: every pair"]
```

| Join | Keeps |
|---|---|
| INNER | Only matching rows |
| LEFT OUTER | All left rows; NULL where no match |
| RIGHT OUTER | All right rows |
| FULL OUTER | All rows of both |
| CROSS | Every pair |
| SELF | A table with itself |

```sql
SELECT e.name, m.name AS manager
FROM Staff e LEFT JOIN Staff m ON e.mgr_id = m.id;
```

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q97; [November 2021](../../previous-papers/2021.md?id=november-2021) Q65; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q98.

### Subqueries: IN, EXISTS, ANY, ALL

```sql
-- second highest salary
SELECT MAX(salary) FROM Emp
WHERE salary < (SELECT MAX(salary) FROM Emp);
```

**IN:** equals any value in the list. **> ANY:** more than at least one. **> ALL:** more than every one. **EXISTS:** true if the inner query returns any row.

A **correlated** subquery uses a value from the outer row, so it is worked out again for each row.

**Trap:** NOT IN with a list that contains NULL returns no rows.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q96.

### Storage, aggregates and nested queries

**CHAR(n)** always takes n places. **VARCHAR(n)** takes the real length plus a small length field. Example: 'Asha' in CHAR(10) takes 10; in VARCHAR(10) it holds 4 characters (plus the length).

**Aggregate functions:** COUNT, SUM, AVG, MIN, MAX. They ignore NULL, except COUNT(\*).

```sql
INSERT INTO Emp VALUES (5, 'Tara', 'IT', 45000);            -- all columns
INSERT INTO Emp (id, name) VALUES (6, 'Omar'), (7, 'Lila'); -- chosen columns, two rows

-- the 3 most expensive books: fewer than 3 books cost more
SELECT title FROM Book B
WHERE (SELECT COUNT(*) FROM Book T WHERE T.price > B.price) < 3;
```

The inner query is **correlated**: it runs again for each book. "Fewer than n dearer books" means the **n most expensive**.

A **view** is a virtual table. To change values use **UPDATE**; to change the structure use **ALTER**.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q11; [December 2016](../../previous-papers/december-2016-paper-2.md) Q16; [November 2017](../../previous-papers/november-2017-paper-2.md) Q16, Q17, Q20; [July 2018](../../previous-papers/july-2018-paper-2.md) Q61, Q62.

### Changing tables, comparing with ALL, and "every"

```sql
ALTER TABLE emp DROP COLUMN salary;
UPDATE emp SET salary = salary * 1.1
 WHERE dept IN (SELECT id FROM dept WHERE name = 'LAB');
SELECT name FROM emp
 WHERE salary > ALL (SELECT salary FROM emp WHERE dept = 5);
```

**> ALL** means more than the largest. **> ANY** means more than the smallest.

**"Students who passed every course"** uses NOT EXISTS twice: there is no course that this student has not passed.

```sql
SELECT s.name FROM student s WHERE NOT EXISTS
 (SELECT * FROM course c WHERE NOT EXISTS
  (SELECT * FROM pass p WHERE p.sid = s.id AND p.cid = c.id));
```

In relational algebra this is **division**.

**char(10)** always uses 10 places, filled with spaces. **varchar(10)** uses only as many as needed. "cat" takes 10 places or 3.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q77, Q79; [November 2020](../../previous-papers/2020.md?id=november-2020) Q98, Q99, Q100; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q96, Q97, Q100; [June 2025](../../previous-papers/2025.md?id=june-2025) Q17.

### Views, procedures, functions and triggers

```sql
CREATE VIEW HR_Staff AS SELECT id, name FROM Emp WHERE dept = 'HR';

CREATE TRIGGER no_cut BEFORE UPDATE ON Emp FOR EACH ROW
WHEN (NEW.salary < OLD.salary)
  -- raise an error here
```

A **view** stores the question, not the data. You can usually update a view made from one table without grouping. A **stored procedure** is a saved program run with CALL. A **function** returns a value and can be used inside SELECT. A **trigger** runs by itself. The exact trigger syntax differs between products.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q62.

### Query language facts

- **HAVING** filters groups; **GROUP BY** makes them.
- UNION, INTERSECT and EXCEPT (MINUS) remove duplicates; **UNION ALL** keeps them.
- An ordinary subquery: the **innermost** runs first. A correlated one runs again for every outer row.
- **Expressive power:** relational algebra, safe tuple calculus and safe domain calculus are **equal**. SQL is stronger, because it can count, add and repeat (recursive queries).

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q78; [June 2026](../../previous-papers/2026.md?id=june-2026) Q85.

### SQL injection and how to stop it

A careless program joins the user's text into the query. If someone types text that contains SQL, the database runs it. A safe program sends the text separately, so that it is always treated as data:

```java
PreparedStatement ps = con.prepareStatement("SELECT * FROM users WHERE name = ?");
ps.setString(1, userInput);
```

Also check the input, give the program only the permissions it needs, and do not show raw database errors.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Writing SQL queries

All queries use these two tables, and each one was run to get its result.

**Emp**

| id | name | dept | pay | boss |
|---|---|---|---|---|
| 1 | Asha | IT | 50 | NULL |
| 2 | Bala | HR | 30 | 1 |
| 3 | Chitra | IT | 70 | 1 |
| 4 | Dev | Sales | 40 | 3 |
| 5 | Esha | HR | 45 | 3 |
| 6 | Farid | NULL | 35 | 4 |

**Dept**

| dept | city |
|---|---|
| IT | Pune |
| HR | Delhi |
| Sales | Mumbai |
| Legal | Delhi |

**1.** Names of people in IT. Write the SQL.

<details><summary>Show the working</summary>

- `SELECT name FROM Emp WHERE dept = 'IT';`
- WHERE keeps only the matching rows.
- **Result:** Asha, Chitra

</details>

**2.** Names of people who earn between 35 and 50. Write the SQL.

<details><summary>Show the working</summary>

- `SELECT name FROM Emp WHERE pay BETWEEN 35 AND 50;`
- BETWEEN includes both ends.
- **Result:** Asha, Dev, Esha, Farid

</details>

**3.** All different departments in Emp. Write the SQL.

<details><summary>Show the working</summary>

- `SELECT DISTINCT dept FROM Emp WHERE dept IS NOT NULL;`
- DISTINCT removes repeats.
- **Result:** IT, HR, Sales

</details>

**4.** Names in order of pay, highest first. Write the SQL.

<details><summary>Show the working</summary>

- `SELECT name FROM Emp ORDER BY pay DESC;`
- DESC means from high to low.
- **Result:** Chitra, Asha, Esha, Dev, Farid, Bala

</details>

**5.** Names that start with a letter after C. Write the SQL.

<details><summary>Show the working</summary>

- `SELECT name FROM Emp WHERE name >= 'D';`
- Text is compared in alphabetical order.
- **Result:** Dev, Esha, Farid

</details>

**6.** Names that contain "sh". Write the SQL.

<details><summary>Show the working</summary>

- `SELECT name FROM Emp WHERE name LIKE '%sh%';`
- % stands for any letters, or none.
- **Result:** Asha, Esha

</details>

**7.** Who has no department? Write the SQL.

<details><summary>Show the working</summary>

- `SELECT name FROM Emp WHERE dept IS NULL;`
- Use IS NULL. "= NULL" never matches.
- **Result:** Farid

</details>

**8.** How many people are there, and how many have a department? Write the SQL.

<details><summary>Show the working</summary>

- `SELECT COUNT(*), COUNT(dept) FROM Emp;`
- COUNT(&#42;) counts rows. COUNT(dept) leaves out NULL.
- **Result:** (6, 5)

</details>

**9.** The highest, lowest and average pay. Write the SQL.

<details><summary>Show the working</summary>

- `SELECT MAX(pay), MIN(pay), AVG(pay) FROM Emp;`
- These functions turn many rows into one.
- **Result:** (70, 30, 45)

</details>

**10.** The number of people in each department. Write the SQL.

<details><summary>Show the working</summary>

- `SELECT dept, COUNT(*) FROM Emp WHERE dept IS NOT NULL GROUP BY dept ORDER BY dept;`
- GROUP BY makes one row for each department.
- **Result:** (HR, 2); (IT, 2); (Sales, 1)

</details>

**11.** Departments with more than one person. Write the SQL.

<details><summary>Show the working</summary>

- `SELECT dept FROM Emp WHERE dept IS NOT NULL GROUP BY dept HAVING COUNT(*) > 1 ORDER BY dept;`
- WHERE filters rows. HAVING filters groups.
- **Result:** HR, IT

</details>

**12.** Average pay in each department, only if it is above 40. Write the SQL.

<details><summary>Show the working</summary>

- `SELECT dept, AVG(pay) FROM Emp WHERE dept IS NOT NULL GROUP BY dept HAVING AVG(pay) > 40;`
- The average of HR is 37.5 and of Sales is 40, so both drop out.
- **Result:** (IT, 60)

</details>

**13.** Each person with the city of the department. Write the SQL.

<details><summary>Show the working</summary>

- `SELECT name, city FROM Emp JOIN Dept ON Emp.dept = Dept.dept ORDER BY name;`
- Farid is missing, because an inner join needs a match.
- **Result:** (Asha, Pune); (Bala, Delhi); (Chitra, Pune); (Dev, Mumbai); (Esha, Delhi)

</details>

**14.** Everybody with a city, even without a department. Write the SQL.

<details><summary>Show the working</summary>

- `SELECT name, city FROM Emp LEFT JOIN Dept ON Emp.dept = Dept.dept ORDER BY name;`
- LEFT JOIN keeps every row of the left table. Farid gets NULL.
- **Result:** (Asha, Pune); (Bala, Delhi); (Chitra, Pune); (Dev, Mumbai); (Esha, Delhi); (Farid, NULL)

</details>

**15.** Departments with nobody in them. Write the SQL.

<details><summary>Show the working</summary>

- `SELECT dept FROM Dept WHERE dept NOT IN (SELECT dept FROM Emp WHERE dept IS NOT NULL);`
- Take NULL out of the inner list, or NOT IN gives no rows at all.
- **Result:** Legal

</details>

**16.** Who earns more than the average? Write the SQL.

<details><summary>Show the working</summary>

- `SELECT name FROM Emp WHERE pay > (SELECT AVG(pay) FROM Emp);`
- The inner query gives 45 first.
- **Result:** Asha, Chitra

</details>

**17.** Who has the second highest pay? Write the SQL.

<details><summary>Show the working</summary>

- `SELECT name FROM Emp WHERE pay = (SELECT MAX(pay) FROM Emp WHERE pay < (SELECT MAX(pay) FROM Emp));`
- Find the highest among those below the top.
- **Result:** Asha

</details>

**18.** Each person with the name of the boss. Write the SQL.

<details><summary>Show the working</summary>

- `SELECT e.name, b.name FROM Emp e JOIN Emp b ON e.boss = b.id ORDER BY e.name;`
- A self join uses the same table twice, with two short names.
- **Result:** (Bala, Asha); (Chitra, Asha); (Dev, Chitra); (Esha, Chitra); (Farid, Dev)

</details>

**19.** Who earns the most in each department? Write the SQL.

<details><summary>Show the working</summary>

- `SELECT name FROM Emp e WHERE pay = (SELECT MAX(pay) FROM Emp x WHERE x.dept = e.dept) ORDER BY name;`
- The inner query runs again for each row (correlated subquery).
- **Result:** Chitra, Dev, Esha

</details>

**20.** Cities that have an employee. Write the SQL.

<details><summary>Show the working</summary>

- `SELECT DISTINCT city FROM Dept d WHERE EXISTS (SELECT * FROM Emp e WHERE e.dept = d.dept) ORDER BY city;`
- EXISTS is true when the inner query finds at least one row.
- **Result:** Delhi, Mumbai, Pune

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Command groups

| Group | Commands | Can be rolled back? |
|---|---|---|
| DDL | CREATE, ALTER, DROP, TRUNCATE | Depends on the product; no in Oracle and MySQL |
| DML | INSERT, UPDATE, DELETE, SELECT | Yes |
| DCL | GRANT, REVOKE | – |
| TCL | COMMIT, ROLLBACK, SAVEPOINT | – |

```sql
CREATE TABLE emp (
  id     INT PRIMARY KEY,
  name   VARCHAR(50) NOT NULL,
  email  VARCHAR(80) UNIQUE,
  salary DECIMAL(10,2) CHECK (salary > 0),
  dept   INT REFERENCES dept(id) ON DELETE SET NULL
);
```

**PRIMARY KEY and UNIQUE:** one primary key per table and never NULL. Many UNIQUE constraints are allowed; they normally accept NULL.

### The order in which a query runs

```mermaid
flowchart LR
  F[FROM, JOIN] --> W[WHERE] --> G[GROUP BY] --> H[HAVING] --> S[SELECT] --> D[DISTINCT] --> O[ORDER BY]
```

So a column alias from SELECT works in ORDER BY but, in standard SQL, not in WHERE. An aggregate cannot be in WHERE; use HAVING.

**Sample data for this page**

| EMP id | name | dept | salary |
|---|---|---|---|
| 1 | Asha | 10 | 50 |
| 2 | Ravi | 10 | 70 |
| 3 | Meena | 20 | 60 |
| 4 | John | NULL | 40 |

| DEPT id | title |
|---|---|
| 10 | Sales |
| 20 | IT |
| 30 | HR |

### Joins

| Join of EMP and DEPT | Rows | Why |
|---|---|---|
| INNER | 3 | John has no department |
| LEFT | 4 | John kept with NULLs |
| RIGHT | 4 | HR kept with NULLs |
| FULL | 5 | Both kept |
| CROSS | 12 | 4 × 3 |

A **self join** joins a table with itself, for example an employee with the manager.

### NULL and three-valued logic

**Start here.** NULL means "unknown". Is an unknown salary greater than 50? Also unknown.

- `NULL = NULL` is UNKNOWN, not TRUE. Use `IS NULL`.
- WHERE keeps only rows that are TRUE.
- TRUE OR UNKNOWN = TRUE. FALSE AND UNKNOWN = FALSE. The other mixes are UNKNOWN.
- `COUNT(*)` counts rows: 4. `COUNT(dept)` skips NULL: **3**. AVG and SUM skip NULL too.

**The NOT IN trap.** `SELECT title FROM dept WHERE id NOT IN (SELECT dept FROM emp)` returns **no rows**, since the list contains NULL. `NOT EXISTS` correctly gives HR.

### Grouping

```sql
SELECT dept, AVG(salary) FROM emp
WHERE salary >= 50 GROUP BY dept HAVING COUNT(*) >= 2;
```

WHERE leaves Asha, Ravi, Meena. The groups are 10 (two rows) and 20 (one row). HAVING keeps **dept 10, average 60**. NULLs form one group of their own in GROUP BY.

### Subqueries

| Kind | Runs | Example |
|---|---|---|
| Simple | Once | Salary above the overall average |
| Correlated | In theory once for each outer row | Salary above the average of *own* department |

```sql
SELECT name FROM emp e
WHERE salary > (SELECT AVG(salary) FROM emp WHERE dept = e.dept);
```

Department 10 averages 60, so the answer is **Ravi**.

- `> ALL (list)`: greater than the largest. For an **empty** list it is TRUE.
- `> ANY (list)`: greater than the smallest. For an empty list it is FALSE.

**Second highest salary:** `SELECT MAX(salary) FROM emp WHERE salary < (SELECT MAX(salary) FROM emp)` gives **60**.

**"For all" query** (division): students for whom there is *no* required course that they have *not* taken: two NOT EXISTS, one inside the other.

### Changing data

| | DELETE | TRUNCATE | DROP |
|---|---|---|---|
| Removes | Chosen rows | All rows | Rows and table |
| WHERE | Yes | No | No |
| Fires row triggers | Yes | Usually no | No |

### Views

A view is a **stored query**; it holds no data. It hides columns, simplifies queries and gives logical independence. A *materialised* view does store its result and must be refreshed.

A simple view of one table is updatable. One with GROUP BY, DISTINCT, aggregates or set operations is not. `WITH CHECK OPTION` refuses changes that the view itself would not show.

### Procedures, functions, triggers

| | Procedure | Function | Trigger |
|---|---|---|---|
| Started by | CALL | Use in an expression | An **event** |
| Returns | OUT parameters | One value | Nothing |
| Use | Business steps | Calculation | Audit, complex rules |

```sql
CREATE TRIGGER log_raise AFTER UPDATE OF salary ON emp
FOR EACH ROW WHEN (NEW.salary > OLD.salary)
INSERT INTO audit VALUES (OLD.id, OLD.salary, NEW.salary);
```

(This is the standard form; products differ in detail.) Triggers can be BEFORE or AFTER, for each row or each statement. A **cursor** walks through a result one row at a time.

### SQL injection

**Start here.** If user text is glued into a command, the user can write part of the command.

```java
// Unsafe: name = "x' OR '1'='1" returns every row
"SELECT * FROM emp WHERE name = '" + name + "'"

// Safe: the text can only be a value
PreparedStatement p = con.prepareStatement("SELECT * FROM emp WHERE name = ?");
p.setString(1, name);
```

**Defence:** parameterised queries first; then input checks, least privilege and no detailed error messages.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. A table has 6 rows and column c has 2 NULLs. What do COUNT(*) and COUNT(c) give?
2. How many rows does UNION ALL of {1, 2, 2} and {2, 3} give, and UNION?
3. Can HAVING be used without GROUP BY?
4. R has 5 rows and S is empty. How many rows does R CROSS JOIN S have? And R LEFT JOIN S?

<details>
<summary>Show answers</summary>

1. **6 and 4**.
2. **5 and 3**.
3. **Yes**. The whole table is one group.
4. **0 and 5**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Count.* Column bonus holds 100, NULL, 300, NULL, 200. What do COUNT(\*) and AVG(bonus) give?

- (A) 3 and 120
- (B) 5 and 200
- (C) 3 and 200
- (D) 5 and 120

<details><summary>Show answer</summary>

**(B)** 5 and 200

COUNT(\*) counts rows. AVG leaves out NULLs: 600/3 = 200.

</details>

**Q2.** *WHERE or HAVING.* Which query lists departments with more than 10 workers?

- (A) `SELECT dept FROM emp HAVING dept > 10`
- (B) `SELECT dept FROM emp GROUP BY dept WHERE COUNT(*) > 10`
- (C) `SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > 10`
- (D) `SELECT dept FROM emp WHERE COUNT(*) > 10 GROUP BY dept`

<details><summary>Show answer</summary>

**(C)** `SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > 10`

WHERE tests single rows before grouping. HAVING tests groups.

</details>

**Q3.** *SQL families.* Match each command with its family.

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

**Q4.** *Removing things.* Match each command with its effect.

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

**Q5.** *UNION.* Which statements are true?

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

**Q6.** *Logical order.* In which order does SQL work out these parts of a query?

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

**Q7.** *Not equal to all.* Prices in shop S: 40, 55, 70. Which prices satisfy price > ALL (prices in S)?

- (A) Those above 40
- (B) None, because ALL needs equality
- (C) Those above 55
- (D) Only those above 70

<details><summary>Show answer</summary>

**(D)** Only those above 70

Larger than all means larger than the largest. > ANY would mean above 40.

</details>

**Q8.** *NULL.* Read the assertion and the reason, then choose.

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

**Q9.** *SQL injection.* Which is the most direct defence against SQL injection?

- (A) Adding an index to the login column
- (B) Parameterised queries
- (C) Hiding database error messages only
- (D) Encrypting the tables on disk

<details><summary>Show answer</summary>

**(B)** Parameters are treated as data and cannot become part of the command. The other steps do not stop the injected text from being run.

</details>

## Past papers

19 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 78 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 55 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 28 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 96, 97, 98, 99, 100 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 62 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 65 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 96, 97, 98, 99, 100 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 22 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 77, 79, 84 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q16: Space for varchar(20) 'Ram' and char(20) 'Sita'.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q11: Meaning of a correlated SQL query.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q16: What is a view?
- Q17: Which is an aggregate function?
- Q20: Which command changes fields of a record?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q61: Which join returns the rows that satisfy the condition?
- Q62: Query counting dearer books, condition "less than 7".
