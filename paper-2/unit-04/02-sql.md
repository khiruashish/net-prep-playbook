# SQL

[Back to Unit 4](../04-database-management-systems.md)

**Syllabus covered:** data definition and data types; constraints; queries; insert, delete and update; views; stored procedures and functions; triggers; SQL injection.

You already use SQL at work, so this page moves quickly to the points that exams test.

## Command groups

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

## The order in which a query runs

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

## Joins

| Join of EMP and DEPT | Rows | Why |
|---|---|---|
| INNER | 3 | John has no department |
| LEFT | 4 | John kept with NULLs |
| RIGHT | 4 | HR kept with NULLs |
| FULL | 5 | Both kept |
| CROSS | 12 | 4 × 3 |

A **self join** joins a table with itself, for example an employee with the manager.

## NULL and three-valued logic

**Start here.** NULL means "unknown". Is an unknown salary greater than 50? Also unknown.

- `NULL = NULL` is UNKNOWN, not TRUE. Use `IS NULL`.
- WHERE keeps only rows that are TRUE.
- TRUE OR UNKNOWN = TRUE. FALSE AND UNKNOWN = FALSE. The other mixes are UNKNOWN.
- `COUNT(*)` counts rows: 4. `COUNT(dept)` skips NULL: **3**. AVG and SUM skip NULL too.

**The NOT IN trap.** `SELECT title FROM dept WHERE id NOT IN (SELECT dept FROM emp)` returns **no rows**, since the list contains NULL. `NOT EXISTS` correctly gives HR.

## Grouping

```sql
SELECT dept, AVG(salary) FROM emp
WHERE salary >= 50 GROUP BY dept HAVING COUNT(*) >= 2;
```

WHERE leaves Asha, Ravi, Meena. The groups are 10 (two rows) and 20 (one row). HAVING keeps **dept 10, average 60**. NULLs form one group of their own in GROUP BY.

## Subqueries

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

## Changing data

| | DELETE | TRUNCATE | DROP |
|---|---|---|---|
| Removes | Chosen rows | All rows | Rows and table |
| WHERE | Yes | No | No |
| Fires row triggers | Yes | Usually no | No |

## Views

A view is a **stored query**; it holds no data. It hides columns, simplifies queries and gives logical independence. A *materialised* view does store its result and must be refreshed.

A simple view of one table is updatable. One with GROUP BY, DISTINCT, aggregates or set operations is not. `WITH CHECK OPTION` refuses changes that the view itself would not show.

## Procedures, functions, triggers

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

## SQL injection

**Start here.** If user text is glued into a command, the user can write part of the command.

```java
// Unsafe: name = "x' OR '1'='1" returns every row
"SELECT * FROM emp WHERE name = '" + name + "'"

// Safe: the text can only be a value
PreparedStatement p = con.prepareStatement("SELECT * FROM emp WHERE name = ?");
p.setString(1, name);
```

**Defence:** parameterised queries first; then input checks, least privilege and no detailed error messages.

## Check yourself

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
