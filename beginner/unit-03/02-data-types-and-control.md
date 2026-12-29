# Data types and control

[Back to Unit 3 lessons](../unit-03.md) · [Detailed notes for this unit](../../paper-2/03-programming-languages-graphics.md)

*Kinds of data, and how a program chooses and repeats: abstraction, inheritance, subprograms*

**In this lesson:** the basics; Data objects, variables and constants; Scalar types and how they are stored; Composite types; Type equivalence, conversion and coercion; Scope: static and dynamic, worked; Parameter passing, worked; Strong, weak, static and dynamic typing; Implicit conversion order.

**Exam weight:** 5 questions in 4 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

A **data type** tells the computer what kind of value something is and what you can do with it.

- **Elementary types:** integer, real, character, Boolean (true or false).
- **Structured types:** arrays (many of one kind), records (mixed fields), lists, sets.

**Type checking** stops mistakes such as adding a name to a number. **Static** checking happens before running, **dynamic** during running. A **strongly typed** language catches all such errors.

**Control** decides the order of steps: **sequence** (one after another), **selection** (if this, do that) and **iteration** (repeat).

**Subprograms** are small named programs you can reuse, like a recipe called from another recipe. Ways to pass information:

- **Call by value:** a copy is sent. The original is safe.
- **Call by reference:** the address is sent. Changes affect the original.
- **Call by value-result:** copy in, then copy back at the end.
- **Call by name:** the expression itself is used again each time.

**Abstraction** shows what something does and hides how. **Inheritance** lets a new type reuse an old one.

**Scope** is where a name can be used. **Static scope** looks at where the code is written. **Dynamic scope** looks at who called it.

**Worked example.** x = 5, and f(a) does a = a + 1. After f(x): call by value leaves x = 5, call by reference makes x = 6.

**Exam tip.** Recursion needs a stack, because each unfinished call must be remembered.

**Quick check.** In call by value, can the function change the caller's variable?

<details>
<summary>Show the answer</summary>

No. It only has a copy.

</details>

## Data objects, variables and constants

A **data object** is a place that holds a value while the program runs. A **variable** can change. A **constant** cannot. Each has a name, type, address, value, scope and **lifetime** (when it exists).

## Scalar types and how they are stored

| Type | Stored as |
|---|---|
| Integer | 2's complement |
| Real | Floating point |
| Character | ASCII or Unicode number |
| Boolean | One byte or one bit |
| Enumeration | Small whole numbers: {Mon, Tue} as 0, 1 |
| Subrange | A part of another type: 1..100 |
| Pointer | An address |

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q10.

## Composite types

A **composite** type is built from others.

- **Array:** same type, reached by number.
- **Record (struct):** different types, reached by name.
- **Union:** one place, several possible types, one at a time.
- **String, list, set, file.**

**Worked example.** Column-major storage (used in Fortran) stores an array column by column. For a[3][4] counting from 0 with base 100 and size 1, the address of a[1][2] is 100 + 2 × 3 + 1 = 107. Row-major (used in C) gives 100 + 1 × 4 + 2 = 106.

## Type equivalence, conversion and coercion

**Name equivalence:** same type name. **Structural equivalence:** same shape inside. **Conversion (casting)** is asked for by you: (int) 3.9 gives 3. **Coercion** is done silently: 2 + 3.5 makes 2 into 2.0.

**Widening** (int to float) is usually safe. **Narrowing** (float to int) may lose data.

## Scope: static and dynamic, worked

```text
x = 1
procedure P: print x
procedure Q: x = 2 (local); call P
main: call Q
```

**Static scope:** P sees the x around its own text, so it prints **1**. **Dynamic scope:** P looks at its caller Q, so it prints **2**. C, Java and Python use static scope.

## Parameter passing, worked

```text
procedure swap(a, b): t = a; a = b; b = t
i = 1; A[1] = 2; A[2] = 9
swap(i, A[i])
```

- **By value:** nothing changes outside.
- **By reference:** i = 2 and A[1] = 1.
- **By name:** t = i = 1; i = A[1] = 2; then A[i] is now A[2], so A[2] = 1. The final values are i = 2, A[1] = 2, A[2] = 1. The swap fails, because A[i] is worked out again each time.

## Strong, weak, static and dynamic typing

Two separate questions: **when** are types checked, and **how strict** are they?

| | Static (before running) | Dynamic (while running) |
|---|---|---|
| **Strong** (few silent changes) | Java, Haskell | Python |
| **Weak** (many silent changes) | C | JavaScript |

**Worked example.** In JavaScript "5" \* 2 gives 10. In Python "5" + 2 is an error.

**Duck typing:** if it has the needed action, use it; do not ask for its class.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q7.

## Implicit conversion order

When types are mixed, C raises the smaller one:

```text
char, short → int → unsigned int → long → unsigned long → float → double → long double
```

**Worked example.** int + double: the int becomes a double. char + char gives an int.

| Type | printf |
|---|---|
| long int | %ld |
| unsigned int | %u |
| double | %f (scanf %lf) |
| long double | %Lf |
| char, unsigned char | %c |
| address | %p |

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q65; [June 2026](../../previous-papers/sessions/june-2026.md) Q79, Q81.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q7: C as weak and static; Java as strong and static.

---

[Previous: Language design and translation](../unit-03/01-language-design-and-translation.md) · [Next: Programming in C](../unit-03/03-programming-in-c.md)
