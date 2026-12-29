# Practice: SQL

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-04/03-sql.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Count.* Column bonus holds 100, NULL, 300, NULL, 200. What do COUNT(\*) and AVG(bonus) give?

- (A) 5 and 120
- (B) 3 and 200
- (C) 3 and 120
- (D) 5 and 200

<details><summary>Show answer</summary>

**(D)** 5 and 200

COUNT(\*) counts rows. AVG leaves out NULLs: 600/3 = 200.

</details>

**Q2.** *WHERE or HAVING.* Which query lists departments with more than 10 workers?

- (A) `SELECT dept FROM emp GROUP BY dept WHERE COUNT(*) > 10`
- (B) `SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > 10`
- (C) `SELECT dept FROM emp WHERE COUNT(*) > 10 GROUP BY dept`
- (D) `SELECT dept FROM emp HAVING dept > 10`

<details><summary>Show answer</summary>

**(B)** `SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > 10`

WHERE tests single rows before grouping. HAVING tests groups.

</details>

**Q3.** *SQL families.* Match each command with its family.

| | List I | | List II |
|---|---|---|---|
| **A** | CREATE | **I** | TCL |
| **B** | INSERT | **II** | DCL |
| **C** | GRANT | **III** | DDL |
| **D** | COMMIT | **IV** | DML |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-IV, B-I, C-II, D-III
- (C) A-III, B-I, C-IV, D-II
- (D) A-IV, B-III, C-II, D-I

<details><summary>Show answer</summary>

**(A)** A-III, B-IV, C-II, D-I

DDL shapes tables, DML handles rows, DCL gives rights, TCL handles transactions.

</details>

**Q4.** *Removing things.* Match each command with its effect.

| | List I | | List II |
|---|---|---|---|
| **A** | DELETE | **I** | Removes one column |
| **B** | TRUNCATE | **II** | Removes all rows, keeps the table |
| **C** | DROP | **III** | Removes the table itself |
| **D** | ALTER … DROP COLUMN | **IV** | Removes chosen rows |

Options:

- (A) A-II, B-IV, C-III, D-I
- (B) A-IV, B-III, C-I, D-II
- (C) A-I, B-II, C-III, D-IV
- (D) A-IV, B-II, C-III, D-I

<details><summary>Show answer</summary>

**(D)** A-IV, B-II, C-III, D-I

Only DELETE takes a WHERE part.

</details>

**Q5.** *UNION.* Which statements are true?

- **A.** UNION removes repeated rows
- **B.** UNION ALL keeps repeated rows
- **C.** The two queries may have different numbers of columns
- **D.** INTERSECT keeps rows found in both results

Options:

- (A) B, C and D only
- (B) A, B and C only
- (C) A, B and D only
- (D) A and D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

Both queries must have the same number of columns with matching types.

</details>

**Q6.** *Logical order.* In which order does SQL work out these parts of a query?

- **A.** WHERE
- **B.** FROM
- **C.** SELECT
- **D.** GROUP BY
- **E.** HAVING

Options:

- (A) D, A, E, B, C
- (B) B, A, D, E, C
- (C) C, A, B, D, E
- (D) A, E, D, B, C

<details><summary>Show answer</summary>

**(B)** B, A, D, E, C

SELECT is written first but worked out late. ORDER BY comes after it.

</details>

**Q7.** *Not equal to all.* Prices in shop S: 40, 55, 70. Which prices satisfy price > ALL (prices in S)?

- (A) Only those above 70
- (B) Those above 55
- (C) Those above 40
- (D) None, because ALL needs equality

<details><summary>Show answer</summary>

**(A)** Only those above 70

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

---

[Next set: Memory hierarchy](02-memory-hierarchy.md)
