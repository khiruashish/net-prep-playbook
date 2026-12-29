# SQL

[Back to Unit 4 lessons](../unit-04.md) · [Detailed notes for this unit](../../paper-2/04-database-management-systems.md)

*The language for asking a database questions: create, insert, select, join, views, triggers, injection*

**In this lesson:** the basics; Data types and constraints; Queries on a sample table; Joins; Subqueries: IN, EXISTS, ANY, ALL; Views, procedures, functions and triggers; SQL injection and how to stop it.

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

## Subqueries: IN, EXISTS, ANY, ALL

```sql
-- second highest salary
SELECT MAX(salary) FROM Emp
WHERE salary < (SELECT MAX(salary) FROM Emp);
```

**IN:** equals any value in the list. **> ANY:** more than at least one. **> ALL:** more than every one. **EXISTS:** true if the inner query returns any row.

A **correlated** subquery uses a value from the outer row, so it is worked out again for each row.

**Trap:** NOT IN with a list that contains NULL returns no rows.

## Views, procedures, functions and triggers

```sql
CREATE VIEW HR_Staff AS SELECT id, name FROM Emp WHERE dept = 'HR';

CREATE TRIGGER no_cut BEFORE UPDATE ON Emp FOR EACH ROW
WHEN (NEW.salary < OLD.salary)
  -- raise an error here
```

A **view** stores the question, not the data. You can usually update a view made from one table without grouping. A **stored procedure** is a saved program run with CALL. A **function** returns a value and can be used inside SELECT. A **trigger** runs by itself. The exact trigger syntax differs between products.

## SQL injection and how to stop it

A careless program joins the user's text into the query. If someone types text that contains SQL, the database runs it. A safe program sends the text separately, so that it is always treated as data:

```java
PreparedStatement ps = con.prepareStatement("SELECT * FROM users WHERE name = ?");
ps.setString(1, userInput);
```

Also check the input, give the program only the permissions it needs, and do not show raw database errors.

---

[Previous: Data modelling](../unit-04/02-data-modelling.md) · [Next: Normalisation](../unit-04/04-normalisation.md)
