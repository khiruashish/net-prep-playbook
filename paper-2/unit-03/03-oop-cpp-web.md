# Object orientation, C++ and web programming

[Back to Unit 3](../03-programming-languages-graphics.md)

**Syllabus covered:** class; object; instantiation; inheritance; encapsulation; abstract class; polymorphism; C++ (functions, virtual functions, constructors, overloading, templates, exceptions, streams, multifile programs); HTML; DHTML; XML; scripting; Java; servlets; applets.

## The four ideas

| Idea | In one line |
|---|---|
| Encapsulation | Data and methods together, details hidden |
| Abstraction | Show what, not how |
| Inheritance | A new class extends an old one: "is a" |
| Polymorphism | One name, many behaviours |

| | Compile-time (static) | Run-time (dynamic) |
|---|---|---|
| By | Overloading, templates | **Overriding** |
| Chosen from | Types of the arguments | Real type of the object |

## C++ and Java

| Point | C++ | Java |
|---|---|---|
| Methods virtual by default | **No** | Yes |
| Multiple class inheritance | Yes | No (interfaces instead) |
| Operator overloading | Yes | No |
| Memory | Destructor, `delete`, smart pointers | Garbage collector |
| Generic code | Templates: one copy for each type | Generics: type erasure |
| Default access in a class | private | package |

In C++ `struct` and `class` differ only in the default: public for struct, private for class.

### Access and inheritance

| Base member | public inheritance | protected | private |
|---|---|---|---|
| public | public | protected | private |
| protected | protected | protected | private |
| private | **not accessible** | not accessible | not accessible |

### Constructors and destructors

- Same name as the class, no return type. **A constructor cannot be virtual.** A destructor can.
- **Order:** base constructor first, then members in the order of *declaration*, then the own body. Destructors run in the **reverse** order.
- **Copy constructor:** `T(const T&)`. It must take a *reference*, or it would call itself for ever. It is used for `T b = a;`, for passing by value and for returning.
- **Shallow copy** copies only the pointer, so two objects free the same memory. A class that owns memory needs its own copy constructor, assignment and destructor (*rule of three*).
- `T b = a;` calls the **copy constructor**; `b = a;` for an existing b calls the **assignment**.

### Virtual functions

```cpp
class A { public: virtual void f() { cout << "A"; }  void g() { cout << "a"; } };
class B : public A { public: void f() { cout << "B"; }  void g() { cout << "b"; } };
A* p = new B();
p->f();   // B: virtual, the object decides
p->g();   // a: not virtual, the pointer type decides
```

```mermaid
flowchart LR
  P[p] --> O["B object: vptr, data"] --> V["vtable of B: f → B::f"]
```

- **Pure virtual:** `virtual void f() = 0;` makes the class **abstract**. It has no objects, but pointers to it are allowed.
- **Virtual destructor:** needed if you delete a derived object through a base pointer.
- **Object slicing:** `A a = b;` cuts off the B part.

### The diamond

```mermaid
classDiagram
  Person <|-- Student
  Person <|-- Teacher
  Student <|-- Assistant
  Teacher <|-- Assistant
```

Assistant gets *two* Persons. **Virtual inheritance** (`class Student : virtual public Person`) keeps one.

### Overloading

**Cannot be overloaded:** `::`, `.`, `.*`, `?:`, `sizeof`. New operators, precedence and number of operands cannot be changed. `=`, `()`, `[]`, `->` must be members. A **friend** can see private data; friendship is not inherited, not mutual and not transitive. Functions cannot differ in *return type only*.

`++x` is `operator++()`, and `x++` is `operator++(int)`.

### Templates, exceptions, files

- `template <class T> T big(T a, T b) { return a > b ? a : b; }`. `big(3, 4.5)` fails, since T is not clear.
- `try`, `catch`, `throw`. `catch (...)` catches everything. Put derived classes **before** base classes. While an exception travels up, local objects are destroyed (*stack unwinding*). C++ has no `finally`.
- **Streams:** `ifstream`, `ofstream`, `fstream`. Modes: `ios::app`, `ios::binary`.
- **Multifile:** declarations in `.h`, definitions in `.cpp`; `extern` for shared variables.
- **inline** is a request. **static** members belong to the class.

## Web programming

```mermaid
sequenceDiagram
  participant B as Browser
  participant S as Web container
  participant D as Database
  B->>S: GET /students
  S->>D: Query
  D->>S: Rows
  S->>B: HTML or JSON
  Note over B: CSS styles it, JavaScript reacts
```

| | HTML | XML |
|---|---|---|
| Purpose | **Show** data | **Carry** data |
| Tags | Fixed | You define them |
| Case, closing | Relaxed | Strict |

**DHTML** = HTML + CSS + JavaScript + DOM, so the page changes without a reload. It is a combination, not a language.

**HTML points.** Block elements (`div`, `p`) and inline (`span`, `a`). GET puts data in the URL and can be bookmarked; POST puts it in the body. HTML5 added `video`, `canvas`, `section`, `localStorage`.

**CSS priority:** inline > id > class > element. **Box model:** content, padding, border, margin.

**JavaScript:** dynamic types. `==` converts types and `===` does not: `"5" == 5` is true, `"5" === 5` is false. `typeof null` is `"object"`.

**Scripting:** client side (JavaScript) or server side (PHP, JSP, Node.js). Validate again on the server, because the client can be bypassed.

### Java for the web

| | Applet | Servlet |
|---|---|---|
| Runs in | Browser (now removed from use) | Server |
| Life | init, start, paint, stop, destroy | **init** (once), **service** (each request), **destroy** (once) |

One servlet object serves many threads, so instance variables are not thread-safe. Spring MVC's `DispatcherServlet` is a servlet. **JSP** is translated into a servlet. **Session tracking:** cookies, URL rewriting, hidden fields, `HttpSession`. **JDBC steps:** driver, connection, statement, execute, result set, close.

**Java points for the exam**

- `String` is immutable; `StringBuilder` is not.
- `final` class: no subclass. `final` method: no override. `finally`: always runs. `finalize`: deprecated.
- *Checked* exceptions (IOException) must be handled; *unchecked* ones (RuntimeException) need not.
- `static`, `private` and `final` methods are not overridden.

## Check yourself

1. In which order are the destructors of a base and a derived object called?
2. Why must a copy constructor take a reference?
3. Class A has a non-virtual f, B : A redefines it. `A* p = new B; p->f();` Whose f runs?
4. How many times is `init` of a servlet called for 100 requests?

<details>
<summary>Show answers</summary>

1. **Derived first**, then base.
2. By value, it would need a copy, which calls itself again without end.
3. **A's**.
4. **Once**.

</details>
