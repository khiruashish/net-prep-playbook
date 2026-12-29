# SQL

[Back to Unit 4 lessons](../unit-04.md) · [Detailed notes for this unit](../../paper-2/04-database-management-systems.md)

*The language for asking a database questions: create, insert, select, join, views, triggers, injection*

**In this lesson:** the basics; Data types and constraints; Queries on a sample table; Joins; Subqueries: IN, EXISTS, ANY, ALL; Views, procedures, functions and triggers; SQL injection and how to stop it; Storage, aggregates and nested queries; Query language facts; Changing tables, comparing with ALL, and "every".

**Exam weight:** 26 questions in 13 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

**SQL** is the language for talking to a relational database. It reads almost like English.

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q84; [December 2019](../../previous-papers/sessions/december-2019.md) Q22; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q99; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q28; [December 2024](../../previous-papers/sessions/december-2024.md) Q55.

## Data types and constraints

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

## Queries on a sample table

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

## Joins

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

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q97; [November 2021](../../previous-papers/sessions/november-2021.md) Q65; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q98.

## Subqueries: IN, EXISTS, ANY, ALL

```sql
-- second highest salary
SELECT MAX(salary) FROM Emp
WHERE salary < (SELECT MAX(salary) FROM Emp);
```

**IN:** equals any value in the list. **> ANY:** more than at least one. **> ALL:** more than every one. **EXISTS:** true if the inner query returns any row.

A **correlated** subquery uses a value from the outer row, so it is worked out again for each row.

**Trap:** NOT IN with a list that contains NULL returns no rows.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q96.

## Views, procedures, functions and triggers

```sql
CREATE VIEW HR_Staff AS SELECT id, name FROM Emp WHERE dept = 'HR';

CREATE TRIGGER no_cut BEFORE UPDATE ON Emp FOR EACH ROW
WHEN (NEW.salary < OLD.salary)
  -- raise an error here
```

A **view** stores the question, not the data. You can usually update a view made from one table without grouping. A **stored procedure** is a saved program run with CALL. A **function** returns a value and can be used inside SELECT. A **trigger** runs by itself. The exact trigger syntax differs between products.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q62.

## SQL injection and how to stop it

A careless program joins the user's text into the query. If someone types text that contains SQL, the database runs it. A safe program sends the text separately, so that it is always treated as data:

```java
PreparedStatement ps = con.prepareStatement("SELECT * FROM users WHERE name = ?");
ps.setString(1, userInput);
```

Also check the input, give the program only the permissions it needs, and do not show raw database errors.

## Storage, aggregates and nested queries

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

## Query language facts

- **HAVING** filters groups; **GROUP BY** makes them.
- UNION, INTERSECT and EXCEPT (MINUS) remove duplicates; **UNION ALL** keeps them.
- An ordinary subquery: the **innermost** runs first. A correlated one runs again for every outer row.
- **Expressive power:** relational algebra, safe tuple calculus and safe domain calculus are **equal**. SQL is stronger, because it can count, add and repeat (recursive queries).

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q78; [June 2026](../../previous-papers/sessions/june-2026.md) Q85.

## Changing tables, comparing with ALL, and "every"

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q77, Q79; [November 2020](../../previous-papers/sessions/november-2020.md) Q98, Q99, Q100; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q96, Q97, Q100; [June 2025](../../previous-papers/sessions/june-2025.md) Q17.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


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

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/04-sql.md), in the style of the exam.

---

[Previous: Data modelling](../unit-04/02-data-modelling.md) · [Next: Normalisation](../unit-04/04-normalisation.md)
