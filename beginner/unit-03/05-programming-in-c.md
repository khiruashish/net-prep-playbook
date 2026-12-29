# Programming in C++

[Back to Unit 3 lessons](../unit-03.md) · [Detailed notes for this unit](../../paper-2/03-programming-languages-graphics.md)

*C with objects: constructors, overloading, templates, inheritance, virtual functions, exceptions*

**In this lesson:** the basics; A small C++ class, line by line; Order of constructors and destructors; Virtual functions and abstract classes; Overloading rules; Templates and the STL; Exceptions; Streams, files and multifile programs.

## The basics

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

## A small C++ class, line by line

```cpp
class Box {
    int w;                          // private by default
public:
    Box(int x = 1) : w(x) {}        // constructor
    Box(const Box &b) : w(b.w) {}   // copy constructor
    ~Box() {}                       // destructor
    Box operator+(const Box &b) { return Box(w + b.w); }
    int get() const { return w; }
};
Box a(2), b(3), c = a + b;          // c.get() is 5
```

In a class, members are private by default. In a struct, they are public.

## Order of constructors and destructors

```cpp
struct A { A(){cout<<"A";} ~A(){cout<<"a";} };
struct B : A { B(){cout<<"B";} ~B(){cout<<"b";} };
int main(){ B x; }                  // prints ABba
```

The parent is built first and removed last, like putting on socks before shoes.

## Virtual functions and abstract classes

```cpp
struct Base  { virtual void show(){ cout << "Base"; } virtual ~Base(){} };
struct Child : Base { void show() override { cout << "Child"; } };
Base *p = new Child();
p->show();                          // Child
delete p;                           // correct only with a virtual destructor
```

Each class with virtual functions has a table of addresses, the **vtable**. Each object keeps a hidden pointer to it. Constructors cannot be virtual; destructors can.

## Overloading rules

Two functions may share a name if their parameters differ in number or type. A different **return type alone is not enough**. Default arguments can cause an unclear call: with f(int) and f(int, int = 0), the call f(5) is an error.

A **conversion operator** such as operator int() turns an object into an int.

## Templates and the STL

```cpp
template <class T>
T big(T a, T b) { return a > b ? a : b; }
big(3, 7);        // int version
big(2.5, 1.5);    // double version
```

The **Standard Template Library** has **containers** (vector, list, map, set), **iterators** (pointers that walk through them) and **algorithms** (sort, find).

## Exceptions

```cpp
try {
    if (d == 0) throw "Cannot divide by zero";
    cout << n / d;
} catch (const char *m) { cout << m; }
  catch (...) { cout << "Some other error"; }
```

The first matching catch runs. **catch(...)** catches everything, so it must be last. While leaving, destructors of local objects run; this is **stack unwinding**.

## Streams, files and multifile programs

cin, cout and cerr are **streams**. For files use ifstream (read), ofstream (write) and fstream (both).

A large program has a **header file** (.h) with declarations and **source files** (.cpp) with code. **Include guards** (#ifndef … #endif) stop a header being read twice. A **namespace** keeps names from clashing.

---

[Previous: Object-oriented programming](../unit-03/04-object-oriented-programming.md) · [Next: Web programming](../unit-03/06-web-programming.md)
