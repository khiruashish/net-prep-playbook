# Programming in C

[Back to Unit 3 lessons](../unit-03.md) · [Detailed notes for this unit](../../paper-2/03-programming-languages-graphics.md)

*Variables, operators, loops, functions, arrays, pointers, structures, files, command-line arguments*

**In this lesson:** the basics; Tokens, identifiers and keywords; Data types and storage classes; Operators and precedence; Control statements; Functions and recursion; Pointers and arrays; Strings; Structures and unions; Files and command-line arguments; The preprocessor.

## The basics

**C** is a small, fast language used for operating systems and devices. A program starts at the function **main**.

**Worked example.** A first program: int main() { int a = 7, b = 2; printf("%d", a / b); return 0; } It prints 3, because dividing two integers drops the fraction. a % b gives the remainder, 1.

- **Variables:** int (whole number), float and double (decimals), char (one letter).
- **Decisions and loops:** if, switch, for, while, do-while. A do-while always runs at least once.
- **Arrays:** int a[5] has places a[0] to a[4]. Counting starts from 0.
- **Strings:** a char array ending with '\\0'. "CAT" needs 4 places.
- **Structure (struct):** groups different fields, like name and age. A **union** shares one space among all its fields.

**Pointers** hold an address, like a slip of paper with a house number. If int x = 10 and int \*p = &x, then & means "address of" and \*p means "the value at that address". Writing \*p = 20 changes x to 20.

- a[i] is the same as \*(a + i).
- **malloc** asks for memory while running, and **free** gives it back.

**Files:** fopen opens, fclose closes. **Command-line arguments** arrive as argc (how many) and argv (the words).

**Worked example.** int i = 5; int j = i++; gives j = 5 and i = 6. With ++i, both would be 6.

**Exam tip.** A **static** local variable keeps its value between calls. C passes arguments by value; to change the original, pass its address.

**Quick check.** How many times does for (i = 0; i &lt; 5; i++) run?

<details>
<summary>Show the answer</summary>

5 times: 0, 1, 2, 3, 4.

</details>

## Tokens, identifiers and keywords

A **token** is the smallest meaningful piece: keyword, identifier, constant, string, operator or punctuation. An **identifier** is a name you choose. It may use letters, digits and _, cannot start with a digit, and is case-sensitive: Total and total differ.

**Allowed:** _sum, marks2. **Not allowed:** 2marks, my-name, int.

## Data types and storage classes

| Type | Usual size | Format in printf |
|---|---|---|
| char | 1 byte | %c |
| int | 4 bytes | %d |
| float | 4 bytes | %f |
| double | 8 bytes | %lf in scanf, %f in printf |

Only char is fixed at 1 byte. The others depend on the machine.

| Storage class | Lives | Starts as |
|---|---|---|
| auto | Inside its block | Garbage |
| static | Whole program | 0 |
| extern | Whole program, defined elsewhere | 0 |
| register | Inside its block, perhaps in the CPU | Garbage |

## Operators and precedence

From high to low: ( ) [ ] → . , then unary ! ~ ++ −− \* & sizeof, then \* / %, then + −, then &lt;&lt; >>, then &lt; &lt;= > >=, then == !=, then &, ^, |, &&, ||, ?:, = and last the comma.

```c
int a = 5, b = 3;
printf("%d", a + b * 2);     // 11
printf("%d", a & b);         // 0101 & 0011 = 1
printf("%d", a << 1);        // 10
printf("%d", a > b ? a : b); // 5
```

**Short circuit:** in x && y, y is not checked if x is false.

## Control statements

```c
for (int i = 1; i <= 3; i++) {
    if (i == 2) continue;    // skip this round
    printf("%d ", i);        // prints 1 3
}
```

**break** leaves the loop or switch. **continue** goes to the next round. In a **switch**, forgetting break makes it run into the next case (**fall through**).

## Functions and recursion

```c
int fact(int n) {
    if (n <= 1) return 1;     // stop here
    return n * fact(n - 1);   // smaller problem
}
```

fact(4) = 4 × 3 × 2 × 1 = 24. Every recursion needs a stopping case, or the stack overflows. A **prototype** such as int fact(int); tells the compiler about a function before its code appears.

## Pointers and arrays

```c
int a[3] = {10, 20, 30};
int *p = a;            // same as &a[0]
printf("%d", *(p+1));  // 20
printf("%d", *p + 1);  // 11
```

p + 1 moves by one int (4 bytes), not one byte.

| Declaration | Meaning |
|---|---|
| int \*p[5] | Array of 5 pointers |
| int (\*p)[5] | Pointer to an array of 5 ints |
| int (\*f)(int) | Pointer to a function |

**Dangers:** a **null pointer** points to nothing. A **dangling pointer** points to freed memory. A **memory leak** is memory you forgot to free.

## Strings

A string ends with the hidden character '\\0'. strlen("CAT") is 3, but sizeof("CAT") is 4. Copy with strcpy, compare with strcmp (0 means equal), join with strcat. Do not compare strings with ==, because that compares addresses.

## Structures and unions

```c
struct S { char c; int i; };   // usually 8 bytes: 1 + 3 empty + 4
union  U { char c; int i; };   // 4 bytes: the largest member
```

The empty bytes are **padding**, which puts the int at an address divisible by 4. Use s.i for a structure and p->i for a pointer to one.

## Files and command-line arguments

```c
FILE *f = fopen("a.txt", "r");
int ch;
while ((ch = fgetc(f)) != EOF) putchar(ch);
fclose(f);
```

Modes: "r" read, "w" write (erases the old file), "a" add at the end, "b" binary.

If you run `prog red blue`, then argc = 3, argv[0] = "prog", argv[1] = "red" and argv[2] = "blue".

## The preprocessor

It runs before the compiler and only replaces text. #include brings in a file. #define makes a macro. #ifdef keeps or drops code.

```c
#define SQ(x) x * x
printf("%d", SQ(2 + 3));   // 2 + 3 * 2 + 3 = 11, not 25
```

The fix is brackets: #define SQ(x) ((x) \* (x)).

---

[Previous: Data types and control](../unit-03/02-data-types-and-control.md) · [Next: Object-oriented programming](../unit-03/04-object-oriented-programming.md)
