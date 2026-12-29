# Practice: Programming in C

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-03/03-programming-in-c.md)

8 original questions, about 10 minutes. They are not previous-year questions.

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

- (A) 5 15
- (B) 5 10
- (C) 4 6
- (D) 4 10

<details><summary>Show answer</summary>

**(B)** 5 10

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
- (B) 25 5
- (C) 20 5
- (D) 20 10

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

- (A) 24
- (B) 28
- (C) 12
- (D) 16

<details><summary>Show answer</summary>

**(D)** 16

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

- (A) 5 15
- (B) 5 3
- (C) 4 3
- (D) 4 15

<details><summary>Show answer</summary>

**(B)** 5 3

The string has 4 letters and the hidden \0. b has 3 rows, and dividing by the size of one row gives 3.

</details>

**Q6.** *Declarations.* Match each declaration with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | `int *p[4];` | **I** | Pointer to an array of 4 ints |
| **B** | `int (*p)[4];` | **II** | Array of 4 pointers to int |
| **C** | `int *p(int);` | **III** | Pointer to a function that returns int |
| **D** | `int (*p)(int);` | **IV** | Function that returns a pointer to int |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-II, B-I, C-IV, D-III
- (C) A-II, B-IV, C-I, D-III
- (D) A-IV, B-I, C-II, D-III

<details><summary>Show answer</summary>

**(B)** A-II, B-I, C-IV, D-III

Brackets bind first. Without them, [ ] and ( ) are stronger than the star.

</details>

**Q7.** *Pointers.* Which operations are allowed on two pointers p and q into the same int array?

- **A.** p − q
- **B.** p + q
- **C.** p &lt; q
- **D.** p + 3

Options:

- (A) A, C and D only
- (B) B, C and D only
- (C) C and D only
- (D) All of them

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

---

[Next set: Regular languages](08-regular-languages.md)
