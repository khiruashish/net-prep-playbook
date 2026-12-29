# Programming in C

[Back to Unit 3](../03-programming-languages-graphics.md)

**Syllabus covered:** tokens; identifiers; data types; sequence control; subprogram control; arrays; structures; unions; strings; pointers; functions; file handling; command line arguments; preprocessor.

You know Java well, so this page concentrates on where C is different and where exams set traps.

## Tokens and types

Six kinds: keywords, identifiers, constants, strings, operators, punctuation. The lexer takes the **longest** match: `a+++b` is read as `a++ + b`.

| Type | Usual size | Note |
|---|---|---|
| char | 1 byte | Always exactly 1 |
| int | 4 | At least 2 by the standard |
| float, double | 4, 8 | – |
| pointer | 8 on 64-bit | The same for all object types in practice |

`sizeof` is an **operator**, worked out at compile time (except for variable-length arrays). So `sizeof(i++)` does not change i. **Signed with unsigned:** the signed value is converted, so `-1 > 1u` is **true**.

## Operators

| Level (high to low) | Associativity |
|---|---|
| `() [] -> .` | Left |
| `! ~ ++ -- * & sizeof` (unary) | **Right** |
| `* / %`, then `+ -`, then `<< >>` | Left |
| `< <= > >=`, then `== !=` | Left |
| `&`, `^`, `\|`, `&&`, `\|\|` | Left |
| `?:`, then `= += …` | **Right** |
| `,` | Left |

**Traps**

- `if (x & 1 == 0)` means `x & (1 == 0)`.
- `if (a = 0)` assigns, and the result is false.
- `i = i++ + ++i` is **undefined**. If the option exists, choose "undefined".
- **Short circuit:** in `a && b++`, b does not change if a is 0.
- 5/2 = 2; −5/2 = −2; −5 % 2 = −1 (since C99).

**Bits:** `x << 1` doubles; `x & (x - 1)` removes the lowest 1; `x & -x` keeps only the lowest 1.

## Control

`switch` **falls through** without `break`. `continue` in a `for` still runs the update step.

```c
for (i = 0; i < 5; i++);
    printf("%d", i);
```

The semicolon ends the loop, so it prints **5** once.

## Storage classes

| Class | Lifetime | Scope | Start value |
|---|---|---|---|
| auto | Block | Block | Garbage |
| register | Block; no address allowed | Block | Garbage |
| **static** local | **Whole program** | Block | 0 |
| extern | Whole program | All files | 0 |
| static global | Whole program | **This file** | 0 |

```c
int f() { static int c = 0; return ++c; }   // calls give 1, 2, 3
```

## Pointers

**Start here.** A pointer holds an address. `&x` is "the address of x"; `*p` is "what lives at p".

```mermaid
flowchart LR
  P["p at 2000 holds 1000"] --> X["x at 1000 holds 5"]
  Q["q at 3000 holds 2000"] --> P
```

With `int x = 5, *p = &x, **q = &p;` both `*p` and `**q` are 5.

**Arithmetic counts elements, not bytes.** If p = 1000 and int is 4 bytes, p + 1 = 1004.

**Array and pointer**

- `a[i]` = `*(a + i)` = `i[a]`.
- An array name becomes a pointer to its first element, **except** with `sizeof` and `&`.
- For `int a[10]`: `a + 1` moves 4 bytes; `&a + 1` moves **40**.
- A function parameter `int a[]` is a pointer, so `sizeof` there gives 8, not 40.

**Worked example.** `int a[] = {10, 20, 30, 40}; int *p = a + 1;`

| Expression | Value | Then p is at |
|---|---|---|
| `*p` | 20 | a[1] |
| `*p++` | 20 | a[2] |
| `*++p` | 40 | a[3] |
| `(*p)++` | 40, and a[3] becomes 41 | a[3] |
| `p - a` | 3 | a[3] |

(Each line continues from the one before.)

**Read declarations from the name outwards, right before left:**

| Declaration | Meaning |
|---|---|
| `int *a[5]` | Array of 5 pointers |
| `int (*a)[5]` | Pointer to an array of 5 |
| `int *f()` | Function that returns a pointer |
| `int (*f)()` | Pointer to a function |
| `const int *p` | The int cannot be changed through p |
| `int * const p` | p cannot be moved |

**Memory:** `malloc` (garbage inside), `calloc` (zeros), `realloc`, `free`. Errors: leak, dangling pointer, double free, use of NULL.

## Strings

A string is a char array ending in `'\0'`. `char s[] = "NET"` has `sizeof` **4** and `strlen` **3**. `char *s = "NET"` points to a constant; changing it is undefined. `==` compares addresses; use `strcmp`, which gives 0 for equal.

## Structures and unions

| | struct | union |
|---|---|---|
| Members | All at once | **Share** one place |
| Size | Sum + padding | Largest member (rounded up) |

**Padding.** `struct { char a; int b; char c; }` takes 1 + 3 + 4 + 1 + 3 = **12** bytes. In the order `int, char, char` it takes **8**.

*Bit-fields* give a size in bits: `unsigned flag : 1;`.

## Functions and arguments

C passes **by value**. To change a caller's variable, pass its address: `swap(&a, &b)`.

**Recursion trace.** `void f(int n) { if (n > 0) { f(n - 1); printf("%d ", n); f(n - 1); } }` with f(3) prints **1 2 1 3 1 2 1**.

`int main(int argc, char *argv[])`: for `prog x y`, argc = **3** and argv[0] is the program name. All arguments are *strings*.

## Files

| Mode | If the file exists | If not |
|---|---|---|
| r | Read | NULL |
| w | **Empties it** | Creates |
| a | Adds at the end | Creates |
| r+, w+, a+ | As above, for reading and writing | As above |

`fgetc` returns `int`, so that EOF (−1) differs from every char. `feof` is true only **after** a read has failed. `fseek`, `ftell`, `rewind` move about.

## Preprocessor

It works on **text**, before the compiler.

```c
#define MAX(a, b) ((a) > (b) ? (a) : (b))
```

`MAX(i++, j)` may increase i **twice**. `#x` makes a string; `a##b` joins tokens. `#include "x.h"` looks in the current folder first. `#ifndef … #define … #endif` guards against double inclusion.

## Check yourself

1. `int a[3][4];` What are `sizeof(a)` and `sizeof(a[0])` with 4-byte ints?
2. `#define D(x) x+x`. What is `3*D(2)`?
3. What does `printf("%d", printf("NET"))` print?
4. `char *p = "HELLO"; printf("%s", p + 2);` prints what?

<details>
<summary>Show answers</summary>

1. **48 and 16**.
2. **8**. 3*2+2.
3. **NET3**. printf returns the number of characters.
4. **LLO**.

</details>
