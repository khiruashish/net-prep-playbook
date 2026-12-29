# Language design and data types

[Back to Unit 3](../03-programming-languages-graphics.md)

**Syllabus covered:** language concepts, paradigms and models; programming environments; virtual computers and binding times; syntax; stages in translation; formal transition models; properties of types and objects; scalar and composite types.

## Paradigms

**Start here.** A paradigm is a way of thinking about a program. For "sum of the even numbers":

| Paradigm | You describe | Languages |
|---|---|---|
| Imperative | Steps that change memory | C, Pascal |
| Object-oriented | Objects that exchange messages | Java, C++, Smalltalk |
| Functional | Functions without side effects | Haskell, Lisp, ML |
| Logic | Facts and rules; the system searches | Prolog |

Java streams are functional in style: `list.stream().filter(x -> x % 2 == 0).mapToInt(x -> x).sum()`.

**A good language** is clear, orthogonal (features combine freely), natural for its use, easy to verify, portable and cheap to use.

**Environment:** editor, compiler, debugger, libraries. Separate compilation needs *interfaces*, such as C header files.

## Virtual computers and binding

**Start here.** A *virtual computer* is a machine made by software. The JVM is one: the program sees its bytecode instructions, not the real processor.

```mermaid
flowchart BT
  H[Hardware] --> OS[Operating system] --> J[JVM] --> S[Spring application] --> U[Your business rules]
```

**Binding** = fixing a property of a name.

| Binding time | Example |
|---|---|
| Language definition | `+` means addition |
| Language implementation | Size of `int` in C |
| Compile time | Type of a variable in Java |
| Link time | Address of a library function |
| Load time | Address of a C global variable |
| Run time | Value of a variable; which overridden method runs |

**Early binding** = faster and safer. **Late binding** = more flexible.

## Syntax and translation

*Syntax* is the form; *semantics* is the meaning. Syntax is written in **BNF**:

```text
<expr> ::= <expr> + <term> | <term>
<term> ::= <term> * <factor> | <factor>
<factor> ::= ( <expr> ) | id
```

Here `*` is deeper in the grammar, so it binds **more strongly**. Left recursion makes `+` **left-associative**. EBNF adds { } for repetition and [ ] for optional parts.

```mermaid
flowchart LR
  A[Source] --> B[Lexical] --> C[Syntax] --> D[Semantic] --> E[Optimise] --> F[Generate code] --> G[Link and load]
  B -.- S[(Symbol table)]
  C -.- S
  D -.- S
  F -.- S
```

**Formal transition models:** finite automata recognise *tokens*; pushdown automata recognise *nested structure*. See Unit 8.

**Describing meaning:** *operational* (steps on a machine), *denotational* (mathematical functions), *axiomatic* (logic: {P} S {Q}). *Example:* the weakest precondition of `x = x + 1` for x > 5 is **x > 4**.

## Data objects and types

A **data object** is a container at run time. It has a name, address, type, value, lifetime and scope.

| Type system | Meaning | Example |
|---|---|---|
| Static | Checked at compile time | Java, C |
| Dynamic | Checked at run time | Python |
| Strong | Type errors are always found | Java, Python |
| Weak | Some mixes pass | C |

These are two separate questions. Python is *dynamic and strong*.

**Conversion:** *coercion* is automatic (`int` to `double`); *cast* is written. *Widening* is safe; *narrowing* may lose data.

**Equivalence:** *name* (same type name) or *structure* (same parts). C uses name equivalence for structs.

| Scalar | Composite |
|---|---|
| Integer, real, character, Boolean, enumeration, pointer | Array, record, union, string, set, list, file |

**Array descriptor:** type, bounds and size of an element. Address formulas are in [Linear structures](../unit-07/01-linear-structures.md).

## Scope and lifetime

| Static scope | Dynamic scope |
|---|---|
| Look at the program **text** | Look at the **callers** |
| C, Java | Old Lisp, Bash |

```c
int x = 1;
void show() { print(x); }
void test() { int x = 2; show(); }   // main calls test()
```

Static scope prints **1**. Dynamic scope prints **2**.

*Lifetime* is about time, *scope* about place. A `static` local variable in C lives for the whole run but is visible only in its function.

## Passing parameters

| Method | What is passed | Can the caller's variable change? |
|---|---|---|
| Value | A copy | No |
| Reference | The address | Yes, at once |
| Value-result | Copy in, copy out | Yes, at the end |
| Name | The expression itself (ALGOL 60) | Evaluated at each use |

**Worked example.** a = 10; `f(x, y) { x = x + 5; y = y * 2; }` and the call is f(a, a).

- Value: a = **10**.
- Reference: both are a, so 15, then **30**.
- Value-result: x = 15, y = 20; the last copy out wins, so left to right gives **20**.

**Trap.** Java always passes **by value**. For an object, the value is the *reference*. So a method can change the object, but not make the caller's variable point elsewhere.

**Dangling pointer:** points to freed memory. **Garbage:** memory with no pointer to it. *Reference counting* cannot free cycles; *mark and sweep* can.

## Check yourself

1. When is the size of `int` in C fixed?
2. Which paradigm is Prolog?
3. a = 3; `f(x, y) { x = 7; y = y + x; }`, call f(a, a) by reference. What is a?
4. Which memory problem does reference counting not solve?

<details>
<summary>Show answers</summary>

1. **Language implementation time**.
2. **Logic**.
3. **14**.
4. **Cycles** of garbage.

</details>
