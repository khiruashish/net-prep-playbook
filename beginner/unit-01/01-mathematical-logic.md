# Mathematical logic

[Back to Unit 1 lessons](../unit-01.md) · [Detailed notes for this unit](../../paper-2/01-discrete-structures-optimization.md)

*Rules for deciding if a statement is true: propositions, quantifiers (“for all”, “there exists”), normal forms, inference*

**In this lesson:** the basics; Truth tables step by step; Propositional equivalences; Normal forms: CNF, DNF, PCNF and PDNF; Predicates and nested quantifiers; Rules of inference; Every law of logic, with names; Axiom, conjecture, theorem and similar words; Constructive dilemma and quantifier rules; Spotting tautologies quickly; True or false over the integers; Counting models, and the opposite of "some".

**Exam weight:** 43 questions in 19 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

A **proposition** is a sentence that is either true or false. "Delhi is in India" is one. "Close the door" is not. Logic joins propositions with small words and tells us when the whole is true.

- **NOT p (¬p):** the opposite of p.
- **p AND q (p ∧ q):** true only when both are true.
- **p OR q (p ∨ q):** true when at least one is true.
- **p → q (if p then q):** false in only one case: p is true but q is false. Think of a promise: "If it rains, I will bring an umbrella" is broken only if it rains and you bring none.
- **p ↔ q:** true when both match.

A **tautology** is always true (p ∨ ¬p). A **contradiction** is always false (p ∧ ¬p). A **predicate** has a blank to fill, like "x is even". **∀x** means "for every x" and **∃x** means "there is at least one x".

**Normal forms** are standard shapes. **CNF** is ORs joined by AND. **DNF** is ANDs joined by OR.

**Rules of inference:** Modus ponens: from p and p → q, get q. Modus tollens: from ¬q and p → q, get ¬p.

**Worked example.** Rewrite "not everyone passed". ¬∀x Pass(x) becomes ∃x ¬Pass(x): at least one person did not pass. When NOT moves inside, ∀ becomes ∃, and ∃ becomes ∀.

**Exam tip.** p → q equals ¬p ∨ q. It also equals its contrapositive ¬q → ¬p, but not its converse q → p.

**Quick check.** If p is false, is p → q true or false?

<details>
<summary>Show the answer</summary>

True. The promise was never tested, so it was never broken.

</details>

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q1; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q24.

## Truth tables step by step

A truth table tries every possible case. With 2 statements there are 4 rows; with 3 there are 8. Fill the simple columns first, then the bigger parts.

| p | q | ¬p | p ∧ q | p ∨ q | p → q | p ↔ q |
|---|---|---|---|---|---|---|
| T | T | F | T | T | T | T |
| T | F | F | F | T | F | F |
| F | T | T | F | T | T | F |
| F | F | T | F | F | T | T |

Two statements are **equivalent** if their columns match in every row.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q3.

## Propositional equivalences

These are "same meaning" rules. They let you simplify without a table.

| Law | Rule |
|---|---|
| Implication | p → q ≡ ¬p ∨ q |
| Contrapositive | p → q ≡ ¬q → ¬p |
| De Morgan | ¬(p ∧ q) ≡ ¬p ∨ ¬q |
| De Morgan | ¬(p ∨ q) ≡ ¬p ∧ ¬q |
| Distributive | p ∧ (q ∨ r) ≡ (p ∧ q) ∨ (p ∧ r) |
| Absorption | p ∨ (p ∧ q) ≡ p |
| Double negation | ¬¬p ≡ p |

**Worked example.** Negate "If it rains, I stay home". ¬(p → q) ≡ ¬(¬p ∨ q) ≡ p ∧ ¬q. In words: "It rains and I do not stay home."

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q2; [June 2019](../../previous-papers/sessions/june-2019.md) Q8; [November 2020](../../previous-papers/sessions/november-2020.md) Q3; [November 2021](../../previous-papers/sessions/november-2021.md) Q21; [September 2022](../../previous-papers/sessions/september-2022.md) Q11; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q1; [December 2024](../../previous-papers/sessions/december-2024.md) Q14; [June 2025](../../previous-papers/sessions/june-2025.md) Q28, Q34; [June 2026](../../previous-papers/sessions/june-2026.md) Q54.

## Normal forms: CNF, DNF, PCNF and PDNF

Exams often ask you to change a formula into a standard shape.

1. Replace → and ↔ using ¬, ∧ and ∨.
2. Push ¬ inside with De Morgan.
3. Use the distributive law to get the shape you need.

- **DNF:** ORs of AND groups. **PDNF** (principal DNF) uses full groups with every letter: one group for each T row.
- **CNF:** ANDs of OR groups. **PCNF** has one full group for each F row.

**Worked example.** p → q is T in rows TT, FT, FF. PDNF = (p ∧ q) ∨ (¬p ∧ q) ∨ (¬p ∧ ¬q). It is F only in row TF, so PCNF = (¬p ∨ q).

**Remember:** number of PDNF groups + number of PCNF groups = 2ⁿ. Here 3 + 1 = 4.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q6; [November 2020](../../previous-papers/sessions/november-2020.md) Q38.

## Predicates and nested quantifiers

A predicate becomes a proposition when you fill the blank or add a quantifier. A **nested** quantifier has one inside another, and the order matters.

Let L(x, y) mean "x likes y".

- ∀x ∃y L(x, y): everyone likes somebody. The somebody may be different for each person.
- ∃y ∀x L(x, y): there is one person whom everyone likes. This is much stronger.

The second always implies the first, but not the other way round.

**English to logic:** "All students are honest" is ∀x (S(x) → H(x)). "Some student is honest" is ∃x (S(x) ∧ H(x)). Use → with ∀, and ∧ with ∃.

**Worked example.** Negate ∀x ∃y (x &lt; y). Flip each quantifier, then the statement: ∃x ∀y (x ≥ y).

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q1; [December 2023](../../previous-papers/sessions/december-2023.md) Q41, Q56; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q61, Q87.

## Rules of inference

These are safe steps from known facts to a new one.

| Rule | From | Get |
|---|---|---|
| Modus ponens | p, p → q | q |
| Modus tollens | ¬q, p → q | ¬p |
| Hypothetical syllogism | p → q, q → r | p → r |
| Disjunctive syllogism | p ∨ q, ¬p | q |
| Addition | p | p ∨ q |
| Simplification | p ∧ q | p |
| Resolution | p ∨ q, ¬p ∨ r | q ∨ r |

**Two false friends.** From p → q and q, you cannot get p (**affirming the conclusion**). From p → q and ¬p, you cannot get ¬q (**denying the hypothesis**). The road can be wet without rain.

**Worked example.** "If I study, I pass. If I pass, I celebrate. I did not celebrate." From the first two: study → celebrate. With "not celebrate", modus tollens gives: I did not study.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q95.

## Every law of logic, with names

| Law | ∧ form | ∨ form |
|---|---|---|
| Commutative | p ∧ q ≡ q ∧ p | p ∨ q ≡ q ∨ p |
| Associative | (p ∧ q) ∧ r ≡ p ∧ (q ∧ r) | (p ∨ q) ∨ r ≡ p ∨ (q ∨ r) |
| Distributive | p ∧ (q ∨ r) ≡ (p ∧ q) ∨ (p ∧ r) | p ∨ (q ∧ r) ≡ (p ∨ q) ∧ (p ∨ r) |
| Identity | p ∧ T ≡ p | p ∨ F ≡ p |
| Domination | p ∧ F ≡ F | p ∨ T ≡ T |
| Idempotent | p ∧ p ≡ p | p ∨ p ≡ p |
| Negation | p ∧ ¬p ≡ F | p ∨ ¬p ≡ T |
| Absorption | p ∧ (p ∨ q) ≡ p | p ∨ (p ∧ q) ≡ p |
| De Morgan | ¬(p ∧ q) ≡ ¬p ∨ ¬q | ¬(p ∨ q) ≡ ¬p ∧ ¬q |

**For arrows:**

- **Exportation:** (p ∧ q) → r ≡ p → (q → r)
- **Biconditional:** p ↔ q ≡ (p → q) ∧ (q → p) ≡ (p ∧ q) ∨ (¬p ∧ ¬q)
- **Its negation:** ¬(p ↔ q) ≡ p ↔ ¬q ≡ p ⊕ q
- → is **not** commutative and **not** associative.

**Worked example.** Simplify (r ∨ q) ∧ (p ∨ ¬q). Distribute: (r ∧ p) ∨ (r ∧ ¬q) ∨ (q ∧ p) ∨ (q ∧ ¬q). The last is F and the first is extra (consensus). Result: **(p ∧ q) ∨ (r ∧ ¬q)**.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q60; [November 2017](../../previous-papers/november-2017-paper-2.md) Q8; [September 2022](../../previous-papers/sessions/september-2022.md) Q71; [December 2023](../../previous-papers/sessions/december-2023.md) Q72; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q47; [June 2026](../../previous-papers/sessions/june-2026.md) Q138.

## Axiom, conjecture, theorem and similar words

| Word | Meaning |
|---|---|
| Axiom | Accepted as true without proof |
| Theorem | Proved from axioms and earlier results |
| Lemma | A small helper theorem |
| Corollary | Follows at once from a theorem |
| Conjecture | Believed but not yet proved |
| Contradiction (absurd) | Can never be true |
| Contingency | True in some rows, false in others |
| Ambiguous | Has more than one meaning |
| Satisfiable | True in at least one row |
| Valid | True in every row |

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q2.

## Constructive dilemma and quantifier rules

**Constructive dilemma:** from (p → q) ∧ (r → s) and p ∨ r, get q ∨ s. **Destructive dilemma:** from the same rules and ¬q ∨ ¬s, get ¬p ∨ ¬r.

| Rule | From | Get |
|---|---|---|
| Universal instantiation | ∀x P(x) | P(c) for any c |
| Universal generalisation | P(c) for an arbitrary c | ∀x P(x) |
| Existential instantiation | ∃x P(x) | P(k), where k is a **new** name |
| Existential generalisation | P(c) for some c | ∃x P(x) |

The new name matters: "someone is as tall as Everest" does not let you say it is Ravi. **Uniqueness:** ∃!x P(x) means exactly one.

**Negation:** ¬∃x P(x) ≡ ∀x ¬P(x), and ¬∀x P(x) ≡ ∃x ¬P(x).

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q6; [November 2017](../../previous-papers/november-2017-paper-2.md) Q9; [July 2018](../../previous-papers/july-2018-paper-2.md) Q79, Q85; [December 2019](../../previous-papers/sessions/december-2019.md) Q59; [November 2020](../../previous-papers/sessions/november-2020.md) Q40.

## Spotting tautologies quickly

To test an "if … then" formula, try to make the left side true and the right side false. If that is impossible, it is a **tautology**.

**Worked example.** [p ∧ (p → q)] → q. Left side true needs p = T and q = T. Then the right side is true. So it is a tautology (modus ponens).

**Worked example.** ¬(p → q) → q. The left side is true when p = T, q = F. The right side q is then false. **Not** a tautology.

**Useful pairs:**

- p → (q ∨ r) ≡ (p → q) ∨ (p → r)
- p → (q ∧ r) ≡ (p → q) ∧ (p → r)
- (p → r) ∧ (q → r) ≡ (p ∨ q) → r
- p → (q → p) is always true.

**PCNF** (principal conjunctive normal form) uses one full OR group for each F row.

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q46; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q56; [June 2026](../../previous-papers/sessions/june-2026.md) Q54.

## True or false over the integers

Read ∀x ∃y as a game: someone gives you x and you must find y.

**Worked example.** ∀x ∃y (x + y = 0). For any x choose y = −x: **true**.

**Worked example.** ∃y ∀x (x + y = 0). One y for every x: **false**.

**Worked example.** ∃x ∃y (x² + y² = 10). x = 1, y = 3: **true**.

**Worked example.** ∃x ∃y (x + y = 5 ∧ x − y = 2). Adding gives 2x = 7, not a whole number: **false**.

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q42, Q57; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q55; [June 2026](../../previous-papers/sessions/june-2026.md) Q57.

## Counting models, and the opposite of "some"

A **model** is one choice of true or false for every letter that makes the formula true. With n letters there are 2ⁿ choices.

**Worked example.** ¬A ∨ ¬B ∨ ¬C is false only when all three are true. So it has 8 − 1 = **7** models.

**Opposites of everyday sentences:**

| Sentence | Its opposite |
|---|---|
| All birds fly | Some bird does not fly |
| Some birds fly | No bird flies |
| No bird flies | Some bird flies |

**Who tells the truth?** Try each person as the guilty one and count the true statements. Example: Ravi says "Sita did it". Sita says "I did not". Exactly one of them speaks the truth, whoever did it, so this alone cannot find the guilty one. You need one more statement.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q98; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q1, Q86.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q2: Match absurd, ambiguous, axiom, conjecture.
- Q6: (P→Q) ∧ (R→S), P ∨ R.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q55: Modus ponens and modus tollens.
- Q60: Equivalent of (R ∨ Q) ∧ (P ∨ ¬Q).

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q8: Equivalent of ¬(P ↔ Q).
- Q9: Negation of ∃x H(x).

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q79: Existential instantiation of ∃x AsHighAs(x, Everest).
- Q85: Equivalent of ¬∃x Q(x).

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/01-mathematical-logic.md), in the style of the exam.

---

[Next: Sets and relations](../unit-01/02-sets-and-relations.md)
