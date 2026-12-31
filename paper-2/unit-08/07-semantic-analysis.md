# Semantic analysis

[Unit 8: Theory of Computation and Compilers](../08-theory-of-computation-compilers.md)

*Checking meaning: attributes, syntax-directed translation, type checking*

**Exam weight:** 1 questions in 1 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

"The table drinks the colour." The grammar is right and the meaning is wrong. In a program, "text" × 5 may be such a sentence. Semantic analysis checks meaning.

### Words you need first

| Word | Meaning |
|---|---|
| **Attribute** | extra information at a tree node |
| **Synthesised** | comes from the children |
| **Inherited** | comes from the parent or brothers |
| **Annotated tree** | a tree with values filled in |

### The whole picture

```mermaid
flowchart BT
A["3"] --> S["+ : value 8"]
B["5"] --> S
```

### Attribute grammar

A grammar whose symbols carry values such as type or value, with rules to calculate them.

**Where it is used**

- Type checking, translation, calculators

### Syntax-directed definitions

To each production belongs a rule.

**Example:** E → E₁ + T: E.val = E₁.val + T.val

**Advantages**

- Structure and meaning in one place

### Synthesised attributes

Calculated from below, like adding the bills of all children in a family.

**Advantages**

- Easy with bottom-up parsers

### Inherited attributes

Passed from above or from the side.

**Example:** In "int a, b", the word int is passed on to a and b.

**Advantages**

- Natural for declarations

**Disadvantages and limits**

- Need the right order

### Dependency graph and evaluation order: the basics

Arrows show what must be known first. Follow a topological order.

**Where it is used**

- The same idea calculates the cells of a spreadsheet

> **Common mistake:** A circle means that no order exists.

### S-attributed and L-attributed definitions

S: only synthesised; works bottom-up. L: also inherited, but only from the parent and from the left; works in one pass from left to right.

**Advantages**

- Values are found during parsing, with no second walk

> **Common mistake:** Every S-attributed definition is also L-attributed.

### Type checking: the basics

Do the types fit? Static: at compile time. Dynamic: at run time.

**Advantages**

- **Static:** early errors, fast programs
- **Dynamic:** flexible

**Disadvantages and limits**

- **Static:** more to write
- **Dynamic:** errors appear late

## Learn

### The basics

**Semantic analysis** checks **meaning**. "int x; x = "hello";" has correct grammar, but the types do not match.

```mermaid
flowchart TD
  A["Attributes"] --> S["Synthesized: come from the children"]
  A --> I["Inherited: come from the parent or brothers"]
  S --> T["S-attributed: only synthesized"]
  I --> L["L-attributed: left to right"]
```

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

### Annotated parse tree, worked

For 3 \* 5 + 4:

```mermaid
flowchart BT
  A["digit 3"] --> F1["F.val = 3"] --> T1["T.val = 3"] --> T2["T.val = 15"]
  B["digit 5"] --> F2["F.val = 5"] --> T2
  T2 --> E1["E.val = 15"] --> E["E.val = 19"]
  C["digit 4"] --> F3["F.val = 4"] --> T3["T.val = 4"] --> E
```

Values climb from the children, so val is **synthesised**.

### Inherited attributes, worked

Declaration: int a, b.

```text
D → T L        L.type = T.type
T → int        T.type = integer
L → L1 , id    L1.type = L.type;  addtype(id, L.type)
L → id         addtype(id, L.type)
```

The type comes from T and travels **across and down** to a and b. So L.type is **inherited**.

### Dependency graph and evaluation order

Draw an arrow from each value to the values that need it. Work in topological order. A loop means it cannot be worked out.

| | S-attributed | L-attributed |
|---|---|---|
| Uses | Only synthesised | Also inherited, from the parent and left siblings |
| Order | Bottom up | Depth first, left to right |
| Actions placed | At the end of rules | Anywhere |

**Worked example.** A → B C with B.x = C.y. B depends on its **right** sibling, so it is not L-attributed.

### Type checking

A **type expression** describes a type: array(10, int), pointer(char), int × int → int (a function of two ints giving an int).

```mermaid
flowchart TD
  A["3 + 2.5"] --> B{"Same type?"}
  B -->|No| C["Change int 3 to 3.0"]
  B -->|Yes| D["Add"]
  C --> D
```

**Rules:** in x = e, the type of e must fit x. In if (e), e must be Boolean. A function's arguments must match its parameters.

**Overloading** picks a version by the argument types. **Polymorphic** functions work for many types. **Type inference** works types out without being told: x = 5 makes x an int.

**Sound type system:** a program that passes never has a type error while running.

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q60.

### Symbol table and scope

The compiler needs to remember every name that it has seen. It writes them in the **symbol table**, like a class register.

```c
int x = 1;            // outer x
int main() {
    float x = 2.5;    // a new x, inside main
    { char x = 'a'; } // another x, only in this small block
}
```

| Name | Type | Scope level | Alive in |
|---|---|---|---|
| x | int | 0 | the whole file |
| x | float | 1 | main |
| x | char | 2 | the inner block |

- **Enter a block:** open a new, empty level.
- **Declare a name:** put it in the present level. If it is already in this level, it is an error.
- **Use a name:** look in the present level first, then go outwards one level at a time. The first match wins.
- **Leave a block:** throw its level away.

A **hash table** for each level makes the search quick. If no level has the name, the message is "x is not declared".

### Which phase finds the error?

The same line can be wrong in different ways. Each phase of the compiler can see only its own kind of mistake.

| Code | What is wrong | Found by |
|---|---|---|
| int 2x; | A name cannot begin with a number | Lexical or syntax analysis |
| x = (a + b; | The closing bracket is missing | Syntax analysis |
| x = y + 1; with no y | y is not declared | Semantic analysis |
| int x; int x; in one block | Declared twice | Semantic analysis |
| f(1, 2) when f takes one value | Wrong number of arguments | Semantic analysis |
| break; outside a loop | Nothing to leave | Semantic analysis |
| x = 1 / n; with n = 0 | Division by zero | Only at run time |
| Using + in place of − | A mistake of logic | Never found by the compiler |

**Remember:** a grammar cannot say "declare before use", because it does not remember names. That is why a separate semantic phase is needed.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Attributes and types

Going up the tree is synthesised. Coming from the parent or a sibling is inherited.

**1.** In A → B C there is the rule B.x = C.y. Is this attribute synthesised or inherited, and is the rule allowed in an L-attributed definition?

<details><summary>Show the working</summary>

- It uses a sibling on the right.
- **Inherited, and not allowed**

</details>

**2.** L → L B {L.val = 2 × L₁.val + B.val}, L → B, B → 0 or 1. Find L.val for 1100.

<details><summary>Show the working</summary>

- Read the bits from left to right.
- L.val = 1
- 1 × 2 + 1 = 3
- 3 × 2 + 0 = 6
- 6 × 2 + 0 = 12
- **12**

</details>

**3.** In A → B there is the rule A.s = B.s. Is this attribute synthesised or inherited, and is the rule allowed in an L-attributed definition?

<details><summary>Show the working</summary>

- The parent’s value is found from the children.
- **Synthesised, and allowed**

</details>

**4.** In C, a is float, y is float and b is int. What is the type of y + b, and is a = y + b; allowed?

<details><summary>Show the working</summary>

- char becomes int before adding, and int becomes float if the other one is float.
- float + int gives **float**
- **Allowed**. No change is needed.

</details>

**5.** In A → B C D there is the rule D.x = A.x. Is this attribute synthesised or inherited, and is the rule allowed in an L-attributed definition?

<details><summary>Show the working</summary>

- It uses only the parent or a sibling on the left.
- **Inherited, and allowed**

</details>

**6.** In C, b is float, z is int and y is int. What is the type of z + y, and is b = z + y; allowed?

<details><summary>Show the working</summary>

- char becomes int before adding, and int becomes float if the other one is float.
- int + int gives **int**
- **Allowed**. The result is changed from int to float.

</details>

**7.** L → L B {L.val = 2 × L₁.val + B.val}, L → B, B → 0 or 1. Find L.val for 10111.

<details><summary>Show the working</summary>

- Read the bits from left to right.
- L.val = 1
- 1 × 2 + 0 = 2
- 2 × 2 + 1 = 5
- 5 × 2 + 1 = 11
- 11 × 2 + 1 = 23
- **23**

</details>

**8.** In A → B C D there is the rule B.x = D.s. Is this attribute synthesised or inherited, and is the rule allowed in an L-attributed definition?

<details><summary>Show the working</summary>

- It uses a sibling on the right.
- **Inherited, and not allowed**

</details>

**9.** L → L B {L.val = 2 × L₁.val + B.val}, L → B, B → 0 or 1. Find L.val for 11000.

<details><summary>Show the working</summary>

- Read the bits from left to right.
- L.val = 1
- 1 × 2 + 1 = 3
- 3 × 2 + 0 = 6
- 6 × 2 + 0 = 12
- 12 × 2 + 0 = 24
- **24**

</details>

**10.** In C, b is int, x is char and a is char. What is the type of x + a, and is b = x + a; allowed?

<details><summary>Show the working</summary>

- char becomes int before adding, and int becomes float if the other one is float.
- char + char gives **int**
- **Allowed**. No change is needed.

</details>

**11.** In A → B C there is the rule A.s = B.s + C.s. Is this attribute synthesised or inherited, and is the rule allowed in an L-attributed definition?

<details><summary>Show the working</summary>

- The parent’s value is found from the children.
- **Synthesised, and allowed**

</details>

**12.** E → E + T, T → T × F, F → (E) or a digit, and each val is found from the children. Find the value at the root for 9 + 9 × 7.

<details><summary>Show the working</summary>

- T.val = 9 × 7 = 63
- E.val = 9 + 63
- **72**, a synthesised attribute

</details>

**13.** In A → B C D there is the rule D.x = B.y + C.y. Is this attribute synthesised or inherited, and is the rule allowed in an L-attributed definition?

<details><summary>Show the working</summary>

- It uses only the parent or a sibling on the left.
- **Inherited, and allowed**

</details>

**14.** E → E + T, T → T × F, F → (E) or a digit, and each val is found from the children. Find the value at the root for (9 + 4) × 9.

<details><summary>Show the working</summary>

- In the brackets, E.val = 9 + 4 = 13, and F.val gets this value
- T.val = 13 × 9
- **117**, a synthesised attribute

</details>

**15.** In C, z is char, x is float and a is int. What is the type of x + a, and is z = x + a; allowed?

<details><summary>Show the working</summary>

- char becomes int before adding, and int becomes float if the other one is float.
- float + int gives **float**
- **Allowed**. The result is changed from float to char, and part of the value may be lost.

</details>

**16.** E → E + T, T → T × F, F → (E) or a digit, and each val is found from the children. Find the value at the root for 4 × 9 + 2.

<details><summary>Show the working</summary>

- T.val = 4 × 9 = 36
- E.val = 36 + 2
- **38**, a synthesised attribute

</details>

**17.** In C, c is char, z is int and x is float. What is the type of z + x, and is c = z + x; allowed?

<details><summary>Show the working</summary>

- char becomes int before adding, and int becomes float if the other one is float.
- int + float gives **float**
- **Allowed**. The result is changed from float to char, and part of the value may be lost.

</details>

**18.** In C, y is float, c is float and z is int. What is the type of c + z, and is y = c + z; allowed?

<details><summary>Show the working</summary>

- char becomes int before adding, and int becomes float if the other one is float.
- float + int gives **float**
- **Allowed**. No change is needed.

</details>

**19.** L → L B {L.val = 2 × L₁.val + B.val}, L → B, B → 0 or 1. Find L.val for 100110.

<details><summary>Show the working</summary>

- Read the bits from left to right.
- L.val = 1
- 1 × 2 + 0 = 2
- 2 × 2 + 0 = 4
- 4 × 2 + 1 = 9
- 9 × 2 + 1 = 19
- 19 × 2 + 0 = 38
- **38**

</details>

**20.** In A → B C D there is the rule C.x = D.y. Is this attribute synthesised or inherited, and is the rule allowed in an L-attributed definition?

<details><summary>Show the working</summary>

- It uses a sibling on the right.
- **Inherited, and not allowed**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Meaning on the tree

**Start here.** "The table eats blue" has perfect grammar but no sense. In the same way `int x = "hello" * 3;` passes the parser. Semantic analysis finds it.

A **syntax directed definition** gives every grammar symbol some *attributes* and each rule some formulas.

| | Synthesised | Inherited |
|---|---|---|
| Comes from | The **children** | The **parent or siblings** |
| Flows | Up | Down or across |
| Example | Value of an expression | Type in `int a, b` |

**Worked example.** E → E₁ + T { E.val = E₁.val + T.val } on 3 + 4 × 5:

```mermaid
flowchart BT
  D3["3"] --> E1["E.val = 3"]
  D4["4"] --> F1["F.val = 4"]
  D5["5"] --> F2["F.val = 5"]
  F1 --> T["T.val = 20"]
  F2 --> T
  E1 --> E["E.val = 23"]
  T --> E
```

**Dependency graph:** arrows show which value is needed first. Any *topological order* works. With a cycle there is no order.

| | S-attributed | L-attributed |
|---|---|---|
| Attributes | Only synthesised | Also inherited, but only from the parent or **left** siblings |
| Fits | Bottom-up (LR) | One pass from left to right |

Every S-attributed definition is L-attributed.

**Type checking:** *static* before the run, *dynamic* during it. `int + float` gets a conversion node.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. Is the type passed down in `int a, b` synthesised or inherited?

<details>
<summary>Show answers</summary>

1. **Inherited**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Attributes.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Synthesised attribute | **I** | Comes from the parent or from brothers |
| **B** | Inherited attribute | **II** | Comes from the children |
| **C** | S-attributed | **III** | Only synthesised attributes |
| **D** | L-attributed | **IV** | Can be worked out from left to right |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-I, B-III, C-II, D-IV
- (C) A-II, B-I, C-IV, D-III
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-III, D-IV

Every S-attributed definition is also L-attributed.

</details>

**Q2.** *Value.* E → E₁ + T {E.v = E₁.v + 2 × T.v} ∣ T {E.v = T.v}, and T is a number. What is the value of 3 + 4 + 1?

- (A) 8
- (B) 16
- (C) 11
- (D) 13

<details><summary>Show answer</summary>

**(D)** 13

3, then 3 + 8 = 11, then 11 + 2 = 13.

</details>

**Q3.** *Semantic error.* Which mistake is found by **semantic** analysis?

- (A) A letter that the language does not know
- (B) A missing semicolon
- (C) Adding a number to an array
- (D) An unclosed bracket

<details><summary>Show answer</summary>

**(C)** Adding a number to an array

Lexical analysis finds the unknown letter. The parser finds the other two.

</details>

**Q4.** *Dependency graph.* Put the steps of working out attributes in order.

- **A.** Work out the values
- **B.** Build the parse tree
- **C.** Draw arrows between attributes
- **D.** Find an order without contradictions

Options:

- (A) B, C, A, D
- (B) B, C, D, A
- (C) C, D, B, A
- (D) B, D, C, A

<details><summary>Show answer</summary>

**(B)** B, C, D, A

The third step is a topological sort. A cycle makes it impossible.

</details>

**Q5.** *Dependency graph.* The dependency graph of the attributes in a parse tree contains a cycle. Then

- (A) A postorder walk evaluates them
- (B) No order of evaluation exists for them
- (C) Only synthesised attributes are used
- (D) The grammar must be ambiguous

<details><summary>Show answer</summary>

**(B)** Evaluation follows a topological order, and a cyclic graph has none. With only synthesised attributes, a postorder walk is sufficient.

</details>

## Past papers

1 question on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 60 |
