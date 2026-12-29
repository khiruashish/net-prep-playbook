# Syntax analysis

[Back to Unit 8](../08-theory-of-computation-compilers.md)

**Syllabus covered:** associativity; precedence; grammar transformations; top-down parsing; recursive descent; LL(1); bottom-up parsing; LR; LALR(1).

## The job of a parser

**Start here.** The lexer gives words. The parser checks the *sentence* and builds its tree, as you do when you split a sentence into subject, verb and object.

```mermaid
flowchart TD
  P[Parsers] --> T[Top-down: from the start symbol]
  P --> B[Bottom-up: from the tokens]
  T --> T1[Recursive descent]
  T --> T2["LL(1)"]
  B --> B1[Operator precedence]
  B --> B2["LR: LR(0), SLR, LALR, CLR"]
```

## Prepare the grammar

**Precedence:** operators lower in the grammar bind more strongly. **Associativity:** left recursion gives left, right recursion gives right.

**Remove left recursion** (top-down parsers would loop for ever):

> A → Aα | β becomes A → βA′, A′ → αA′ | ε

**Left factoring** (when two rules begin alike):

> A → αβ | αγ becomes A → αA′, A′ → β | γ

**Worked example.** E → E + T | T; T → T * F | F; F → (E) | id becomes

```text
E  -> T E'
E' -> + T E' | ε
T  -> F T'
T' -> * F T' | ε
F  -> ( E ) | id
```

## FIRST and FOLLOW

- **FIRST(X):** terminals that can *begin* a string from X (and ε if X can vanish).
- **FOLLOW(A):** terminals that can stand *just after* A. The start symbol has $.

**Rules for FOLLOW.** In A → αBβ: add FIRST(β) without ε to FOLLOW(B). If β can vanish or is absent: add FOLLOW(A) to FOLLOW(B).

| | FIRST | FOLLOW |
|---|---|---|
| E | ( id | ) $ |
| E′ | + ε | ) $ |
| T | ( id | + ) $ |
| T′ | * ε | + ) $ |
| F | ( id | * + ) $ |

FOLLOW never contains ε.

## LL(1)

**L**eft to right, **L**eftmost derivation, **1** symbol of look-ahead.

**Table:** for A → α, put the rule in the cells of FIRST(α). If α can become ε, also in the cells of FOLLOW(A).

| | id | + | * | ( | ) | $ |
|---|---|---|---|---|---|---|
| E | TE′ | | | TE′ | | |
| E′ | | +TE′ | | | ε | ε |
| T | FT′ | | | FT′ | | |
| T′ | | ε | *FT′ | | ε | ε |
| F | id | | | (E) | | |

One rule at most in each cell means that the grammar **is LL(1)**.

**Quick test for A → α | β:** FIRST(α) and FIRST(β) have nothing in common; and if one can vanish, FIRST of the other and FOLLOW(A) have nothing in common.

**Not LL(1):** left-recursive, ambiguous, or not left-factored grammars.

**Recursive descent:** one function for each variable. *Predictive* = without going back.

## Bottom-up parsing

**Start here.** Read tokens and push them (*shift*). When the top of the stack looks like the right side of a rule, replace it by the left side (*reduce*). That right side is the **handle**. It is a *rightmost derivation in reverse*.

id + id * id with the expression grammar:

| Stack | Input | Action |
|---|---|---|
| $ | id + id * id $ | shift |
| $ id | + id * id $ | reduce to F, T, E |
| $ E | + id * id $ | shift, shift |
| $ E + id | * id $ | reduce to F, T |
| $ E + T | * id $ | **shift**: * binds more strongly |
| $ E + T * id | $ | shifted twice; reduce to F |
| $ E + T * F | $ | reduce to T |
| $ E + T | $ | reduce to E |
| $ E | $ | accept |

**Conflicts:** *shift-reduce* and *reduce-reduce*. The **dangling else** is shift-reduce; tools choose shift, which ties the `else` to the nearest `if`.

## The LR family

An **item** is a rule with a dot: A → α·β, "α is seen, β is expected". States are sets of items.

| Parser | Reduces A → α on | States | Power |
|---|---|---|---|
| LR(0) | Every symbol | Few | Least |
| SLR(1) | FOLLOW(A) | Same as LR(0) | |
| **LALR(1)** | Merged look-aheads | **Same as LR(0)** | |
| CLR(1) | Exact look-ahead | Many | Most |

> LR(0) ⊂ SLR(1) ⊂ LALR(1) ⊂ CLR(1)

**Worked example.** S → CC, C → cC | d has **7** LR(0) states, **10** in CLR(1), and **7** in LALR(1).

LALR merges CLR states with equal rules but different look-aheads. This merging can create a **reduce-reduce** conflict, but never a new shift-reduce one. **YACC** and Bison make LALR(1) parsers.

- Every LL(1) grammar is LR(1). The reverse is false.
- An **ambiguous** grammar is never LL or LR; precedence rules can still make a parser work.
- LR(0) states are built with **closure** and **goto**.

**Error recovery:** panic mode (skip to `;`), phrase level, error rules, global correction.

**Expert note.** The *languages* of LR(1) grammars are exactly the deterministic context-free languages. For each of these there is also an SLR(1) grammar, so the difference in the family is about grammars, not languages.

## Check yourself

1. Remove the left recursion from A → Aa | Ab | c.
2. S → aSb | ε. Find FOLLOW(S).
3. Which conflict can appear when CLR becomes LALR?
4. Is S → aS | a an LL(1) grammar?

<details>
<summary>Show answers</summary>

1. **A → cA′, A′ → aA′ | bA′ | ε**.
2. **{b, $}**.
3. **Reduce-reduce**.
4. **No**. Both rules begin with a; it needs left factoring.

</details>
