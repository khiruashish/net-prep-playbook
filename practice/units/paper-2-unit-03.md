# Paper 2, Unit 3: questions on Programming Languages and Computer Graphics

[All question sets](../README.md) · [Lessons for this unit](../../beginner/unit-03.md)

40 questions in the order of the syllabus. They are original practice questions, **not** previous-year questions. Choose your answer first, then open the solution.

**Topics**

- 1. Language design and translation: Q1 to Q4
- 2. Data types and control: Q5 to Q8
- 3. Programming in C: Q9 to Q16
- 4. Object-oriented programming: Q17 to Q20
- 5. Programming in C++: Q21 to Q24
- 6. Web programming: Q25 to Q28
- 7. Graphics basics: Q29 to Q32
- 8. 2-D geometry and viewing: Q33 to Q36
- 9. 3-D graphics: Q37 to Q40

## 1. Language design and translation

[Read the lesson first](../../beginner/unit-03/01-language-design-and-translation.md)

**Q1.** *Paradigms.* Match each paradigm with a language.

| | List I | | List II |
|---|---|---|---|
| **A** | Imperative | **I** | Haskell |
| **B** | Object-oriented | **II** | Prolog |
| **C** | Functional | **III** | C |
| **D** | Logic | **IV** | Smalltalk |

Options:

- (A) A-III, B-I, C-IV, D-II
- (B) A-III, B-IV, C-I, D-II
- (C) A-IV, B-II, C-I, D-III
- (D) A-II, B-IV, C-I, D-III

<details><summary>Show answer</summary>

**(B)** A-III, B-IV, C-I, D-II

Many modern languages, such as Python, mix several paradigms.

</details>

**Q2.** *Binding times.* Order these from early to late binding.

- **A.** Value of a variable while running
- **B.** Type of a C variable at compile time
- **C.** Meaning of + is fixed when the language is designed
- **D.** Address of a library function at link time

Options:

- (A) C, B, D, A
- (B) A, C, D, B
- (C) A, B, D, C
- (D) C, D, A, B

<details><summary>Show answer</summary>

**(A)** C, B, D, A

Early binding is quick. Late binding is flexible.

</details>

**Q3.** *BNF.* ⟨n⟩ ::= ⟨d⟩ ∣ ⟨n⟩⟨d⟩ and ⟨d⟩ ::= 0 ∣ 1. What does ⟨n⟩ describe?

- (A) All binary words, including the empty one
- (B) Only 0 and 1
- (C) Only words of even length
- (D) All binary words with at least one digit

<details><summary>Show answer</summary>

**(D)** All binary words with at least one digit

The rule can be repeated, but it always starts with one digit.

</details>

**Q4.** *Interpreter.* Read the assertion and the reason, then choose.

- **Assertion A:** An interpreter is handy for trying out a program.
- **Reason R:** An interpreted program is usually faster than a compiled one.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

It starts at once, but it translates again while running, so it is usually slower.

</details>


## 2. Data types and control

[Read the lesson first](../../beginner/unit-03/02-data-types-and-control.md)

**Q5.** *Scope.* x is 1 globally. p() prints x. q() declares its own x = 2 and calls p(). What is printed with static and with dynamic scope?

- (A) 1 and 1
- (B) 2 and 2
- (C) 2 and 1
- (D) 1 and 2

<details><summary>Show answer</summary>

**(D)** 1 and 2

Static scope looks at the place where p is written. Dynamic scope looks at who called p.

</details>

**Q6.** *Parameter passing.* void f(x, y) { x = x + 1; y = y + x; } is called as f(a, a) with a = 2. What is a afterwards if both are passed **by reference**?

- (A) 6
- (B) 2
- (C) 3
- (D) 5

<details><summary>Show answer</summary>

**(A)** 6

x and y are both a: a becomes 3, then 3 + 3 = 6.

</details>

**Q7.** *Typing.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Static typing | **I** | The programmer asks for the change |
| **B** | Dynamic typing | **II** | Types are checked while running |
| **C** | Coercion | **III** | The language changes a type by itself |
| **D** | Cast | **IV** | Types are checked before running |

Options:

- (A) A-I, B-IV, C-III, D-II
- (B) A-IV, B-II, C-III, D-I
- (C) A-IV, B-I, C-II, D-III
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(B)** A-IV, B-II, C-III, D-I

Java is static, Python is dynamic.

</details>

**Q8.** *Types.* Which are composite (structured) types?

- **A.** Array
- **B.** Record (struct)
- **C.** Character
- **D.** List

Options:

- (A) B and D only
- (B) A, B and C only
- (C) A, B and D only
- (D) A only

<details><summary>Show answer</summary>

**(C)** A, B and D only

A scalar type holds a single value.

</details>


## 3. Programming in C

[Read the lesson first](../../beginner/unit-03/03-programming-in-c.md)

**Q9.** *Loop and ++.* What does this program print?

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

**Q10.** *Array and pointer.* What does this program print?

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

**Q11.** *Macro.* What does this program print?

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

**Q12.** *Static.* What does this program print?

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

**Q13.** *sizeof.* On a machine where int has 4 bytes, what does this program print?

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

**Q14.** *Declarations.* Match each declaration with its meaning.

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

**Q15.** *Pointers.* Which operations are allowed on two pointers p and q into the same int array?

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

**Q16.** *Call by value.* Read the assertion and the reason, then choose.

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


## 4. Object-oriented programming

[Read the lesson first](../../beginner/unit-03/04-object-oriented-programming.md)

**Q17.** *Ideas.* Match each idea with its example.

| | List I | | List II |
|---|---|---|---|
| **A** | Class | **I** | Opening the door |
| **B** | Object | **II** | One finished house |
| **C** | Method | **III** | A plan too general to build from |
| **D** | Abstract class | **IV** | The plan of a house |

Options:

- (A) A-I, B-II, C-III, D-IV
- (B) A-IV, B-II, C-I, D-III
- (C) A-I, B-II, C-IV, D-III
- (D) A-I, B-IV, C-II, D-III

<details><summary>Show answer</summary>

**(B)** A-IV, B-II, C-I, D-III

Making an object from a class is called instantiation.

</details>

**Q18.** *Inheritance.* Which are true?

- **A.** Multilevel: C inherits from B, and B from A
- **B.** Multiple: one class has two parents
- **C.** Java classes can have several parent **classes**
- **D.** A Java class can implement several interfaces

Options:

- (A) All of them
- (B) D only
- (C) A only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

Java avoids the diamond problem in this way.

</details>

**Q19.** *Has-a or is-a.* Which pair should use composition and not inheritance?

- (A) Car and Engine
- (B) Dog and Animal
- (C) Circle and Shape
- (D) Car and Vehicle

<details><summary>Show answer</summary>

**(A)** Car and Engine

A car **has** an engine. It is not a kind of engine.

</details>

**Q20.** *Data hiding.* Read the assertion and the reason, then choose.

- **Assertion A:** Data members are usually private.
- **Reason R:** Other code can then change them only through checked methods.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

A method can refuse a wrong value, such as a negative age.

</details>


## 5. Programming in C++

[Read the lesson first](../../beginner/unit-03/05-programming-in-c.md)

**Q21.** *Virtual call.* What does this program print?

```cpp
#include <iostream>
using namespace std;
class A { public:
    virtual void f() { cout << "A"; }
    void g() { cout << "a"; }
};
class B : public A { public:
    void f() { cout << "B"; }
    void g() { cout << "b"; }
};
int main() {
    A *p = new B;
    p->f(); p->g();
}
```

- (A) Bb
- (B) Ba
- (C) Aa
- (D) Ab

<details><summary>Show answer</summary>

**(B)** Ba

f is virtual, so the real object decides. g is not, so the type of the pointer decides.

</details>

**Q22.** *Reference.* What does this program print?

```cpp
#include <iostream>
using namespace std;
void change(int &x, int y) {
    x = x + y;
    y = 0;
}
int main() {
    int a = 4, b = 3;
    change(a, b);
    cout << a << b;
}
```

- (A) 40
- (B) 43
- (C) 73
- (D) 70

<details><summary>Show answer</summary>

**(C)** 73

a is passed by reference and becomes 7. b is copied and stays 3.

</details>

**Q23.** *Operators.* Which operators can **not** be overloaded in C++?

- **A.** :: (scope)
- **B.** . (member access)
- **C.** + (plus)
- **D.** ?: (conditional)

Options:

- (A) A only
- (B) A, B and D only
- (C) B and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(B)** A, B and D only

sizeof and .\* cannot be overloaded either.

</details>

**Q24.** *Exceptions.* What happens if an exception is thrown and no catch fits?

- (A) The compiler reports an error
- (B) The exception is ignored
- (C) The program is ended by terminate()
- (D) The function is started again

<details><summary>Show answer</summary>

**(C)** The program is ended by terminate()

catch(…) at the end would accept every exception.

</details>


## 6. Web programming

[Read the lesson first](../../beginner/unit-03/06-web-programming.md)

**Q25.** *HTML.* Match each tag with its use.

| | List I | | List II |
|---|---|---|---|
| **A** | `<a>` | **I** | Rows and columns |
| **B** | `<img>` | **II** | Link |
| **C** | `<form>` | **III** | Picture |
| **D** | `<table>` | **IV** | Input for the user |

Options:

- (A) A-IV, B-III, C-I, D-II
- (B) A-I, B-II, C-IV, D-III
- (C) A-II, B-III, C-I, D-IV
- (D) A-II, B-III, C-IV, D-I

<details><summary>Show answer</summary>

**(D)** A-II, B-III, C-IV, D-I

&lt;img> has no closing tag.

</details>

**Q26.** *GET and POST.* Which is true?

- (A) GET shows the form data in the address, POST sends them in the body
- (B) Both hide the data in the same way
- (C) POST shows the form data in the address
- (D) GET can be used only for pictures

<details><summary>Show answer</summary>

**(A)** GET shows the form data in the address, POST sends them in the body

So a password should never be sent with GET.

</details>

**Q27.** *XML.* Which rules must a well-formed XML document obey?

- **A.** There is exactly one root element
- **B.** Every opened tag is closed
- **C.** Tags may overlap
- **D.** Names in capital and small letters are different

Options:

- (A) A, B and D only
- (B) B, C and D only
- (C) D only
- (D) A only

<details><summary>Show answer</summary>

**(A)** A, B and D only

If it also follows its DTD or schema, it is **valid**.

</details>

**Q28.** *Servlet life.* Put the calls in the life of a servlet in order.

- **A.** service()
- **B.** init()
- **C.** destroy()
- **D.** doGet() or doPost()

Options:

- (A) D, A, B, C
- (B) B, D, A, C
- (C) B, A, D, C
- (D) B, C, A, D

<details><summary>Show answer</summary>

**(C)** B, A, D, C

init and destroy happen only once. service runs for each request.

</details>


## 7. Graphics basics

[Read the lesson first](../../beginner/unit-03/07-graphics-basics.md)

**Q29.** *Frame buffer.* How much memory does a screen of 1024 × 1024 pixels with 256 colours need?

- (A) 8 MB
- (B) 1 MB
- (C) 3 MB
- (D) 256 KB

<details><summary>Show answer</summary>

**(B)** 1 MB

256 colours need 8 bits = 1 byte. 1024 × 1024 bytes = 1 MB.

</details>

**Q30.** *Bresenham start.* A line goes from (1, 1) to (8, 5). What is the first decision value 2Δy − Δx?

- (A) −1
- (B) 8
- (C) 3
- (D) 1

<details><summary>Show answer</summary>

**(D)** 1

Δx = 7 and Δy = 4: 8 − 7 = 1.

</details>

**Q31.** *Display words.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Raster scan | **I** | The beam draws only the lines of the picture |
| **B** | Random scan | **II** | The beam goes over all rows |
| **C** | Resolution | **III** | Number of pixels |
| **D** | Refresh rate | **IV** | Pictures drawn in a second |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-II, B-III, C-I, D-IV
- (C) A-II, B-IV, C-III, D-I
- (D) A-IV, B-I, C-III, D-II

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-III, D-IV

Random scan is also called vector scan.

</details>

**Q32.** *Filling.* Which filling method starts from one inside point and paints until it meets a given **border colour**?

- (A) Edge fill
- (B) Boundary fill
- (C) Flood fill
- (D) Scan-line fill

<details><summary>Show answer</summary>

**(B)** Boundary fill

Flood fill instead replaces one **old colour** by a new one.

</details>


## 8. 2-D geometry and viewing

[Read the lesson first](../../beginner/unit-03/08-2-d-geometry-and-viewing.md)

**Q33.** *Matrices.* Match each change with its effect on (x, y).

| | List I | | List II |
|---|---|---|---|
| **A** | Translation | **I** | (x + a, y + b) |
| **B** | Scaling | **II** | (ax, by) |
| **C** | Shear in x | **III** | (y, x) |
| **D** | Reflection in y = x | **IV** | (x + ay, y) |

Options:

- (A) A-II, B-IV, C-I, D-III
- (B) A-I, B-IV, C-III, D-II
- (C) A-I, B-II, C-IV, D-III
- (D) A-IV, B-II, C-III, D-I

<details><summary>Show answer</summary>

**(C)** A-I, B-II, C-IV, D-III

With homogeneous coordinates all of them become a 3 × 3 matrix.

</details>

**Q34.** *Order matters.* The point (1, 0) is first moved by (2, 0) and then turned by 90° anticlockwise about the origin. Where is it?

- (A) (3, 0)
- (B) (−3, 0)
- (C) (2, 1)
- (D) (0, 3)

<details><summary>Show answer</summary>

**(D)** (0, 3)

After the move it is at (3, 0). The turn gives (0, 3). In the other order it would be (2, 1).

</details>

**Q35.** *Window to viewport.* The window goes from 0 to 10 and the viewport from 100 to 300 in x. Where does x = 4 land?

- (A) 180
- (B) 220
- (C) 80
- (D) 140

<details><summary>Show answer</summary>

**(A)** 180

100 + 4 × 200/10 = 180.

</details>

**Q36.** *Homogeneous coordinates.* Read the assertion and the reason, then choose.

- **Assertion A:** In graphics, points are often written with three numbers (x, y, 1).
- **Reason R:** Then translation, too, can be written as a matrix product.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

So a whole chain of changes becomes one single matrix.

</details>


## 9. 3-D graphics

[Read the lesson first](../../beginner/unit-03/09-3-d-graphics.md)

**Q37.** *Projections.* Match each kind with its rule.

| | List I | | List II |
|---|---|---|---|
| **A** | Orthographic | **I** | Parallel rays that meet the plane at a slant |
| **B** | Oblique | **II** | Rays meet the plane at a right angle |
| **C** | Perspective | **III** | All rays meet in one point |
| **D** | Isometric | **IV** | All three axes are shortened equally |

Options:

- (A) A-I, B-IV, C-III, D-II
- (B) A-II, B-III, C-I, D-IV
- (C) A-III, B-I, C-IV, D-II
- (D) A-II, B-I, C-III, D-IV

<details><summary>Show answer</summary>

**(D)** A-II, B-I, C-III, D-IV

The first two and the isometric view are parallel projections.

</details>

**Q38.** *Bézier curves.* Which are true?

- **A.** The curve starts at the first control point
- **B.** It stays inside the convex hull of its points
- **C.** It always goes through all control points
- **D.** Moving one point changes the whole curve

Options:

- (A) A, B and C only
- (B) A, B and D only
- (C) A, C and D only
- (D) All of them

<details><summary>Show answer</summary>

**(B)** A, B and D only

With B-splines, moving one point changes only a part of the curve.

</details>

**Q39.** *Light.* Match each part of the light with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Ambient | **I** | Same everywhere, from all sides |
| **B** | Diffuse | **II** | Bright spot that depends on the viewer |
| **C** | Specular | **III** | Light gets weaker with distance |
| **D** | Attenuation | **IV** | Depends on the angle of the light only |

Options:

- (A) A-IV, B-II, C-I, D-III
- (B) A-I, B-III, C-IV, D-II
- (C) A-I, B-IV, C-II, D-III
- (D) A-IV, B-III, C-II, D-I

<details><summary>Show answer</summary>

**(C)** A-I, B-IV, C-II, D-III

The Phong model adds the first three.

</details>

**Q40.** *Shading quality.* Order these from the simplest to the best looking.

- **A.** Gouraud shading
- **B.** Phong shading
- **C.** Flat shading

Options:

- (A) C, A, B
- (B) B, A, C
- (C) B, C, A
- (D) C, B, A

<details><summary>Show answer</summary>

**(A)** C, A, B

Flat uses one colour for each face, Gouraud blends colours, and Phong blends the normals.

</details>

---

[Previous: Unit 2](paper-2-unit-02.md) · [Next: Unit 4](paper-2-unit-04.md)
