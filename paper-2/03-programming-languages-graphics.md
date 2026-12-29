# Unit 3: Programming Languages and Computer Graphics

[Paper 2](README.md)

## Topics

| Topic | Practice questions | Asked in past papers |
|---|---|---|
| [1. Language design and translation](unit-03/01-language-design-and-translation.md) | 6 | 2 |
| [2. Data types and control](unit-03/02-data-types-and-control.md) | 4 | 5 |
| [3. Programming in C](unit-03/03-programming-in-c.md) | 8 | 53 |
| [4. Object-oriented programming](unit-03/04-object-oriented-programming.md) | 4 | 9 |
| [5. Programming in C++](unit-03/05-programming-in-cpp.md) | 5 | 27 |
| [6. Web programming](unit-03/06-web-programming.md) | 5 | 21 |
| [7. Graphics basics](unit-03/07-graphics-basics.md) | 6 | 20 |
| [8. 2-D geometry and viewing](unit-03/08-2-d-geometry-and-viewing.md) | 5 | 21 |
| [9. 3-D graphics](unit-03/09-3-d-graphics.md) | 7 | 18 |

The last column counts questions in 19 papers, December 2016 to June 2026.

## Revision notes

The whole unit in short form. Use it after 1 day, 7 days and 30 days.

### Syllabus checklist

- [ ] Language design and translation: paradigms, translation, binding, virtual computers
- [ ] Elementary data types: type checking, conversion
- [ ] Programming in C: tokens, operators, control, functions, storage classes, arrays, pointers, structures, unions, strings, files, preprocessor, command-line arguments
- [ ] Object-oriented programming: classes, objects, inheritance, polymorphism, overloading, abstraction
- [ ] C++: constructors, destructors, operator overloading, virtual functions, templates, exceptions, STL
- [ ] Web programming: HTML, DHTML, CSS, XML, scripting, servlets, applets
- [ ] Computer graphics: displays, primitives, line, circle and ellipse algorithms, filling
- [ ] 2D transformations and viewing, clipping
- [ ] 3D representation, surfaces, projections, visible surface detection
- [ ] Further topics named in the official syllabus (section 2.10)

Compared with the official UGC NET syllabus PDF (code 87) on 26 December 2026.

### Concept notes

#### Language design

| Paradigm | Idea | Examples |
|---|---|---|
| Imperative / procedural | Commands change state | C, Fortran |
| Object-oriented | Objects with data and behaviour | C++, Java, Smalltalk |
| Functional | Evaluation of functions, little or no change of state | Lisp, Haskell |
| Logic | Facts and rules | Prolog |
| Scripting | Glue and automation, usually dynamic | Python, JavaScript |

**Compiler:** translates the program before running it. **Interpreter:** executes statement by statement. Java uses both: bytecode plus a virtual machine with JIT.

**Binding time:** language design (meaning of +), compile (type in C), link (library function), load (static address), **run time** (value, stack address, dynamic dispatch). Early binding gives efficiency; late binding gives flexibility.

**Parameter passing**

| Method | What is passed |
|---|---|
| Value | Copy of the value |
| Reference | Address; change affects the caller |
| Value-result (copy-in copy-out) | Copied in, then copied back at return |
| Name | The expression, re-evaluated at every use |
| Need | Like name, but evaluated at most once |

**Scope:** *static* follows program text; *dynamic* follows the chain of calls.

**Typing:** *static* (compile time) vs *dynamic* (run time); *strong* (mistakes are not silently ignored) vs *weak*. **Coercion** is implicit conversion, **cast** is explicit. *Name equivalence* needs the same type name; *structural equivalence* needs the same structure.

**Activation record:** return address, parameters, local variables, control (dynamic) link, access (static) link.

#### C essentials

**Storage classes**

| Class | Lifetime | Scope | Default value |
|---|---|---|---|
| auto | Block | Block | Garbage (indeterminate) |
| register | Block | Block | Garbage; address cannot be taken |
| static (local) | Whole program | Block | 0 |
| extern | Whole program | Global | 0 |

**Operator precedence (high to low):** postfix `() [] -> . ++ --`; unary `! ~ ++ -- * & sizeof`; `* / %`; `+ -`; `<< >>`; relational; `== !=`; `&`; `^`; `|`; `&&`; `||`; `?:`; assignment; comma. Unary, conditional and assignment operators associate right to left.

`&&` and `||` **short-circuit**.

**Undefined behaviour:** `i = i++ + ++i;` has no defined answer. Do not guess such outputs in real code.

**Pointers and arrays**

- `a[i]` is `*(a + i)`. Adding 1 to a pointer moves by the size of the pointed type.
- An array name converts to a pointer to its first element in most expressions, but not for `sizeof` and `&`. In a function parameter, `int a[]` really is `int *a`.
- `int *p[5]`: array of 5 pointers. `int (*p)[5]`: pointer to an array of 5. `int *f()`: function returning a pointer. `int (*f)()`: pointer to a function.
- `const int *p`: value cannot be changed through p. `int *const p`: p itself cannot change.
- Row-major address of A[i][j] = base + (i × columns + j) × size.

**malloc** gives uninitialised memory, **calloc** zeroes it, **realloc** resizes, **free** releases. Problems: memory leak, dangling pointer, double free.

**struct** members have separate storage (padding possible). **union** members share it; its size is at least the largest member.

**Strings** end with `'\0'`. `strlen("NET")` is 3; `sizeof("NET")` is 4.

**Macros** are textual. `#define SQ(x) x*x` makes `SQ(2+3)` into `2+3*2+3 = 11`. Write `((x)*(x))`.

**Files:** `fopen` modes r, w (truncates), a, r+, w+, a+. `fseek`, `ftell`, `rewind`, `feof`.

`main(int argc, char *argv[])`: argv[0] is normally the program name.

#### OOP and C++

- **Encapsulation:** data and functions together with controlled access. **Abstraction:** show essentials. **Inheritance:** reuse and specialise. **Polymorphism:** one interface, many forms.

| Overloading | Overriding |
|---|---|
| Same scope, different parameters | Derived class, same signature |
| Compile time | Run time if `virtual` |

**Access after inheritance**

| Base member | public inheritance | protected | private |
|---|---|---|---|
| public | public | protected | private |
| protected | protected | protected | private |
| private | not accessible | not accessible | not accessible |

- **Constructors:** base first, then members in declaration order, then derived body. **Destructors** run in reverse.
- A constructor cannot be virtual. A base class used polymorphically needs a **virtual destructor**.
- **Pure virtual** function: `virtual void f() = 0;` makes the class **abstract** (no objects).
- **Diamond problem:** solved with `virtual` base classes.
- **Cannot be overloaded:** `.`, `.*`, `::`, `?:`, `sizeof`. Overloading does not change precedence or number of operands.
- `=`, `[]`, `()`, `->` must be overloaded as members.
- **Friend** function: not a member but can use private members. Friendship is not inherited, symmetric or transitive.
- **static** member: one copy for the class; a static function has no `this`.
- **Shallow copy** copies pointers; **deep copy** copies the pointed data. A **copy constructor** takes a reference to avoid endless recursion.
- **Templates:** generic code resolved at compile time. **Exceptions:** try, throw, catch; `catch(...)` catches everything and must be last.
- **STL:** containers (vector, list, map), iterators, algorithms. `map` is ordered, usually a red-black tree; `unordered_map` uses hashing.

#### Web programming

| Technology | Role |
|---|---|
| HTML | Structure of the page |
| CSS | Appearance. Inline > internal/external by usual priority; id is more specific than class, class than element |
| JavaScript | Behaviour in the browser |
| DHTML | HTML + CSS + script + DOM |
| XML | User-defined tags to describe data; case-sensitive, one root, properly nested |
| DTD / XML Schema | Define valid structure. Schema is itself XML and has data types |
| XSLT | Transforms XML |
| AJAX | Updates part of a page asynchronously |
| Servlet | Java on the **server**: `init()`, `service()`, `destroy()` |
| JSP | HTML with Java; becomes a servlet |
| Applet | Java in the browser, now obsolete: `init`, `start`, `paint`, `stop`, `destroy` |

*Well-formed* XML follows syntax. *Valid* XML also follows its DTD or schema.

**GET** puts data in the URL, may be cached. **POST** puts it in the body. A **session** is stored at the server; a **cookie** in the browser.

#### Graphics basics

| Raster display | Random (vector) display |
|---|---|
| Draws line by line over the whole screen | Draws only the lines needed |
| Good for realistic shading | Good for line drawings |
| Jagged edges (aliasing) | Smooth lines |

**Frame buffer** size = width × height × bits per pixel. CRT colour: *beam penetration* (few colours) or *shadow mask*. **Aspect ratio** is width to height.

**Colour:** RGB is additive (light); CMY is subtractive (ink); C = 1 − R. HSV is user-friendly.

#### Line, circle, fill

**DDA line:** steps = max(|Δx|, |Δy|); add Δx/steps and Δy/steps. Uses floating point and rounding.

**Bresenham line** (0 ≤ m ≤ 1) uses only integers:

- p₀ = 2Δy − Δx
- If p < 0: plot (x + 1, y), p += 2Δy
- Else: plot (x + 1, y + 1), p += 2Δy − 2Δx

**Midpoint circle** (radius r): start (0, r), p₀ = 1 − r (integer form).

- If p < 0: next (x + 1, y), p += 2x_new + 1
- Else: next (x + 1, y − 1), p += 2x_new + 1 − 2y_new

Compute one **octant** and use **8-way symmetry**. An ellipse has 4-way symmetry and two regions.

**Filling:** *boundary fill* stops at a boundary colour; *flood fill* replaces an interior colour; *scan-line* fills between edge intersections. 4-connected or 8-connected.

#### 2D transformations

With column vectors P' = M·P in **homogeneous coordinates** (x, y, 1):

```text
Translation        Scaling            Rotation (anticlockwise)
|1 0 tx|           |sx 0  0|          |cos -sin 0|
|0 1 ty|           |0  sy 0|          |sin  cos 0|
|0 0 1 |           |0  0  1|          |0    0   1|
```

- Reflection in the x-axis: (x, −y). In y = x: (y, x). In the origin: (−x, −y).
- x-shear: x' = x + sh·y.
- About a fixed point: translate to origin, transform, translate back. For column vectors, the matrix applied *first* is on the **right**.
- Homogeneous coordinates let translation be written as multiplication.
- **Commute:** translation-translation, rotation-rotation (2D, same centre), scaling-scaling, uniform scaling-rotation. In general, rotation and translation do not commute.

**Window** is what to show (world); **viewport** is where to show it (device).

#### Clipping

**Cohen-Sutherland:** 4-bit code (top, bottom, right, left; the bit order depends on the book). Both codes 0000: accept. Bitwise AND ≠ 0: reject. Otherwise clip and test again.

**Liang-Barsky:** parametric, fewer intersection calculations. **Sutherland-Hodgman:** clips a polygon against one edge at a time; may join parts wrongly for concave polygons. **Weiler-Atherton** handles concave polygons.

#### 3D graphics

**Projection**

| Parallel | Perspective |
|---|---|
| Projectors are parallel | Projectors meet at a centre |
| Keeps relative size | Distant objects look smaller |
| Orthographic; oblique (cavalier: full depth, cabinet: half depth) | 1, 2 or 3 vanishing points |

*Isometric* is an orthographic projection with equal angles to the three axes.

**Representation:** polygon mesh, constructive solid geometry, octree, sweep, fractals.

**Bezier curve:** n + 1 control points give degree **n**; passes through the first and last points; lies inside the **convex hull**; every control point has *global* effect. **B-spline:** degree independent of the number of points; *local* control.

**Hidden surface removal**

| Method | Space | Note |
|---|---|---|
| Back-face removal | Object | Tests the normal against the view |
| **Z-buffer** | Image | Depth for each pixel; simple, extra memory |
| Painter's (depth sort) | Mixed | Draw far to near |
| BSP tree | Object | Good for a changing viewpoint |
| Warnock (area subdivision) | Image | Divide and conquer |
| Scan-line | Image | |

**Shading:** *flat* (one intensity for each polygon), *Gouraud* (interpolates intensities), *Phong* (interpolates **normals**, better highlights, slower). **Phong illumination:** ambient + diffuse (Lambert, N·L) + specular ((R·V)ⁿ).

#### Further topics named in the official syllabus

**Syntax:** usually written in **BNF** (`<exp> ::= <exp> + <term> | <term>`) or EBNF with `{ }` for repetition and `[ ]` for options. **Semantics** may be *operational*, *denotational* or *axiomatic* (Hoare triples {P} S {Q}).

**Stages in translation:** *analysis* (lexical, syntactic, semantic) and *synthesis* (optimisation, code generation, linking). **Formal translation models:** regular grammars and finite automata for tokens, context-free grammars and pushdown automata for structure, attribute grammars for meaning.

**Virtual computer:** the machine a programmer appears to have, made of hardware plus software layers (for example the JVM). **Programming environment:** editor, compiler, debugger, libraries, version control.

**Types and objects:** a *data object* has attributes (type, size), value, location and lifetime. *Scalar* types: numeric, character, Boolean, enumeration, pointer. *Composite* types: string, array, record, union, set, file.

**C++ streams and files:** `cin`, `cout`, `cerr`; `ifstream` reads, `ofstream` writes, `fstream` both. Modes: `ios::in`, `out`, `app`, `ate`, `binary`, `trunc`. `seekg/tellg` for reading, `seekp/tellp` for writing.

**Multifile programs:** declarations go in a header with include guards; definitions go in source files. `extern` declares a variable defined elsewhere; a file-level `static` name is private to its file.

**Event handling:** the program registers a *listener* that runs when an event such as a click occurs. Java: source object, event object, listener interface (`ActionListener`). JavaScript: `addEventListener`; events *bubble* from the inner to the outer element.

**Java:** platform-independent bytecode, automatic garbage collection, single inheritance of classes with several interfaces, no explicit pointers.

**Graphics input devices:** mouse, tablet, light pen, joystick, trackball, touch panel, data glove. *Logical* classes: locator, stroke, string, valuator, choice, pick. Modes: request, sample, event.

**Midpoint ellipse** (radii rx, ry), first quadrant, start (0, ry):

- Region 1 (|slope| < 1): p₀ = ry² − rx²·ry + rx²/4; step in x.
- Change when 2ry²x ≥ 2rx²y.
- Region 2: p₀ = ry²(x + ½)² + rx²(y − 1)² − rx²ry²; step in y.

**Viewing pipeline (2D):** modelling coordinates, world, viewing, normalised, device. **3D:** modelling, world, viewing, projection, normalised device, viewport.

**3D transformations** use 4 × 4 matrices. Rotation about z changes x and y and leaves z fixed. For an *arbitrary axis*: translate to the origin, align the axis with a coordinate axis, rotate, undo the alignment, translate back.

**Quadric surfaces:** sphere x² + y² + z² = r², ellipsoid, torus (strictly a quartic, usually taught together). **Bezier and B-spline surfaces:** tensor products of curves using a grid of control points; an (m + 1) × (n + 1) grid gives degree m by n for Bezier.

**Spline continuity:** C⁰ (joined), C¹ (equal first derivatives), C² (equal second derivatives). G¹ needs only the same tangent *direction*.

**3D clipping:** against a view volume, a box for parallel and a frustum for perspective projection; the Cohen-Sutherland code grows to **6 bits**.

### Comparison to remember

| Bezier | B-spline |
|---|---|
| Global control | Local control |
| Degree = points − 1 | Degree chosen separately |

### Formulas

- Cubic Bezier: P(t) = (1−t)³P₀ + 3t(1−t)²P₁ + 3t²(1−t)P₂ + t³P₃
- Window to viewport scale: sx = viewport width / window width
- Perspective (centre at origin, plane z = d): x' = xd/z, y' = yd/z

### Solved examples

**1. Pointer arithmetic.**

```c
int a[] = {10, 20, 30, 40};
int *p = a + 1;
printf("%d %d", *(p + 1), p[-1]);
```
p points to 20. Output: **30 10**.

**2. Static variable.**

```c
int f(void) { static int s = 0; return ++s; }
```
Three calls return **1, 2, 3** because s keeps its value.

**3. Bresenham** from (2, 3) to (7, 6): Δx = 5, Δy = 3, p₀ = 1. Points: (2,3), p=1; (3,4), p=1+6−10=−3; (4,4), p=3; (5,5), p=−1; (6,5), p=5; (7,6).

**4. Midpoint circle, r = 5.** p₀ = −4: (1,5), p = −4+3 = −1; (2,5), p = −1+5 = 4; (3,4), p = 4+7−8 = 3; (4,3). Stop as x ≥ y.

**5. Rotation.** (3, 1) by 90° anticlockwise about the origin: (−y, x) = **(−1, 3)**.

**6. Rotation about a point.** (4, 2) by 90° about (1, 1): shift (3, 1), rotate (−1, 3), shift back **(0, 4)**.

**7. Frame buffer.** 1280 × 1024 at 24 bits: 1280 × 1024 × 3 = 3,932,160 bytes = **3.75 MB**.

**8. Bezier.** P₀ (0,0), P₁ (2,4), P₂ (4,0), quadratic, t = 0.5: ¼P₀ + ½P₁ + ¼P₂ = **(2, 2)**.

**9. Cohen-Sutherland.** Endpoint codes 1001 and 0101. AND = 0001 ≠ 0: **trivially rejected**.

**10. Array address.** Row-major int A[10][20], base 1000, 4 bytes, A[2][3]: 1000 + (40 + 3) × 4 = **1172**.

### Common traps

- `sizeof` of an array parameter gives the pointer size.
- `char *s = "abc"` must not be modified; `char s[] = "abc"` can be.
- Call by value-result may differ from reference if two parameters are aliases.
- Without `virtual`, the *pointer's* type decides which function is called.
- Valid XML must be well-formed, but not every well-formed document is valid.
- Gouraud interpolates colours, Phong shading interpolates normals. Phong *illumination* is a different thing.

### Memory aids

- Z-buffer = image space, needs memory.
- **G**ouraud: **G**rades of colour. **P**hong: **P**erpendiculars (normals).

### Quick revision

- Constructors: base to derived. Destructors: derived to base.
- Pure virtual function makes a class abstract.
- `.`, `.*`, `::`, `?:`, `sizeof` cannot be overloaded.
- Bresenham: integers only. DDA: floating point.
- First transformation is the rightmost matrix (column vectors).
- Cavalier 1, cabinet ½.
- Bezier with n + 1 points: degree n.

## Unit test

25 original questions on the whole unit. Give yourself 30 minutes. They are not previous-year questions.

**Q1.** What is the output?

```c
int x = 5;
int f(int *p, int q) { *p = *p + 2; q = q * 2; return q; }
int main(void) { int y = f(&x, x); printf("%d %d", x, y); }
```

- (A) 7 14
- (B) 7 10
- (C) 5 10
- (D) 5 14

**Q2.** With #define CUBE(a) a\*a\*a, the value of CUBE(1+2) is

- (A) 11
- (B) 27
- (C) 7
- (D) 9

**Q3.** The declaration int (\*p)[10]; means that p is

- (A) An array of 10 pointers to integers
- (B) A pointer to an array of 10 integers
- (C) A pointer to a function with 10 parameters
- (D) A function returning a pointer

**Q4.** Which operator cannot be overloaded in C++?

- (A) []
- (B) <<
- (C) ->
- (D) ::

**Q5.** A class in C++ becomes abstract when it has

- (A) A private data member
- (B) Only static members
- (C) At least one pure virtual function
- (D) A virtual destructor with a body

**Q6.** B is a base class and D derives from it. When a D object is created and destroyed, the order is

- (A) D constructor, B constructor, B destructor, D destructor
- (B) B constructor, D constructor, B destructor, D destructor
- (C) D constructor, B constructor, D destructor, B destructor
- (D) B constructor, D constructor, D destructor, B destructor

**Q7.** **Assertion (A):** A base class used through base pointers should have a virtual destructor.<br>
**Reason (R):** Deleting a derived object through a base pointer without one gives undefined behaviour and usually skips the derived destructor.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

**Q8.** **Assertion (A):** Every well-formed XML document is valid.<br>
**Reason (R):** A valid XML document must follow its DTD or schema as well as being well-formed.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

**Q9.** In call by name, an argument is

- (A) Copied back at the end
- (B) Evaluated once before the call
- (C) Passed as an address only
- (D) Re-evaluated each time the parameter is used

**Q10.** A variable of storage class static declared in a function has

- (A) Block scope and block lifetime
- (B) Program scope and block lifetime
- (C) File scope and block lifetime
- (D) Block scope and program lifetime

**Q11.** The union { int i; double d; char c[10]; } on a machine with 4-byte int and 8-byte, 8-aligned double normally has size

- (A) 16
- (B) 8
- (C) 10
- (D) 22

**Q12.** For the line from (1, 1) to (9, 5), the initial decision parameter in Bresenham's algorithm is

- (A) -4
- (B) 4
- (C) 8
- (D) 0

**Q13.** The point (2, 5) is rotated by 90° anticlockwise about the origin. The result is

- (A) (-2, -5)
- (B) (-2, 5)
- (C) (-5, 2)
- (D) (5, -2)

**Q14.** Which pair of 2D transformations does NOT commute in general?

- (A) Two translations
- (B) Two rotations about the origin
- (C) Uniform scaling and rotation about the origin
- (D) Translation and rotation about the origin

**Q15.** A Bezier curve defined by 5 control points has degree

- (A) 3
- (B) 5
- (C) 6
- (D) 4

**Q16.** A line's endpoint codes are 0001 and 0100 in Cohen-Sutherland clipping. The line

- (A) Needs further testing
- (B) Is trivially rejected
- (C) Is a single point
- (D) Is trivially accepted

**Q17.** Match the method with its description.<br>
I. Z-buffer, II. Painter's algorithm, III. Gouraud, IV. Phong shading<br>
a. Interpolates intensity, b. Stores depth per pixel, c. Interpolates normals, d. Draws from back to front

- (A) I-b, II-a, III-d, IV-c
- (B) I-d, II-b, III-a, IV-c
- (C) I-b, II-d, III-a, IV-c
- (D) I-b, II-d, III-c, IV-a

**Q18.** The frame buffer for a 1024 × 512 display with 16 bits per pixel needs

- (A) 512 KB
- (B) 1 MB
- (C) 8 MB
- (D) 2 MB

**Q19.** Which statement about the C expression a && b is correct?

- (A) The result is the value of b
- (B) b is not evaluated if a is zero
- (C) Both are always evaluated
- (D) b is evaluated first

**Q20.** Scaling a shape by factors (2, 3) about the origin multiplies its area by

- (A) 6
- (B) 5
- (C) 2.5
- (D) 36

**Q21.** In a cabinet projection, lines perpendicular to the projection plane are drawn at

- (A) Full length
- (B) Half their length
- (C) Zero length
- (D) Double length

**Q22.** The servlet life-cycle method called once when the servlet is loaded is

- (A) service()
- (B) doGet()
- (C) init()
- (D) destroy()

**Q23.** Which statements are correct?<br>
I. Friendship in C++ is inherited.<br>
II. A static member function has no this pointer.<br>
III. A constructor cannot be virtual.

- (A) I and II only
- (B) I, II and III
- (C) I and III only
- (D) II and III only

**Q24.** In a row-major array int A[8][6] with base address 200 and 4-byte integers, the address of A[3][2] is

- (A) 280
- (B) 220
- (C) 304
- (D) 276

**Q25.** Which language is primarily associated with the logic paradigm?

- (A) Haskell
- (B) Smalltalk
- (C) C
- (D) Prolog

### Answer key

<details>
<summary>Show answers</summary>

1. **(B)** x is changed through the pointer to 7. The copy q was 5 before the call body, so 10 is returned.
2. **(C)** It expands to 1+2\*1+2\*1+2 = 1+2+2+2 = 7. Brackets would be needed for 27.
3. **(B)** The brackets bind \* to p first. Without them, p would be an array of pointers.
4. **(D)** Scope resolution cannot be overloaded, nor can ., .\*, ?: and sizeof.
5. **(C)** Such a class cannot be instantiated. An ordinary virtual function does not make it abstract.
6. **(D)** The base must exist before the derived part; destruction reverses the order.
7. **(A)** The risk in R is exactly why the destructor is declared virtual.
8. **(D)** Validity needs more than well-formedness, so A is false.
9. **(D)** Evaluation before the call is by value, copying back is value-result and an address is by reference.
10. **(D)** It is visible only in the block but keeps its value between calls.
11. **(A)** The largest member needs 10 bytes, and alignment to 8 rounds this up to 16. The value 22 adds the members, as in an unpadded struct.
12. **(D)** 2Δy - Δx = 8 - 8 = 0.
13. **(C)** (x, y) goes to (-y, x). The clockwise result is (5, -2).
14. **(D)** Rotating after a shift also rotates the shift. The other pairs always commute.
15. **(D)** Degree is one less than the number of control points.
16. **(A)** The codes are not both 0000 and their AND is 0000, so neither trivial case applies.
17. **(C)** Z-buffer and painter's find visible surfaces; Gouraud and Phong shade polygons.
18. **(B)** 2¹⁰×2⁹×2 bytes = 2²⁰ bytes. The value 8 MB confuses bits with bytes.
19. **(B)** It short-circuits, and its result is 0 or 1.
20. **(A)** The area is multiplied by the determinant, 2×3 = 6.
21. **(B)** Full length is used in a cavalier projection. Zero occurs in an orthographic view.
22. **(C)** service() is called for each request, and it calls doGet() or doPost().
23. **(D)** Friendship is neither inherited nor transitive, so I is false.
24. **(A)** 200 + (3×6+2)×4 = 280. Column-major gives 200+(2×8+3)×4 = 276.
25. **(D)** Haskell is functional, C procedural and Smalltalk object-oriented.

</details>
