# Programming in C++

[Back to Unit 3 lessons](../unit-03.md) · [Detailed notes for this unit](../../paper-2/03-programming-languages-graphics.md)

*C with objects: constructors, overloading, templates, inheritance, virtual functions, exceptions*

**In this lesson:** the basics; A small C++ class, line by line; Order of constructors and destructors; Virtual functions and abstract classes; Overloading rules; Templates and the STL; Exceptions; Streams, files and multifile programs; Facts about C++ often asked; Which swap works?; Constructor facts, and copy constructors; File modes, protected inheritance and explicit; Ways to make a string in C++.

**Exam weight:** 27 questions in 12 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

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

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q64.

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

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q11; [December 2023](../../previous-papers/sessions/december-2023.md) Q10; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q29, Q48.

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

## Facts about C++ often asked

- **Operators that cannot be overloaded:** :: . .\* ?: sizeof typeid.
- **Static member function:** has no **this** pointer, so it can use only static members directly.
- **Friend function:** not a member; may use private data. Friendship is not inherited and not mutual.
- A **member function** can use all members of its class, private ones too.
- **virtual** functions: must be members, cannot be static, are chosen by the real object. A constructor cannot be virtual.
- **Virtual base class:** one shared copy of a grandparent.
- **Templates:** the compiler makes a separate version for each type used.
- You can pass variables, constants, functions (as pointers) and structures to a function, but not a header file.
- Overloaded functions become separate functions with changed names (**name mangling**).

**Right to left:** unary operators, ?:, assignment. **Left to right:** most others, including [ ] and ->.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q11, Q12, Q14; [November 2017](../../previous-papers/november-2017-paper-2.md) Q12, Q13, Q14, Q15; [December 2019](../../previous-papers/sessions/december-2019.md) Q71; [December 2024](../../previous-papers/sessions/december-2024.md) Q64.

## Which swap works?

```cpp
void s1(int a, int b)   { int t = a; a = b; b = t; }     // no: copies
void s2(int *a, int *b) { int t = *a; *a = *b; *b = t; } // yes: s2(&x, &y)
void s3(int &a, int &b) { int t = a; a = b; b = t; }     // yes: s3(x, y)
void s4(int *a, int *b) { int *t = a; a = b; b = t; }    // no: swaps copied pointers
```

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q5; [December 2018](../../previous-papers/sessions/december-2018.md) Q47; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q42.

## Constructor facts, and copy constructors

- Same name as the class; no return type, not even void.
- Called by itself when an object is made.
- Can be overloaded; **cannot** be virtual; not inherited in the ordinary way, but the child calls the parent's.
- It need not be public: a private one is used for the Singleton pattern.

**The copy constructor** runs when a new object is made from another: Box b = a; when an object is passed by value; and often when it is returned.

**Abstract class:** class A { public: virtual void show() = 0; }; You need both **virtual** and **= 0**.

**Static data member:** one copy shared by all objects. **sizeof an object:** its data members (plus padding and a hidden vtable pointer), not its functions.

**With a virtual destructor,** deleting a child through a parent pointer prints: parent constructor, child constructor, child destructor, parent destructor.

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q48; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q23; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q62, Q64, Q67; [June 2026](../../previous-papers/sessions/june-2026.md) Q80.

## File modes, protected inheritance and explicit

| Mode | Meaning |
|---|---|
| ios::in, ios::out | Read, write |
| ios::app | Always write at the end |
| ios::ate | Go to the end on opening |
| ios::trunc | Empty the file first |
| ios::binary | Raw bytes |
| ios::nocreate (old) | Fail if the file is missing |

**Inheritance and access:**

| In the base | public | protected | private inheritance |
|---|---|---|---|
| public | public | protected | private |
| protected | protected | protected | private |
| private | Hidden | Hidden | Hidden |

So with protected inheritance, an **object** of the child cannot use the base class's public parts from outside.

**explicit** before a constructor stops silent conversion. Write it only inside the class, not again at the outside definition.

A **friend** can use private data, but is not a member.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q15; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q11; [December 2023](../../previous-papers/sessions/december-2023.md) Q87; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q70.

## Ways to make a string in C++

| Code | Result |
|---|---|
| string a; | Empty |
| string b("hi"); | hi |
| string c(b); | A copy of b: hi |
| string d{'a'}; | a |
| string e(3, 'x'); | xxx |
| string f{65, 'a'}; | Aa: a **list** of two letters, and 65 is the code of A |

**Round or curly brackets?** With ( ) the two values mean "how many" and "which letter". With { } they are the letters themselves.

Some books call string s{7} an error, because 7 is not a letter. Compilers of today accept it and use the character with the code 7. In an exam, follow the book's rule.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q47.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q11: What cannot be passed to a C++ function?
- Q12: How does C++ treat overloaded functions?
- Q14: Operator that cannot be overloaded.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q12: Which C++ operator associates left to right?
- Q13: What can a member function always access?
- Q14: Which is *not* correct for virtual functions?
- Q15: Which statement on C++ templates is not correct?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q5: Which of three C++ swap functions really swaps?

---

[Previous: Object-oriented programming](../unit-03/04-object-oriented-programming.md) · [Next: Web programming](../unit-03/06-web-programming.md)
