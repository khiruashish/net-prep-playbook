# Unit 3 from zero: Programming Languages and Computer Graphics

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/03-programming-languages-graphics.md)

This unit has 9 lessons and 90 detailed sub-topics.

**Practise the whole unit:** [40 questions in the same order](../practice/units/paper-2-unit-03.md).

## [1. Language design and translation](unit-03/01-language-design-and-translation.md)

How languages are designed and turned into machine steps: models, binding, virtual computers

- Language models and programming environments
- Binding times
- Syntax: BNF and EBNF
- Stages in translation
- Formal translation models

## [2. Data types and control](unit-03/02-data-types-and-control.md)

Kinds of data, and how a program chooses and repeats: abstraction, inheritance, subprograms

- Data objects, variables and constants
- Scalar types and how they are stored
- Composite types
- Type equivalence, conversion and coercion
- Scope: static and dynamic, worked
- Parameter passing, worked
- Strong, weak, static and dynamic typing
- Implicit conversion order

## [3. Programming in C](unit-03/03-programming-in-c.md)

Variables, operators, loops, functions, arrays, pointers, structures, files, command-line arguments

- Tokens, identifiers and keywords
- Data types and storage classes
- Operators and precedence
- Control statements
- Functions and recursion
- Pointers and arrays
- Strings
- Structures and unions
- Files and command-line arguments
- The preprocessor
- Bit tricks
- How \*p++ is read
- Union bytes and byte order
- Tracing loops
- Pointer puzzles, worked
- typedef and arrays of functions
- Counting recursive calls
- Struct padding, the comma, and moving in files
- Number styles, freeing memory and logical errors

## [4. Object-oriented programming](unit-03/04-object-oriented-programming.md)

Building programs from objects that hold data and actions: class, object, encapsulation, polymorphism

- Class, object and instantiation
- Inheritance, with a picture
- Abstract classes and interfaces
- Polymorphism: two kinds
- Association, aggregation and composition
- Java points that papers like
- == and equals() in Java

## [5. Programming in C++](unit-03/05-programming-in-c.md)

C with objects: constructors, overloading, templates, inheritance, virtual functions, exceptions

- A small C++ class, line by line
- Order of constructors and destructors
- Virtual functions and abstract classes
- Overloading rules
- Templates and the STL
- Exceptions
- Streams, files and multifile programs
- Facts about C++ often asked
- Which swap works?
- Constructor facts, and copy constructors
- File modes, protected inheritance and explicit
- Ways to make a string in C++

## [6. Web programming](unit-03/06-web-programming.md)

Making web pages: HTML, DHTML, XML, scripting, Java, servlets, applets

- A complete small web page
- CSS and the DOM
- XML, DTD and schema
- Scripting: client side and server side
- Java, applets and servlets
- JavaScript scope and closures
- HTML alignment, and CSS and XML facts
- Java web names and useful HTML tags

## [7. Graphics basics](unit-03/07-graphics-basics.md)

Drawing on a screen dot by dot: raster and random scan, line, circle and ellipse drawing, filling

- Display devices and monitors
- Input devices
- DDA and Bresenham, step by step
- Midpoint circle, step by step
- Filling shapes
- Refresh rate, aspect ratio and memory
- Side effects of scan conversion
- Segments and GKS
- Aspect ratio, bitmap and pixmap
- Colour and screen words

## [8. 2-D geometry and viewing](unit-03/08-2-d-geometry-and-viewing.md)

Move, turn and resize shapes with matrices; window to viewport; clipping lines and polygons

- Transformation matrices
- Reflection and shear
- Composite transformations, worked
- The viewing pipeline
- Line clipping, worked (Cohen-Sutherland)
- Polygon clipping, worked (Sutherland-Hodgman)
- Recognising a transformation from its matrix
- Pivot point, fixed point and mirror line
- Scaling around a point; how many corners after clipping?
- Which clipping method is for what?

## [9. 3-D graphics](unit-03/09-3-d-graphics.md)

Curves, surfaces, 3-D transforms, projection, and hiding surfaces you cannot see

- Polygon and quadric surfaces
- 3-D transformations
- Bézier curves, worked
- B-spline curves and continuity
- Projections
- Visible surface detection
- Illumination and shading
- Painter's algorithm and back faces
- Quadric surface equations
- The middle of a Bézier curve; what projections keep
- Which point hides another?
