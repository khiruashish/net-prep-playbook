# Unit 3 from zero: Programming Languages and Computer Graphics

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/03-programming-languages-graphics.md)

## Language design and translation

*How languages are designed and turned into machine steps: models, binding, virtual computers*

A **program** is a set of instructions. People write it in a **high-level language** such as C or Java. The machine understands only 0s and 1s, so it must be translated.

- A **compiler** translates the whole program first, then you run it. Like translating a full book.
- An **interpreter** translates and runs line by line. Like a live translator.

**Language styles (paradigms):**

- **Imperative / procedural:** give steps in order (C).
- **Object-oriented:** objects with data and actions (C++, Java).
- **Functional:** build answers from functions (Lisp, Haskell).
- **Logic:** state facts and rules, then ask questions (Prolog).

**Syntax** is the grammar of the language. **Semantics** is the meaning. "The chair ate Monday" has correct syntax and no sensible meaning.

**Binding** means fixing a property, such as a variable's type or address. **Static binding** happens before running. **Dynamic binding** happens while running.

A **virtual computer** is a machine imagined in software. Java programs run on the Java Virtual Machine, so the same program runs on many systems.

Good languages are clear, consistent, easy to read, reliable, portable and cheap to use.

**Worked example.** Find the binding times for "int x = 5" as a local variable in C: the type int is bound at compile time. The memory address of a local x is bound at run time, when the function starts.

**Exam tip.** Early binding is usually faster. Late binding is more flexible.

**Quick check.** Which shows errors one line at a time as it runs?

<details>
<summary>Show the answer</summary>

An interpreter.

</details>

## Data types and control

*Kinds of data, and how a program chooses and repeats: abstraction, inheritance, subprograms*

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

## Programming in C

*Variables, operators, loops, functions, arrays, pointers, structures, files, command-line arguments*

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

## Object-oriented programming

*Building programs from objects that hold data and actions: class, object, encapsulation, polymorphism*

**Object-oriented programming** builds a program from **objects**. An object has data and actions. A **class** is the plan, and an object is the thing made from it. "Car" is a class; your own car is an object.

Four main ideas:

- **Encapsulation:** keep data and its actions together, and protect the data. An ATM lets you use buttons but not touch the cash box.
- **Abstraction:** show only what is needed. You drive without knowing how the engine works.
- **Inheritance:** a new class takes features from an old one. ElectricCar is a kind of Car.
- **Polymorphism:** the same name, different behaviour. "Speak" makes a dog bark and a cat meow.

**Access levels:** **private** (only inside the class), **protected** (also in child classes), **public** (everywhere).

**Types of inheritance:** single, multiple (two parents), multilevel (grandparent to parent to child), hierarchical (many children) and hybrid.

**Overloading** is the same function name with different inputs, chosen when compiling. **Overriding** is a child replacing the parent's version, chosen when running.

**Message passing** means one object asking another to do something by calling its method.

**Worked example.** Class Account has a private balance and public actions deposit() and withdraw(). Nobody can set the balance directly, so a rule such as "no negative balance" is always checked.

**Exam tip.** "Is-a" means inheritance (a dog is an animal). "Has-a" means composition (a car has an engine).

**Quick check.** Which idea hides the inner working and shows only the use?

<details>
<summary>Show the answer</summary>

Abstraction.

</details>

## Programming in C++

*C with objects: constructors, overloading, templates, inheritance, virtual functions, exceptions*

**C++** is C with classes added. Input uses cin and output uses cout.

- **Constructor:** a function with the class's own name that runs when an object is made. It has no return type. Types: default, parameterised and copy.
- **Destructor:** ~ClassName(). It runs when the object ends and cleans up. It takes no arguments, so it cannot be overloaded.
- **Function overloading:** add(int, int) and add(float, float) can live together.
- **Operator overloading:** give + a meaning for your own class. These cannot be overloaded: ::, ., .\*, ?: and sizeof.
- **Inline function:** the code is placed where it is called, to save time.
- **Friend function:** an outsider allowed to see private data.
- **Reference:** int &r = x gives x a second name.

**Virtual function:** decides at run time which version to use, based on the real object. A **pure virtual function** (= 0) has no body and makes the class **abstract**, so you cannot create objects of it.

**Templates** write one function for many types. **Exceptions:** risky code goes in try, throw reports a problem, and catch handles it.

**Worked example.** Base \*p = new Child(); p->show(); If show is virtual, Child's version runs. If not, Base's version runs.

**Order:** the parent's constructor runs first, then the child's. Destructors run in reverse.

**Exam tip.** In the **diamond problem**, two parents share one grandparent, so its data comes twice. A **virtual base class** fixes this.

**Quick check.** Can you create an object of a class with a pure virtual function?

<details>
<summary>Show the answer</summary>

No. It is abstract.

</details>

## Web programming

*Making web pages: HTML, DHTML, XML, scripting, Java, servlets, applets*

A **web page** is a text file that a browser turns into what you see.

- **HTML** gives the structure using **tags**: &lt;h1> is a heading, &lt;p> a paragraph, &lt;a href="..."> a link, &lt;img> a picture, &lt;table> a table and &lt;form> a form.
- **CSS** gives the look: colours, fonts, spacing.
- **JavaScript** gives actions, such as checking a form. It runs in the browser.
- **DHTML** is HTML + CSS + JavaScript used together so that a page can change after it loads.

**XML** stores and carries data using tags that you invent, such as &lt;student>&lt;name>Ravi&lt;/name>&lt;/student>. HTML shows data and XML describes it. XML is **well-formed** if every tag is closed and nested properly. It is **valid** if it also matches a rule file (**DTD** or schema).

**Client side** runs in your browser. **Server side** runs on the far computer.

- **Applet:** a small Java program that ran inside the browser (now outdated, but in the syllabus). Its life: init, start, paint, stop, destroy.
- **Servlet:** a Java program on the server that answers requests. Its life: init, service, destroy.
- **JSP** and **ASP:** pages with code that the server runs first.

**Worked example.** A login form: HTML draws the boxes, JavaScript checks they are not empty, and a servlet on the server checks the password in the database.

**Exam tip.** GET puts data in the web address, so it can be seen and saved. POST puts it in the request body.

**Quick check.** Is &lt;b>&lt;i>Hi&lt;/b>&lt;/i> well-formed XML?

<details>
<summary>Show the answer</summary>

No. The tags cross. The inner tag must close first.

</details>

## Graphics basics

*Drawing on a screen dot by dot: raster and random scan, line, circle and ellipse drawing, filling*

A screen is a grid of tiny dots called **pixels**. **Computer graphics** decides which dots to light.

- **Raster scan:** draws row by row from the top, like reading a page. Used in normal screens.
- **Random (vector) scan:** draws only the lines needed, like a pen.

**Frame buffer** is the memory holding the colour of each pixel.

**Worked example.** A 1024 × 768 screen with 24 bits per pixel: 1024 × 768 × 3 bytes = 2,359,296 bytes = 2.25 MB.

**Drawing a line:** a true line passes between dots, so we choose the nearest ones.

- **DDA:** steps along and adds the slope each time. It uses decimals and rounding.
- **Bresenham:** uses only whole numbers, so it is faster. It keeps a decision value: for a gentle slope, p₀ = 2Δy − Δx.

**Worked example.** Line from (2,2) to (6,4), DDA: Δx = 4, Δy = 2, slope 0.5. Before rounding: (2,2), (3,2.5), (4,3), (5,3.5), (6,4).

**Circle:** the **midpoint algorithm** finds only one eighth of the circle, then mirrors it 8 ways. Starting value: p₀ = 1 − r. An **ellipse** is mirrored 4 ways.

**Filling shapes:** **scan-line fill** fills between edges, row by row. **Boundary fill** spreads until it meets the border colour. **Flood fill** replaces one old colour.

**Anti-aliasing** softens the jagged edges ("staircase" look) by using in-between shades.

**Exam tip.** Resolution is the number of pixels. Aspect ratio is width to height.

**Quick check.** Why is Bresenham preferred to DDA?

<details>
<summary>Show the answer</summary>

It uses only whole-number addition, so it is faster and has no rounding error build-up.

</details>

## 2-D geometry and viewing

*Move, turn and resize shapes with matrices; window to viewport; clipping lines and polygons*

**Transformation** means moving or changing a shape by changing its points.

- **Translation (move):** x′ = x + tx, y′ = y + ty.
- **Scaling (resize):** x′ = x·sx, y′ = y·sy.
- **Rotation by θ, anticlockwise about the origin:** x′ = x cos θ − y sin θ, y′ = x sin θ + y cos θ.
- **Reflection (mirror):** about the x-axis, (x, y) becomes (x, −y).
- **Shear (slant):** x′ = x + shx·y.

**Worked example.** Rotate (1, 0) by 90°: x′ = 0, y′ = 1. The point moves to (0, 1).

**Homogeneous coordinates** write (x, y) as (x, y, 1). Then every change, even a move, becomes a 3 × 3 matrix, and several can be multiplied into one. Order matters: moving and then rotating is not the same as rotating and then moving.

To rotate about any point: move it to the origin, rotate, and move back.

**Window to viewport:** the **window** is the part of the world you choose to see. The **viewport** is where it appears on screen.

**Clipping** cuts away what is outside the window.

- **Cohen-Sutherland (lines):** gives each end a 4-bit code. Both codes 0000: keep. AND of the codes not 0000: throw away. Otherwise cut and check again.
- **Liang-Barsky (lines):** uses line equations and does less work.
- **Sutherland-Hodgman (polygons):** clips against one window edge at a time. It works well for convex shapes. **Weiler-Atherton** also handles concave ones.

**Exam tip.** Two rotations add up: R(30°) then R(60°) is R(90°).

**Quick check.** Both ends of a line are to the left of the window. What happens?

<details>
<summary>Show the answer</summary>

Both codes share the "left" bit, so the AND is not 0000 and the line is rejected.

</details>

## 3-D graphics

*Curves, surfaces, 3-D transforms, projection, and hiding surfaces you cannot see*

3-D graphics adds depth, called z. Points become (x, y, z), and matrices become 4 × 4.

**Projection** turns 3-D into a flat picture:

- **Parallel projection:** lines stay parallel and sizes stay true. Used in engineering drawings. **Orthographic** looks straight on; **oblique** looks at a slant.
- **Perspective projection:** far things look smaller, as with railway tracks that seem to meet at a **vanishing point**. It looks real.

**Worked example.** Eye at the origin, screen at distance d = 2, point (4, 6, 8): x′ = x·d/z = 1, y′ = 6 × 2/8 = 1.5.

**Curves** are drawn from a few **control points**.

- **Bézier curve:** n + 1 points give degree n. It passes through the first and last points, and stays inside the convex hull of the points. Moving one point changes the whole curve.
- **B-spline curve:** the degree does not depend on the number of points. Moving one point changes only a nearby part (**local control**).

**Hidden surface removal** avoids drawing what is behind something else.

- **Z-buffer:** for each pixel, keep the colour of the nearest surface. Simple; needs extra memory.
- **Back-face removal:** skip faces that point away from you.
- **Painter's algorithm:** draw far things first, then nearer ones over them.
- **BSP tree** and **scan-line** methods sort the surfaces.

**Shading:** **Gouraud** blends colours across a face; **Phong** blends directions, giving better shine.

**Exam tip.** Z-buffer is an image-space method. Back-face removal is an object-space method.

**Quick check.** A Bézier curve has 4 control points. What is its degree?

<details>
<summary>Show the answer</summary>

3 (cubic).

</details>

[Previous unit](unit-02.md) · [Next unit](unit-04.md)
