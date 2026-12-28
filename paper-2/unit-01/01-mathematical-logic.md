# Mathematical logic

[Back to Unit 1](../01-discrete-structures-optimization.md)

**Syllabus covered:** propositional and predicate logic; propositional equivalences; normal forms; predicates and quantifiers; nested quantifiers; rules of inference.

## Propositions and connectives

**Start here.** A *proposition* is a sentence that is either true or false. "7 is prime" is one. "Close the door" and "x > 3" are not, because no truth value can be given yet.

| Name | Symbol | True when | In Java |
|---|---|---|---|
| Negation | ¬p | p is false | `!p` |
| Conjunction | p ∧ q | both are true | `p && q` |
| Disjunction | p ∨ q | at least one is true | `p \|\| q` |
| Exclusive or | p ⊕ q | exactly one is true | `p ^ q` |
| Implication | p → q | not (p true and q false) | `!p \|\| q` |
| Biconditional | p ↔ q | both have the same value | `p == q` |

**The implication is a promise.** "If you pass, I will give you a book." The promise is broken only if you pass and get no book. If you fail, it is not broken, so p → q is true whenever p is false.

| p | q | p → q | q → p (converse) | ¬p → ¬q (inverse) | ¬q → ¬p (contrapositive) |
|---|---|---|---|---|---|
| T | T | T | T | T | T |
| T | F | **F** | T | T | **F** |
| F | T | T | F | F | T |
| F | F | T | T | T | T |

An implication always equals its **contrapositive**. The converse equals the inverse.

**English to logic**

| Phrase | Form |
|---|---|
| p only if q | p → q |
| p is sufficient for q | p → q |
| p is necessary for q | q → p |
| p unless q | ¬q → p, the same as p ∨ q |

## Equivalences

- **Tautology:** always true, as p ∨ ¬p. **Contradiction:** always false, as p ∧ ¬p. **Contingency:** sometimes true.
- Two formulas are *equivalent* (≡) if they agree in every row of the truth table.

| Law | Form |
|---|---|
| De Morgan | ¬(p ∧ q) ≡ ¬p ∨ ¬q; ¬(p ∨ q) ≡ ¬p ∧ ¬q |
| Distributive | p ∨ (q ∧ r) ≡ (p ∨ q) ∧ (p ∨ r) |
| Absorption | p ∨ (p ∧ q) ≡ p |
| Implication | p → q ≡ ¬p ∨ q |
| Negated implication | ¬(p → q) ≡ p ∧ ¬q |
| Exportation | (p ∧ q) → r ≡ p → (q → r) |

**Worked example.** Show that (p ∧ q) → p is a tautology. It is ¬(p ∧ q) ∨ p ≡ ¬p ∨ ¬q ∨ p ≡ T ∨ ¬q ≡ **T**.

**Counting.** With n variables there are 2ⁿ rows, so there are 2^(2ⁿ) different truth functions. For n = 2 there are 16.

**Functionally complete sets** can express every formula: {¬, ∧}, {¬, ∨}, {NAND}, {NOR}. The set {∧, ∨} cannot, because it can never turn all-true inputs into false.

## Normal forms

**Start here.** A normal form is a standard shape. It lets two formulas be compared, or a program process them.

| Form | Shape | Example |
|---|---|---|
| DNF | OR of ANDs | (p ∧ q) ∨ ¬r |
| CNF | AND of ORs | (p ∨ q) ∧ ¬r |
| Principal DNF | OR of *minterms*, one for each **true** row | Unique up to order |
| Principal CNF | AND of *maxterms*, one for each **false** row | Unique up to order |

```mermaid
flowchart LR
  A["Remove → and ↔"] --> B["Push ¬ inwards with De Morgan"]
  B --> C["Distribute ∨ over ∧"]
  C --> D[CNF]
```

**Worked example: PDNF and PCNF of p → q.** The true rows are TT, FT and FF. The false row is TF.

- PDNF: (p ∧ q) ∨ (¬p ∧ q) ∨ (¬p ∧ ¬q).
- PCNF: ¬p ∨ q. In a maxterm the variable is negated if it is **true** in the false row.

Minterms + maxterms = 2ⁿ. Here 3 + 1 = 4.

## Predicates and quantifiers

**Start here.** "x > 3" becomes a proposition once x is known. Call it the *predicate* P(x). A quantifier says for how many x it holds.

| | Meaning | False when | Like a loop |
|---|---|---|---|
| ∀x P(x) | True for every x | There is one counterexample | `allMatch` |
| ∃x P(x) | True for at least one x | P fails for every x | `anyMatch` |
| ∃!x P(x) | True for exactly one x | None or many | count is 1 |

**The domain matters.** ∀x (x² ≥ x) is true for integers and false for real numbers (take 0.5). On an **empty** domain ∀ is true and ∃ is false.

**Negation:** ¬∀x P(x) ≡ ∃x ¬P(x), and ¬∃x P(x) ≡ ∀x ¬P(x).

**Translation: the most common trap**

| Sentence | Correct | Wrong |
|---|---|---|
| All students study | ∀x (S(x) → T(x)) | ∀x (S(x) ∧ T(x)): says everything is a student |
| Some student studies | ∃x (S(x) ∧ T(x)) | ∃x (S(x) → T(x)): true if anything is not a student |

**Distribution.** ∀ distributes over ∧ and ∃ over ∨. The other two hold in one direction only:

- ∀x P(x) ∨ ∀x Q(x) **implies** ∀x (P(x) ∨ Q(x)).
- ∃x (P(x) ∧ Q(x)) **implies** ∃x P(x) ∧ ∃x Q(x).

## Nested quantifiers

Read from left to right. The later variable may **depend** on the earlier one.

Let L(x, y) mean "x likes y".

| Formula | Meaning |
|---|---|
| ∀x ∃y L(x, y) | Everyone likes someone, perhaps a different person |
| ∃y ∀x L(x, y) | There is one person whom everyone likes |
| ∀x ∀y L(x, y) | Everyone likes everyone |

```mermaid
flowchart LR
  A["∃y ∀x P"] -->|implies| B["∀x ∃y P"]
  B -.->|does not imply| A
```

**Worked example.** Over the integers, ∀x ∃y (x + y = 0) is true with y = −x. But ∃y ∀x (x + y = 0) is false, since no single y works for all x.

**Negate a nested formula:** flip each quantifier and negate the inside. ¬∀x ∃y P(x, y) ≡ ∃x ∀y ¬P(x, y).

## Rules of inference

**Start here.** An argument is *valid* if true premises force a true conclusion.

| Rule | From | Get |
|---|---|---|
| Modus ponens | p, p → q | q |
| Modus tollens | ¬q, p → q | ¬p |
| Hypothetical syllogism | p → q, q → r | p → r |
| Disjunctive syllogism | p ∨ q, ¬p | q |
| Resolution | p ∨ q, ¬p ∨ r | q ∨ r |
| Universal instantiation | ∀x P(x) | P(c) for any c |
| Existential instantiation | ∃x P(x) | P(c) for some **new** c |

**Fallacies:** from p → q and q, concluding p (*affirming the consequent*). From p → q and ¬p, concluding ¬q (*denying the antecedent*).

**Worked example.** (1) If it rains, the match stops. (2) If the match stops, fans leave. (3) Fans did not leave. From 1 and 2: rain → leave. With 3 by modus tollens: **it did not rain**.

## Expert note

- **Resolution refutation:** to prove a conclusion, add its negation, convert everything to CNF and resolve until the empty clause appears. This is the basis of Prolog.
- **Skolemisation:** ∃ is replaced by a constant, or by a function of the earlier ∀ variables. ∀x ∃y P(x, y) becomes P(x, f(x)).
- SAT for CNF is NP-complete, but 2-SAT and Horn-SAT are solvable in polynomial time. Validity in first-order logic is only *semi-decidable*.

## Check yourself

1. Write the contrapositive of "If n is even, n² is even."
2. How many minterms does p ∨ q ∨ r have in its PDNF?
3. Negate ∀x (P(x) → Q(x)).
4. Is ((p → q) ∧ q) → p a tautology?

<details>
<summary>Show answers</summary>

1. If n² is odd, n is odd.
2. **7**. Only the row FFF is false.
3. **∃x (P(x) ∧ ¬Q(x))**.
4. **No**. It fails for p false and q true. This is affirming the consequent.

</details>
