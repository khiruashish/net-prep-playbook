# Semantic analysis

[Back to Unit 8 lessons](../unit-08.md) · [Detailed notes for this unit](../../paper-2/08-theory-of-computation-compilers.md)

*Checking meaning: attributes, syntax-directed translation, type checking*

**In this lesson:** the basics; Annotated parse tree, worked; Inherited attributes, worked; Dependency graph and evaluation order; Type checking.

**Exam weight:** 1 questions in 1 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

**Semantic analysis** checks **meaning**. "int x; x = "hello";" has correct grammar, but the types do not match.

**It checks:** is the variable declared? Do the types fit? Is the number of arguments right? Is break inside a loop?

**Syntax-directed definition (SDD):** attach small rules to the grammar. Each symbol carries **attributes**, which are values such as a type or number.

- **Synthesized attribute:** comes from the children, going up the tree.
- **Inherited attribute:** comes from the parent or from siblings on the left or right.
- **S-attributed:** only synthesized. Works during bottom-up parsing.
- **L-attributed:** synthesized, or inherited from the parent and left siblings only. Works in one pass from left to right.

Every S-attributed definition is also L-attributed.

**Worked example.** Rules: E → E₁ + T {E.val = E₁.val + T.val}, T → T₁ × F {T.val = T₁.val × F.val}, F → digit. For 2 + 3 × 4: T.val = 12, E.val = 14.

**Syntax-directed translation (SDT):** puts actions inside the rules, for example to print postfix.

**Worked example.** E → E + T {print +} | T, T → digit {print digit}. For 5 + 3 it prints 5 3 +.

**Dependency graph:** shows which attribute must be found first. It must have no loop.

**Type checking:** **static** before running, **dynamic** during running. **Coercion** is automatic change, such as int to float in 2 + 3.5.

**Type equivalence:** **name** (the same type name) or **structural** (the same shape).

**Exam tip.** In a question, if an attribute uses a right sibling, the definition is not L-attributed.

**Quick check.** E.val = E₁.val + T.val: is val synthesized or inherited?

<details>
<summary>Show the answer</summary>

Synthesized.

</details>

## Annotated parse tree, worked

For 3 \* 5 + 4:

```mermaid
flowchart BT
  A["digit 3"] --> F1["F.val = 3"] --> T1["T.val = 3"] --> T2["T.val = 15"]
  B["digit 5"] --> F2["F.val = 5"] --> T2
  T2 --> E1["E.val = 15"] --> E["E.val = 19"]
  C["digit 4"] --> F3["F.val = 4"] --> T3["T.val = 4"] --> E
```

Values climb from the children, so val is **synthesised**.

## Inherited attributes, worked

Declaration: int a, b.

```text
D → T L        L.type = T.type
T → int        T.type = integer
L → L1 , id    L1.type = L.type;  addtype(id, L.type)
L → id         addtype(id, L.type)
```

The type comes from T and travels **across and down** to a and b. So L.type is **inherited**.

## Dependency graph and evaluation order

Draw an arrow from each value to the values that need it. Work in topological order. A loop means it cannot be worked out.

| | S-attributed | L-attributed |
|---|---|---|
| Uses | Only synthesised | Also inherited, from the parent and left siblings |
| Order | Bottom up | Depth first, left to right |
| Actions placed | At the end of rules | Anywhere |

**Worked example.** A → B C with B.x = C.y. B depends on its **right** sibling, so it is not L-attributed.

## Type checking

A **type expression** describes a type: array(10, int), pointer(char), int × int → int (a function of two ints giving an int).

**Rules:** in x = e, the type of e must fit x. In if (e), e must be Boolean. A function's arguments must match its parameters.

**Overloading** picks a version by the argument types. **Polymorphic** functions work for many types. **Type inference** works types out without being told: x = 5 makes x an int.

**Sound type system:** a program that passes never has a type error while running.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q60.

---

[Previous: Lexical and syntax analysis](../unit-08/06-lexical-and-syntax-analysis.md) · [Next: Run-time system and intermediate code](../unit-08/08-run-time-system-and-intermediate-code.md)
