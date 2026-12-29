# Mathematical logic

[Back to Unit 1 lessons](../unit-01.md) · [Detailed notes for this unit](../../paper-2/01-discrete-structures-optimization.md)

*Rules for deciding if a statement is true: propositions, quantifiers (“for all”, “there exists”), normal forms, inference*

**In this lesson:** the basics; Truth tables step by step; Propositional equivalences; Normal forms: CNF, DNF, PCNF and PDNF; Predicates and nested quantifiers; Rules of inference.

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

## Truth tables step by step

A truth table tries every possible case. With 2 statements there are 4 rows; with 3 there are 8. Fill the simple columns first, then the bigger parts.

| p | q | ¬p | p ∧ q | p ∨ q | p → q | p ↔ q |
|---|---|---|---|---|---|---|
| T | T | F | T | T | T | T |
| T | F | F | F | T | F | F |
| F | T | T | F | T | T | F |
| F | F | T | F | F | T | T |

Two statements are **equivalent** if their columns match in every row.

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

## Normal forms: CNF, DNF, PCNF and PDNF

Exams often ask you to change a formula into a standard shape.

1. Replace → and ↔ using ¬, ∧ and ∨.
2. Push ¬ inside with De Morgan.
3. Use the distributive law to get the shape you need.

- **DNF:** ORs of AND groups. **PDNF** (principal DNF) uses full groups with every letter: one group for each T row.
- **CNF:** ANDs of OR groups. **PCNF** has one full group for each F row.

**Worked example.** p → q is T in rows TT, FT, FF. PDNF = (p ∧ q) ∨ (¬p ∧ q) ∨ (¬p ∧ ¬q). It is F only in row TF, so PCNF = (¬p ∨ q).

**Remember:** number of PDNF groups + number of PCNF groups = 2ⁿ. Here 3 + 1 = 4.

## Predicates and nested quantifiers

A predicate becomes a proposition when you fill the blank or add a quantifier. A **nested** quantifier has one inside another, and the order matters.

Let L(x, y) mean "x likes y".

- ∀x ∃y L(x, y): everyone likes somebody. The somebody may be different for each person.
- ∃y ∀x L(x, y): there is one person whom everyone likes. This is much stronger.

The second always implies the first, but not the other way round.

**English to logic:** "All students are honest" is ∀x (S(x) → H(x)). "Some student is honest" is ∃x (S(x) ∧ H(x)). Use → with ∀, and ∧ with ∃.

**Worked example.** Negate ∀x ∃y (x &lt; y). Flip each quantifier, then the statement: ∃x ∀y (x ≥ y).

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

---

[Next: Sets and relations](../unit-01/02-sets-and-relations.md)
