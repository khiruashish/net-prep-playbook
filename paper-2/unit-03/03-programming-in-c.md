# Programming in C

[Unit 3: Programming Languages and Computer Graphics](../03-programming-languages-graphics.md)

*Variables, operators, loops, functions, arrays, pointers, structures, files, command-line arguments*

**Exam weight:** 53 questions in 17 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

C is like a manual car. It gives full control and high speed, but you must change the gears yourself. Operating systems and small machines are still written in it.

### Words you need first

| Word | Meaning |
|---|---|
| **Token** | smallest unit, such as int or + |
| **Identifier** | a name you choose |
| **Pointer** | a variable that holds an address |
| **Header** | a file with declarations |
| **Preprocessor** | works on the text before compiling |

### The whole picture

```mermaid
flowchart LR
N0["hello.c"]
N1["Preprocessor"]
N2["Compiler"]
N3["Assembler"]
N4["Linker"]
N5["Program"]
N0 --> N1
N1 --> N2
N2 --> N3
N3 --> N4
N4 --> N5
```

### What C is

A small, fast, compiled language made by Dennis Ritchie in the early 1970s.

**Main points**

- Procedural
- Close to the hardware
- Few keywords
- Portable

**Advantages**

- Speed
- Small programs
- Basis of many later languages

**Disadvantages and limits**

- No check of array limits
- Memory is managed by hand
- No classes

**Where it is used**

- Operating systems, embedded devices, databases

### Tokens, identifiers and data types

Tokens are keywords, names, constants, strings, operators and punctuation. Names cannot begin with a digit.

**Main points**

- char, int, float, double
- short, long, signed, unsigned change size or sign

**Where it is used**

- Good names make programs readable

> **Common mistake:** Sizes depend on the machine. Only sizeof(char) = 1 is fixed.

### Sequence control

if, else, switch, for, while, do-while, break, continue.

**Example:** do-while runs at least once; while may run zero times.

**Disadvantages and limits**

- goto makes programs hard to follow

> **Common mistake:** = puts a value and == compares.

### Functions and subprogram control

A function does one job and may return one value. C passes everything by value; to change the caller's variable, pass its address.

**Advantages**

- Reuse, easy testing

**Disadvantages and limits**

- Calls cost a little time
- Deep recursion can overflow the stack

### Arrays

Equal boxes side by side, numbered from 0.

**Example:** int a[5]: boxes a[0] to a[4]. a[5] is outside.

**Advantages**

- Quick access

**Disadvantages and limits**

- Fixed size, no limit check

### Structures and unions: the basics

A structure keeps different things together, each in its own place. A union keeps them in the same place, one at a time.

**Example:** int 4 bytes and char 1: a union needs 4. A structure needs at least 5, usually 8 because of padding.

**Advantages**

- **Structure:** groups different facts
- **Union:** saves memory

**Disadvantages and limits**

- **Union:** only the last stored member is safe to read

### Strings: the basics

An array of characters that ends with '\0'.

**Example:** "CAT" needs 4 bytes.

**Disadvantages and limits**

- Forgetting the last byte causes strange errors

### Pointers: the basics

A pointer stores where something is, like a house address on paper.

**Main points**

- & gives the address
- `*` goes to the address

**Advantages**

- Dynamic memory, quick passing of large data, linked lists

**Disadvantages and limits**

- Wild or NULL pointers crash programs

### File handling

Open, use, close: fopen, fprintf or fread, fclose.

**Main points**

- "r" read
- "w" write and erase old content
- "a" add at the end

**Where it is used**

- Saving data after the program ends

### Command-line arguments

Words typed after the program name reach main through argc (count) and argv (texts).

**Example:** copy a.txt b.txt: argc = 3, argv[0] is "copy".

**Where it is used**

- Tools such as copy programs that take file names

### Preprocessor: the basics

Lines that begin with # are handled before compiling: #include, #define, #ifdef.

**Example:** #define SQ(x) x`*`x makes SQ(1+2) = 1+2`*`1+2 = 5, not 9. Write brackets.

**Advantages**

- Constants and conditional code

**Disadvantages and limits**

- A macro is only text replacement

## Learn

### The basics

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

### Tokens, identifiers and keywords

A **token** is the smallest meaningful piece: keyword, identifier, constant, string, operator or punctuation. An **identifier** is a name you choose. It may use letters, digits and _, cannot start with a digit, and is case-sensitive: Total and total differ.

**Allowed:** _sum, marks2. **Not allowed:** 2marks, my-name, int.

### Data types and storage classes

```mermaid
flowchart LR
  R["Storage classes"] --> N0["auto: lives in its block"]
  R --> N1["register: asks for a register"]
  R --> N2["static: keeps its value"]
  R --> N3["extern: defined in another file"]
```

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

### Number styles, freeing memory and logical errors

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

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q96; [June 2023](../../previous-papers/2023.md?id=june-2023) Q31, Q74.

### Operators and precedence

From high to low: ( ) [ ] → . , then unary ! ~ ++ −− \* & sizeof, then \* / %, then + −, then &lt;&lt; >>, then &lt; &lt;= > >=, then == !=, then &, ^, |, &&, ||, ?:, = and last the comma.

```c
int a = 5, b = 3;
printf("%d", a + b * 2);     // 11
printf("%d", a & b);         // 0101 & 0011 = 1
printf("%d", a << 1);        // 10
printf("%d", a > b ? a : b); // 5
```

**Short circuit:** in x && y, y is not checked if x is false.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q19; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q4; [December 2024](../../previous-papers/2024.md?id=december-2024) Q2, Q50; [June 2025](../../previous-papers/2025.md?id=june-2025) Q72; [June 2026](../../previous-papers/2026.md?id=june-2026) Q78.

### Bit tricks

| Expression | Use |
|---|---|
| x & 1 | 1 if x is odd |
| x & (x − 1) | Clears the lowest 1; 0 if x is a power of 2 |
| x ∣ (1 &lt;&lt; k) | Sets bit k |
| x & ~(1 &lt;&lt; k) | Clears bit k |
| x ^ (1 &lt;&lt; k) | Flips bit k |
| x &lt;&lt; k, x >> k | × 2ᵏ, ÷ 2ᵏ for non-negative x |

**Worked example.** x = 8 = 1000, x − 1 = 0111. AND = 0, so 8 is a power of 2. (Check x > 0 first: 0 also gives 0.)

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q15; [December 2018](../../previous-papers/2018.md?id=december-2018) Q49; [June 2019](../../previous-papers/2019.md?id=june-2019) Q24; [November 2021](../../previous-papers/2021.md?id=november-2021) Q2.

### Control statements

```mermaid
flowchart LR
  R["C control"] --> N0["Choose: if, switch"]
  R --> N1["Repeat: for, while, do-while"]
  R --> N2["Jump: break, continue, goto, return"]
```

```c
for (int i = 1; i <= 3; i++) {
    if (i == 2) continue;    // skip this round
    printf("%d ", i);        // prints 1 3
}
```

**break** leaves the loop or switch. **continue** goes to the next round. In a **switch**, forgetting break makes it run into the next case (**fall through**).

**Asked in:** [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q78.

### Tracing loops

Write a small table and fill it line by line. Example: Subtractive GCD of 12 and 18: (12, 18) → (12, 6) → (6, 6): answer 6.

```c
do { if (a > b) a = a - b; else if (b > a) b = b - a; } while (a != b);
```

A **do-while** checks at the end, so its body runs at least once.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q14; [December 2023](../../previous-papers/2023.md?id=december-2023) Q11; [June 2025](../../previous-papers/2025.md?id=june-2025) Q8, Q54.

### Functions and recursion

```mermaid
flowchart TD
  N0["fact(3)"] --> N1
  N1["3 × fact(2)"] --> N2
  N2["2 × fact(1)"] --> N3
  N3["fact(1) returns 1"] --> N4
  N4["2 × 1 = 2"] --> N5
  N5["3 × 2 = 6"]
```

```c
int fact(int n) {
    if (n <= 1) return 1;     // stop here
    return n * fact(n - 1);   // smaller problem
}
```

fact(4) = 4 × 3 × 2 × 1 = 24. Every recursion needs a stopping case, or the stack overflows. A **prototype** such as int fact(int); tells the compiler about a function before its code appears.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q98.

### Counting recursive calls

**Worked example.** g(x, n): if n = 1 stop, otherwise call g(x, n/2). For n = 32: 32, 16, 8, 4, 2, 1: **6 calls** = log₂ 32 + 1.

A **loop invariant** is a fact that is true before and after each round. Example: Fast power: keep result × baseᵉ equal to the wanted power. For 3¹³, with 13 = 1101 in binary: 3⁸ × 3⁴ × 3¹ = 1,594,323. It needs about log₂ n rounds (**exponentiation by squaring**).

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q46, Q48; [June 2019](../../previous-papers/2019.md?id=june-2019) Q21; [November 2020](../../previous-papers/2020.md?id=november-2020) Q12; [November 2021](../../previous-papers/2021.md?id=november-2021) Q3; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q6, Q50.

### Pointers and arrays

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

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q72; [September 2022](../../previous-papers/2022.md?id=september-2022) Q20; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q10; [June 2023](../../previous-papers/2023.md?id=june-2023) Q69, Q83; [December 2023](../../previous-papers/2023.md?id=december-2023) Q78; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q3, Q12, Q76; [June 2025](../../previous-papers/2025.md?id=june-2025) Q13.

### How \*p++ is read

| Expression | Value | What changes |
|---|---|---|
| \*p++ | The item p points to | p moves on |
| (\*p)++ | The item | The item grows by 1 |
| \*++p | The next item | p moves first |
| ++\*p | The item + 1 | The item grows by 1 |

++ after a name binds tighter than \*, so \*p++ means \*(p++).

**Array and pointer forms of a[i][j]:** \*(\*(a + i) + j) and (\*(a + i))[j].

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q11.

### Pointer puzzles, worked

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

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q27, Q62; [June 2026](../../previous-papers/2026.md?id=june-2026) Q77.

### Strings

A string ends with the hidden character '\\0'. strlen("CAT") is 3, but sizeof("CAT") is 4. Copy with strcpy, compare with strcmp (0 means equal), join with strcat. Do not compare strings with ==, because that compares addresses.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q51.

### Structures and unions

```c
struct S { char c; int i; };   // usually 8 bytes: 1 + 3 empty + 4
union  U { char c; int i; };   // 4 bytes: the largest member
```

The empty bytes are **padding**, which puts the int at an address divisible by 4. Use s.i for a structure and p->i for a pointer to one.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q52.

### Union bytes and byte order

```c
union { short s; char c[2]; } u;
u.c[0] = 3;  u.c[1] = 1;
printf("%d", u.s);
```

**Little-endian** (Intel): the first byte is the low one: 1 × 256 + 3 = **259**. **Big-endian:** 3 × 256 + 1 = 769.

**Scope of names:** **extern** makes a global name visible in other files; **static** at file level hides it.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q13; [July 2018](../../previous-papers/july-2018-paper-2.md) Q4.

### Struct padding, the comma, and moving in files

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

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q22; [November 2020](../../previous-papers/2020.md?id=november-2020) Q11; [December 2024](../../previous-papers/2024.md?id=december-2024) Q2, Q5, Q53; [June 2025](../../previous-papers/2025.md?id=june-2025) Q65, Q68, Q72.

### typedef and arrays of functions

```c
typedef int (*op)(int, int);       // op = pointer to such a function
int add(int a, int b) { return a + b; }
int mul(int a, int b) { return a * b; }
op f[2] = { add, mul };
printf("%d", f[1](3, 4));          // 12
```

**Order for files:** open → check for an error → read or write → close.

**malloc and free:** free each block once; do not use it afterwards.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q9, Q54.

### Files and command-line arguments

```c
FILE *f = fopen("a.txt", "r");
int ch;
while ((ch = fgetc(f)) != EOF) putchar(ch);
fclose(f);
```

Modes: "r" read, "w" write (erases the old file), "a" add at the end, "b" binary.

If you run `prog red blue`, then argc = 3, argv[0] = "prog", argv[1] = "red" and argv[2] = "blue".

### The preprocessor

It runs before the compiler and only replaces text. #include brings in a file. #define makes a macro. #ifdef keeps or drops code.

```c
#define SQ(x) x * x
printf("%d", SQ(2 + 3));   // 2 + 3 * 2 + 3 = 11, not 25
```

The fix is brackets: #define SQ(x) ((x) \* (x)).

**Asked in:** [December 2023](../../previous-papers/2023.md?id=december-2023) Q16.

## Examples

Try each one on paper first, then tap **Show the working**. 60 examples in 3 sets. They are original, not from past papers.

### 20 examples: Output of C: operators

The code is the inside of main(). Every program was compiled and run to get its output (64-bit GCC).

**1.** What does this print?

```c
int a = 7, b = 2;
printf("%d %d", a / b, a % b);
```

<details><summary>Show the working</summary>

- Integer division throws away the fraction. % gives the remainder.
- **Output:** `3 1`

</details>

**2.** What does this print?

```c
int a = 7, b = 2;
printf("%.1f", (float)a / b);
```

<details><summary>Show the working</summary>

- The cast changes a to float first, so the division keeps the fraction.
- **Output:** `3.5`

</details>

**3.** What does this print?

```c
int x = 5;
int y = x++ + 2;
printf("%d %d", x, y);
```

<details><summary>Show the working</summary>

- x++ uses the old value 5, then x becomes 6.
- **Output:** `6 7`

</details>

**4.** What does this print?

```c
int x = 5;
int y = ++x + 2;
printf("%d %d", x, y);
```

<details><summary>Show the working</summary>

- ++x changes x to 6 first, then uses it.
- **Output:** `6 8`

</details>

**5.** What does this print?

```c
printf("%d", 2 + 3 * 4 - 6 / 2);
```

<details><summary>Show the working</summary>

- × and ÷ first: 2 + 12 − 3.
- **Output:** `11`

</details>

**6.** What does this print?

```c
printf("%d", 5 & 3);
```

<details><summary>Show the working</summary>

- 101 AND 011 = 001.
- **Output:** `1`

</details>

**7.** What does this print?

```c
printf("%d %d", 5 | 3, 5 ^ 3);
```

<details><summary>Show the working</summary>

- 101 OR 011 = 111, and 101 XOR 011 = 110.
- **Output:** `7 6`

</details>

**8.** What does this print?

```c
printf("%d %d", 3 << 2, 40 >> 3);
```

<details><summary>Show the working</summary>

- Left shift by 2 multiplies by 4. Right shift by 3 divides by 8.
- **Output:** `12 5`

</details>

**9.** What does this print?

```c
printf("%d", ~5);
```

<details><summary>Show the working</summary>

- In 2’s complement, ~x = −x − 1.
- **Output:** `-6`

</details>

**10.** What does this print?

```c
int a = 0, b = 5;
if (a && b++) ;
printf("%d", b);
```

<details><summary>Show the working</summary>

- a is 0, so && stops at once and b++ never runs.
- **Output:** `5`

</details>

**11.** What does this print?

```c
int a = 1, b = 5;
if (a || b++) ;
printf("%d", b);
```

<details><summary>Show the working</summary>

- a is true, so || stops at once and b++ never runs.
- **Output:** `5`

</details>

**12.** What does this print?

```c
int a = 10;
printf("%d", a > 5 ? a * 2 : a / 2);
```

<details><summary>Show the working</summary>

- The condition is true, so the first choice is used.
- **Output:** `20`

</details>

**13.** What does this print?

```c
int a = 10, b = 20, c = 5;
printf("%d", a < b > c);
```

<details><summary>Show the working</summary>

- a < b gives 1. Then 1 > 5 is false, so 0.
- **Output:** `0`

</details>

**14.** What does this print?

```c
int a;
a = (3, 7, 9);
printf("%d", a);
```

<details><summary>Show the working</summary>

- The comma operator works from left to right and gives the last value.
- **Output:** `9`

</details>

**15.** What does this print?

```c
printf("%d %d", 5 == 5, 5 != 5);
```

<details><summary>Show the working</summary>

- True is 1 and false is 0.
- **Output:** `1 0`

</details>

**16.** What does this print?

```c
int a = 5;
a += a * 2;
printf("%d", a);
```

<details><summary>Show the working</summary>

- a = 5 + 10.
- **Output:** `15`

</details>

**17.** What does this print?

```c
printf("%d", 'A' + 2);
```

<details><summary>Show the working</summary>

- The code of 'A' is 65.
- **Output:** `67`

</details>

**18.** What does this print?

```c
printf("%c", 'a' + 3);
```

<details><summary>Show the working</summary>

- Three letters after a.
- **Output:** `d`

</details>

**19.** What does this print?

```c
printf("%d", (int)sizeof(char) + (int)sizeof(int));
```

<details><summary>Show the working</summary>

- 1 + 4 bytes on this machine. The size of int can differ on others.
- **Output:** `5`

</details>

**20.** What does this print?

```c
printf("%d", !5 + !0);
```

<details><summary>Show the working</summary>

- !5 is 0 and !0 is 1.
- **Output:** `1`

</details>

### 20 examples: Output of C: loops and conditions

Make a small table of the variables and go round by round.

**1.** What does this print?

```c
int i;
for (i = 0; i < 5; i++) printf("%d ", i);
```

<details><summary>Show the working</summary>

- i goes from 0 to 4. At 5 the loop stops.
- **Output:** `0 1 2 3 4`

</details>

**2.** What does this print?

```c
int i;
for (i = 0; i < 5; i++) ;
printf("%d", i);
```

<details><summary>Show the working</summary>

- The semicolon is an empty body. i is 5 after the loop.
- **Output:** `5`

</details>

**3.** What does this print?

```c
int i, s = 0;
for (i = 1; i <= 10; i++) s += i;
printf("%d", s);
```

<details><summary>Show the working</summary>

- 1 + 2 + … + 10 = 10 × 11 ÷ 2.
- **Output:** `55`

</details>

**4.** What does this print?

```c
int i = 10;
while (i > 0) { printf("%d ", i); i -= 3; }
```

<details><summary>Show the working</summary>

- 10, 7, 4, 1, then −2 stops it.
- **Output:** `10 7 4 1`

</details>

**5.** What does this print?

```c
int i = 5;
do { printf("%d ", i); i++; } while (i < 5);
```

<details><summary>Show the working</summary>

- A do-while body always runs at least once.
- **Output:** `5`

</details>

**6.** What does this print?

```c
int i;
for (i = 1; i <= 10; i++) { if (i % 3 == 0) continue; printf("%d ", i); }
```

<details><summary>Show the working</summary>

- continue skips the multiples of 3.
- **Output:** `1 2 4 5 7 8 10`

</details>

**7.** What does this print?

```c
int i;
for (i = 1; i <= 10; i++) { if (i * i > 30) break; }
printf("%d", i);
```

<details><summary>Show the working</summary>

- The first i with i² above 30 is 6.
- **Output:** `6`

</details>

**8.** What does this print?

```c
int i, j, c = 0;
for (i = 0; i < 4; i++) for (j = 0; j < 3; j++) c++;
printf("%d", c);
```

<details><summary>Show the working</summary>

- 4 × 3 rounds.
- **Output:** `12`

</details>

**9.** What does this print?

```c
int i, j;
for (i = 1; i <= 3; i++) { for (j = 1; j <= i; j++) printf("*"); printf("\n"); }
```

<details><summary>Show the working</summary>

- Row i has i stars.
- **Output:** `*` / `**` / `***` (a slash here means a new line)

</details>

**10.** What does this print?

```c
int n = 1234, r = 0;
while (n) { r = r * 10 + n % 10; n /= 10; }
printf("%d", r);
```

<details><summary>Show the working</summary>

- Take the last digit each time and put it on r. This turns the number round.
- **Output:** `4321`

</details>

**11.** What does this print?

```c
int n = 5, f = 1;
while (n > 1) f *= n--;
printf("%d", f);
```

<details><summary>Show the working</summary>

- 5 × 4 × 3 × 2 = 5!.
- **Output:** `120`

</details>

**12.** What does this print?

```c
int x = 2;
switch (x) { case 1: printf("A"); case 2: printf("B"); case 3: printf("C"); }
```

<details><summary>Show the working</summary>

- There is no break, so it falls through from case 2 to case 3.
- **Output:** `BC`

</details>

**13.** What does this print?

```c
int x = 7;
switch (x) { case 1: printf("A"); break; default: printf("D"); }
```

<details><summary>Show the working</summary>

- No case matches, so default runs.
- **Output:** `D`

</details>

**14.** What does this print?

```c
int x = 0;
if (x = 5) printf("yes"); else printf("no");
```

<details><summary>Show the working</summary>

- This is = and not ==. x becomes 5, which counts as true.
- **Output:** `yes`

</details>

**15.** What does this print?

```c
int a = 0, b = 1, i, t;
for (i = 0; i < 7; i++) { printf("%d ", a); t = a + b; a = b; b = t; }
```

<details><summary>Show the working</summary>

- Each number is the sum of the two before it: Fibonacci.
- **Output:** `0 1 1 2 3 5 8`

</details>

**16.** What does this print?

```c
int n = 36, c = 0, i;
for (i = 1; i <= n; i++) if (n % i == 0) c++;
printf("%d", c);
```

<details><summary>Show the working</summary>

- It counts the divisors: 1, 2, 3, 4, 6, 9, 12, 18, 36.
- **Output:** `9`

</details>

**17.** What does this print?

```c
int i, j;
for (i = 0, j = 10; i < j; i++, j--) ;
printf("%d %d", i, j);
```

<details><summary>Show the working</summary>

- They walk towards each other and meet at 5.
- **Output:** `5 5`

</details>

**18.** What does this print?

```c
int n = 13, c = 0;
while (n) { c += n & 1; n >>= 1; }
printf("%d", c);
```

<details><summary>Show the working</summary>

- It counts the 1 bits: 13 = 1101.
- **Output:** `3`

</details>

**19.** What does this print?

```c
int a = 48, b = 18, t;
while (b) { t = a % b; a = b; b = t; }
printf("%d", a);
```

<details><summary>Show the working</summary>

- Euclid’s method for the gcd: (48, 18), (18, 12), (12, 6), (6, 0).
- **Output:** `6`

</details>

**20.** What does this print?

```c
int i;
for (i = 1; i < 100; i *= 2) ;
printf("%d", i);
```

<details><summary>Show the working</summary>

- i = 1, 2, 4, …, 64, 128. The first value not below 100 is 128.
- **Output:** `128`

</details>

### 20 examples: Output of C: pointers, arrays, strings and functions

&x is the address of x. *p is the thing p points to.

**1.** What does this print?

```c
int x = 5, *p = &x;
*p = 9;
printf("%d", x);
```

<details><summary>Show the working</summary>

- p points to x, so changing &#42;p changes x.
- **Output:** `9`

</details>

**2.** What does this print?

```c
int a[] = {10, 20, 30, 40};
int *p = a;
printf("%d %d", *(p + 2), *p + 2);
```

<details><summary>Show the working</summary>

- &#42;(p + 2) is a[2]. &#42;p + 2 is a[0] + 2.
- **Output:** `30 12`

</details>

**3.** What does this print?

```c
int a[] = {10, 20, 30};
int *p = a;
printf("%d ", *p++);
printf("%d", *p);
```

<details><summary>Show the working</summary>

- &#42;p++ gives the old item, then moves p to the next one.
- **Output:** `10 20`

</details>

**4.** What does this print?

```c
int a[] = {10, 20, 30};
int *p = a;
printf("%d ", ++*p);
printf("%d", a[0]);
```

<details><summary>Show the working</summary>

- ++&#42;p adds 1 to the item. The pointer does not move.
- **Output:** `11 11`

</details>

**5.** What does this print?

```c
int a[] = {5, 6, 7, 8};
printf("%d %d", a[2], 2[a]);
```

<details><summary>Show the working</summary>

- a[2] means &#42;(a + 2), and 2[a] means &#42;(2 + a). They are the same.
- **Output:** `7 7`

</details>

**6.** What does this print?

```c
int a[5] = {1, 2};
printf("%d %d", a[1], a[4]);
```

<details><summary>Show the working</summary>

- Items that are not given become 0.
- **Output:** `2 0`

</details>

**7.** What does this print?

```c
int a[] = {3, 1, 4, 1, 5};
printf("%d", (int)(sizeof(a) / sizeof(a[0])));
```

<details><summary>Show the working</summary>

- Whole size ÷ size of one item = number of items.
- **Output:** `5`

</details>

**8.** What does this print?

```c
int a[2][3] = {1, 2, 3, 4, 5, 6};
printf("%d", a[1][0]);
```

<details><summary>Show the working</summary>

- The array is filled row by row, so row 1 starts with 4.
- **Output:** `4`

</details>

**9.** What does this print?

```c
int a[] = {1, 2, 3, 4, 5};
int *p = a, *q = a + 4;
printf("%d", (int)(q - p));
```

<details><summary>Show the working</summary>

- The difference of two pointers is counted in items, not in bytes.
- **Output:** `4`

</details>

**10.** What does this print?

```c
char s[] = "HELLO";
printf("%d %d", (int)strlen(s), (int)sizeof(s));
```

<details><summary>Show the working</summary>

- strlen does not count the ending '\0'. sizeof does.
- **Output:** `5 6`

</details>

**11.** What does this print?

```c
char s[] = "HELLO";
printf("%s", s + 2);
```

<details><summary>Show the working</summary>

- Printing starts from the third letter.
- **Output:** `LLO`

</details>

**12.** What does this print?

```c
char s[] = "HELLO";
s[2] = '\0';
printf("%s", s);
```

<details><summary>Show the working</summary>

- '\0' ends the string, so only two letters are left.
- **Output:** `HE`

</details>

**13.** What does this print?

```c
char *s = "NET";
while (*s) printf("%d ", *s++ - 'A');
```

<details><summary>Show the working</summary>

- Place of each letter, counting A as 0.
- **Output:** `13 4 19`

</details>

**14.** What does this print?

```c
printf("%d", strcmp("abc", "abc"));
```

<details><summary>Show the working</summary>

- strcmp gives 0 when the two strings are equal.
- **Output:** `0`

</details>

**15.** What does this print?

```c
void f(int x) { x = 100; }
int main() { int a = 5; f(a); printf("%d", a); }
```

<details><summary>Show the working</summary>

- C passes a copy, so a does not change.
- **Output:** `5`

</details>

**16.** What does this print?

```c
void f(int *x) { *x = 100; }
int main() { int a = 5; f(&a); printf("%d", a); }
```

<details><summary>Show the working</summary>

- The address is passed, so f changes the real a.
- **Output:** `100`

</details>

**17.** What does this print?

```c
int f(int n) { return n == 0 ? 0 : n % 10 + f(n / 10); }
int main() { printf("%d", f(2026)); }
```

<details><summary>Show the working</summary>

- It adds the digits: 6 + 2 + 0 + 2.
- **Output:** `10`

</details>

**18.** What does this print?

```c
int f() { static int c = 0; return ++c; }
int main() { f(); f(); printf("%d", f()); }
```

<details><summary>Show the working</summary>

- A static variable keeps its value between calls.
- **Output:** `3`

</details>

**19.** What does this print?

```c
void f(int n) { if (n > 0) { printf("%d ", n); f(n - 1); printf("%d ", n); } }
int main() { f(3); }
```

<details><summary>Show the working</summary>

- The first print happens on the way in, the second on the way back.
- **Output:** `3 2 1 1 2 3`

</details>

**20.** What does this print?

```c
#define SQ(x) x * x
int main() { printf("%d", SQ(2 + 3)); }
```

<details><summary>Show the working</summary>

- The macro only copies text: 2 + 3 &#42; 2 + 3. Put brackets round x to get 25.
- **Output:** `11`

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Tokens and types

Six kinds: keywords, identifiers, constants, strings, operators, punctuation. The lexer takes the **longest** match: `a+++b` is read as `a++ + b`.

| Type | Usual size | Note |
|---|---|---|
| char | 1 byte | Always exactly 1 |
| int | 4 | At least 2 by the standard |
| float, double | 4, 8 | – |
| pointer | 8 on 64-bit | The same for all object types in practice |

`sizeof` is an **operator**, worked out at compile time (except for variable-length arrays). So `sizeof(i++)` does not change i. **Signed with unsigned:** the signed value is converted, so `-1 > 1u` is **true**.

### Operators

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

### Control

`switch` **falls through** without `break`. `continue` in a `for` still runs the update step.

```c
for (i = 0; i < 5; i++);
    printf("%d", i);
```

The semicolon ends the loop, so it prints **5** once.

### Storage classes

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

### Pointers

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

### Strings

A string is a char array ending in `'\0'`. `char s[] = "NET"` has `sizeof` **4** and `strlen` **3**. `char *s = "NET"` points to a constant; changing it is undefined. `==` compares addresses; use `strcmp`, which gives 0 for equal.

### Structures and unions

| | struct | union |
|---|---|---|
| Members | All at once | **Share** one place |
| Size | Sum + padding | Largest member (rounded up) |

**Padding.** `struct { char a; int b; char c; }` takes 1 + 3 + 4 + 1 + 3 = **12** bytes. In the order `int, char, char` it takes **8**.

*Bit-fields* give a size in bits: `unsigned flag : 1;`.

### Functions and arguments

C passes **by value**. To change a caller's variable, pass its address: `swap(&a, &b)`.

**Recursion trace.** `void f(int n) { if (n > 0) { f(n - 1); printf("%d ", n); f(n - 1); } }` with f(3) prints **1 2 1 3 1 2 1**.

`int main(int argc, char *argv[])`: for `prog x y`, argc = **3** and argv[0] is the program name. All arguments are *strings*.

### Files

| Mode | If the file exists | If not |
|---|---|---|
| r | Read | NULL |
| w | **Empties it** | Creates |
| a | Adds at the end | Creates |
| r+, w+, a+ | As above, for reading and writing | As above |

`fgetc` returns `int`, so that EOF (−1) differs from every char. `feof` is true only **after** a read has failed. `fseek`, `ftell`, `rewind` move about.

### Preprocessor

It works on **text**, before the compiler.

```c
#define MAX(a, b) ((a) > (b) ? (a) : (b))
```

`MAX(i++, j)` may increase i **twice**. `#x` makes a string; `a##b` joins tokens. `#include "x.h"` looks in the current folder first. `#ifndef … #define … #endif` guards against double inclusion.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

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

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Loop and ++.* What does this program print?

```c
#include <stdio.h>
int main(void) {
    int i = 0, s = 0;
    while (i++ < 4)
        s += i;
    printf("%d %d", i, s);
    return 0;
}
```

- (A) 4 6
- (B) 4 10
- (C) 5 15
- (D) 5 10

<details><summary>Show answer</summary>

**(D)** 5 10

The test uses the old i and then adds 1, so the body sees i = 1, 2, 3, 4: the sum is 10. The last, failed test still adds 1, so i ends at 5.

</details>

**Q2.** *Array and pointer.* What does this program print?

```c
#include <stdio.h>
int main(void) {
    int a[] = {5, 10, 15, 20, 25};
    int *p = a + 1;
    printf("%d %d", *(p + 2), p[-1]);
    return 0;
}
```

- (A) 15 5
- (B) 20 10
- (C) 20 5
- (D) 25 5

<details><summary>Show answer</summary>

**(C)** 20 5

p points at 10. Two places further is 20. p[−1] means one place before p, which is 5.

</details>

**Q3.** *Macro.* What does this program print?

```c
#include <stdio.h>
#define DOUBLE(x) x + x
int main(void) {
    printf("%d", 3 * DOUBLE(4));
    return 0;
}
```

- (A) 12
- (B) 16
- (C) 24
- (D) 28

<details><summary>Show answer</summary>

**(B)** 16

The macro is pasted as text: 3 \* 4 + 4 = 16. With brackets, ((x) + (x)), the answer would be 24.

</details>

**Q4.** *Static.* What does this program print?

```c
#include <stdio.h>
int f(void) {
    static int n = 2;
    n = n * 2;
    return n;
}
int main(void) {
    f(); f();
    printf("%d", f());
    return 0;
}
```

- (A) 16
- (B) 4
- (C) 8
- (D) 2

<details><summary>Show answer</summary>

**(A)** 16

A static variable is set only once and keeps its value: 4, 8, 16.

</details>

**Q5.** *sizeof.* On a machine where int has 4 bytes, what does this program print?

```c
#include <stdio.h>
int main(void) {
    char s[] = "exam";
    int b[3][5];
    printf("%zu %zu", sizeof(s), sizeof(b) / sizeof(b[0]));
    return 0;
}
```

- (A) 4 3
- (B) 4 15
- (C) 5 3
- (D) 5 15

<details><summary>Show answer</summary>

**(C)** 5 3

The string has 4 letters and the hidden \0. b has 3 rows, and dividing by the size of one row gives 3.

</details>

**Q6.** *Declarations.* Match each declaration with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | `int *p[4];` | **I** | Function that returns a pointer to int |
| **B** | `int (*p)[4];` | **II** | Pointer to a function that returns int |
| **C** | `int *p(int);` | **III** | Array of 4 pointers to int |
| **D** | `int (*p)(int);` | **IV** | Pointer to an array of 4 ints |

Options:

- (A) A-I, B-IV, C-III, D-II
- (B) A-I, B-III, C-IV, D-II
- (C) A-III, B-I, C-IV, D-II
- (D) A-III, B-IV, C-I, D-II

<details><summary>Show answer</summary>

**(D)** A-III, B-IV, C-I, D-II

Brackets bind first. Without them, [ ] and ( ) are stronger than the star.

</details>

**Q7.** *Pointers.* Which operations are allowed on two pointers p and q into the same int array?

- **A.** p − q
- **B.** p + q
- **C.** p &lt; q
- **D.** p + 3

Options:

- (A) A, C and D only
- (B) A and C only
- (C) C and D only
- (D) A only

<details><summary>Show answer</summary>

**(A)** A, C and D only

Subtracting gives the number of items between them, and comparing is allowed. Adding two pointers has no meaning.

</details>

**Q8.** *Call by value.* Read the assertion and the reason, then choose.

- **Assertion A:** In C, a function can change the caller's int variable even if only the variable's value is passed.
- **Reason R:** C passes copies of the arguments to a function.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

The function gets a copy, so the original is safe. To change it, pass its address. A is false and R is true.

</details>

## Past papers

49 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 77, 78 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 8, 13, 54, 65, 68, 72 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 2, 5, 50, 53 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 3, 6, 9, 12, 27, 50, 54, 62, 76 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 11, 16, 78 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 31, 52, 69, 74, 83 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 4, 78 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 10 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 19, 20, 96, 98 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 2, 3 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 11, 12 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 14, 72 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 21, 22, 24 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 46, 48, 49, 51 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q13: Storage class with global visibility.
- Q15: X & (X − 1) for a power of 2.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q11: How is `*ptrdata++` evaluated?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q4: C union of a short and two chars, little-endian, bytes 5 and 2.
