# Programming in C

[Back to Unit 3 lessons](../unit-03.md) · [Detailed notes for this unit](../../paper-2/03-programming-languages-graphics.md)

*Variables, operators, loops, functions, arrays, pointers, structures, files, command-line arguments*

**In this lesson:** the basics; Tokens, identifiers and keywords; Data types and storage classes; Operators and precedence; Control statements; Functions and recursion; Pointers and arrays; Strings; Structures and unions; Files and command-line arguments; The preprocessor; Bit tricks; How \*p++ is read; Union bytes and byte order; Tracing loops; Pointer puzzles, worked; typedef and arrays of functions; Counting recursive calls; Struct padding, the comma, and moving in files; Number styles, freeing memory and logical errors.

**Exam weight:** 53 questions in 17 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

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

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q19; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q4; [December 2024](../../previous-papers/sessions/december-2024.md) Q2, Q50; [June 2025](../../previous-papers/sessions/june-2025.md) Q72; [June 2026](../../previous-papers/sessions/june-2026.md) Q78.

## Control statements

```c
for (int i = 1; i <= 3; i++) {
    if (i == 2) continue;    // skip this round
    printf("%d ", i);        // prints 1 3
}
```

**break** leaves the loop or switch. **continue** goes to the next round. In a **switch**, forgetting break makes it run into the next case (**fall through**).

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q78.

## Functions and recursion

```c
int fact(int n) {
    if (n <= 1) return 1;     // stop here
    return n * fact(n - 1);   // smaller problem
}
```

fact(4) = 4 × 3 × 2 × 1 = 24. Every recursion needs a stopping case, or the stack overflows. A **prototype** such as int fact(int); tells the compiler about a function before its code appears.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q98.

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

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q72; [September 2022](../../previous-papers/sessions/september-2022.md) Q20; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q10; [June 2023](../../previous-papers/sessions/june-2023.md) Q69, Q83; [December 2023](../../previous-papers/sessions/december-2023.md) Q78; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q3, Q12, Q76; [June 2025](../../previous-papers/sessions/june-2025.md) Q13.

## Strings

A string ends with the hidden character '\\0'. strlen("CAT") is 3, but sizeof("CAT") is 4. Copy with strcpy, compare with strcmp (0 means equal), join with strcat. Do not compare strings with ==, because that compares addresses.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q51.

## Structures and unions

```c
struct S { char c; int i; };   // usually 8 bytes: 1 + 3 empty + 4
union  U { char c; int i; };   // 4 bytes: the largest member
```

The empty bytes are **padding**, which puts the int at an address divisible by 4. Use s.i for a structure and p->i for a pointer to one.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q52.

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

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q16.

## Bit tricks

| Expression | Use |
|---|---|
| x & 1 | 1 if x is odd |
| x & (x − 1) | Clears the lowest 1; 0 if x is a power of 2 |
| x ∣ (1 &lt;&lt; k) | Sets bit k |
| x & ~(1 &lt;&lt; k) | Clears bit k |
| x ^ (1 &lt;&lt; k) | Flips bit k |
| x &lt;&lt; k, x >> k | × 2ᵏ, ÷ 2ᵏ for non-negative x |

**Worked example.** x = 8 = 1000, x − 1 = 0111. AND = 0, so 8 is a power of 2. (Check x > 0 first: 0 also gives 0.)

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q15; [December 2018](../../previous-papers/sessions/december-2018.md) Q49; [June 2019](../../previous-papers/sessions/june-2019.md) Q24; [November 2021](../../previous-papers/sessions/november-2021.md) Q2.

## How \*p++ is read

| Expression | Value | What changes |
|---|---|---|
| \*p++ | The item p points to | p moves on |
| (\*p)++ | The item | The item grows by 1 |
| \*++p | The next item | p moves first |
| ++\*p | The item + 1 | The item grows by 1 |

++ after a name binds tighter than \*, so \*p++ means \*(p++).

**Array and pointer forms of a[i][j]:** \*(\*(a + i) + j) and (\*(a + i))[j].

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q11.

## Union bytes and byte order

```c
union { short s; char c[2]; } u;
u.c[0] = 3;  u.c[1] = 1;
printf("%d", u.s);
```

**Little-endian** (Intel): the first byte is the low one: 1 × 256 + 3 = **259**. **Big-endian:** 3 × 256 + 1 = 769.

**Scope of names:** **extern** makes a global name visible in other files; **static** at file level hides it.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q13; [July 2018](../../previous-papers/july-2018-paper-2.md) Q4.

## Tracing loops

Write a small table and fill it line by line. Example: Subtractive GCD of 12 and 18: (12, 18) → (12, 6) → (6, 6): answer 6.

```c
do { if (a > b) a = a - b; else if (b > a) b = b - a; } while (a != b);
```

A **do-while** checks at the end, so its body runs at least once.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q14; [December 2023](../../previous-papers/sessions/december-2023.md) Q11; [June 2025](../../previous-papers/sessions/june-2025.md) Q8, Q54.

## Pointer puzzles, worked

```c
int a[4] = {3, 6, 9, 12};
int *p = a;
printf("%d ", *p++);           // 3, then p moves to 6
printf("%d ", *(p + 1));       // 9
int *q = (int *)(&a + 1);      // just after the whole array
printf("%d", *(q - 1));        // 12, the last item
```

**&a + 1** jumps over the whole array, but **a + 1** over one item.

**Changing pointers in a function:** f(char \*x, char \*y) swaps only its copies. f(char \*\*x, char \*\*y) called with &p, &q really swaps p and q.

**i++ twice in a loop:**

```c
for (i = 0; i++ < 6; ) printf("%d ", i++);   // 1 3 5
```

i grows once in the test and once in printf.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q27, Q62; [June 2026](../../previous-papers/sessions/june-2026.md) Q77.

## typedef and arrays of functions

```c
typedef int (*op)(int, int);       // op = pointer to such a function
int add(int a, int b) { return a + b; }
int mul(int a, int b) { return a * b; }
op f[2] = { add, mul };
printf("%d", f[1](3, 4));          // 12
```

**Order for files:** open → check for an error → read or write → close.

**malloc and free:** free each block once; do not use it afterwards.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q9, Q54.

## Counting recursive calls

**Worked example.** g(x, n): if n = 1 stop, otherwise call g(x, n/2). For n = 32: 32, 16, 8, 4, 2, 1: **6 calls** = log₂ 32 + 1.

A **loop invariant** is a fact that is true before and after each round. Example: Fast power: keep result × baseᵉ equal to the wanted power. For 3¹³, with 13 = 1101 in binary: 3⁸ × 3⁴ × 3¹ = 1,594,323. It needs about log₂ n rounds (**exponentiation by squaring**).

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q46, Q48; [June 2019](../../previous-papers/sessions/june-2019.md) Q21; [November 2020](../../previous-papers/sessions/november-2020.md) Q12; [November 2021](../../previous-papers/sessions/november-2021.md) Q3; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q6, Q50.

## Struct padding, the comma, and moving in files

**Padding:** each item starts at an address that is a multiple of its size.

**Worked example.** struct { char a; int b; short c; }: a at 0, gap 1–3, b at 4–7, c at 8–9, gap to 12. Size **12**, not 7. Order b, c, a gives 8.

**Comma operator:** does the parts from left to right and keeps the **last** value. Example: c = (a = 3, b = a + 2, a \* b); gives c = 15.

| Function | Use |
|---|---|
| fseek | Go to a chosen place in the file |
| ftell | Tells the present place |
| rewind | Back to the beginning |
| feof | Has the end been passed? |

**Order of doing, high to low:** brackets, !, \* /, + −, &lt;&lt; >>, &lt; >, ==, &&, ∣∣, ?:, =, comma.

**Allowed with pointers:** pointer + number, pointer − number, pointer − pointer (a number). **Not allowed:** pointer + pointer.

**Global variables** can be changed by any function by accident, which makes them risky.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q22; [November 2020](../../previous-papers/sessions/november-2020.md) Q11; [December 2024](../../previous-papers/sessions/december-2024.md) Q2, Q5, Q53; [June 2025](../../previous-papers/sessions/june-2025.md) Q65, Q68, Q72.

## Number styles, freeing memory and logical errors

**A number in C can be written in three bases:**

| Written | Base | Value |
|---|---|---|
| 24 | Ten | 24 |
| 030 | Eight, because of the leading 0 | 24 |
| 0x18 | Sixteen, because of 0x | 24 |

**Worked example.** 0x10 + 010 is 16 + 8 = **24**. The leading 0 surprises many people.

**Freeing a table made row by row:** free every row first and the list of rows last. The other way round, the addresses of the rows are lost.

```c
for (i = 0; i < rows; i++) free(t[i]);
free(t);
```

**Two kinds of mistakes:** a **syntax error** breaks the rules, and the compiler stops (a missing semicolon). A **logical error** compiles but gives wrong results: instead of == in an if, a loop that runs once too often, or a semicolon directly after for( … ).

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q96; [June 2023](../../previous-papers/sessions/june-2023.md) Q31, Q74.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q13: Storage class with global visibility.
- Q15: X & (X − 1) for a power of 2.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q11: How is `*ptrdata++` evaluated?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q4: C union of a short and two chars, little-endian, bytes 5 and 2.

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/03-programming-in-c.md), in the style of the exam.

---

[Previous: Data types and control](../unit-03/02-data-types-and-control.md) · [Next: Object-oriented programming](../unit-03/04-object-oriented-programming.md)
