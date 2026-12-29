# Object-oriented programming

[Back to Unit 3 lessons](../unit-03.md) · [Detailed notes for this unit](../../paper-2/03-programming-languages-graphics.md)

*Building programs from objects that hold data and actions: class, object, encapsulation, polymorphism*

**In this lesson:** the basics; Class, object and instantiation; Inheritance, with a picture; Abstract classes and interfaces; Polymorphism: two kinds; Association, aggregation and composition; Java points that papers like; == and equals() in Java.

**Exam weight:** 9 questions in 5 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## Class, object and instantiation

Making an object from a class is called **instantiation**. In memory, each object has its own data, but all share one copy of the functions.

```java
class Account {
    private double balance = 0;
    void deposit(double amt) { if (amt > 0) balance += amt; }
    double getBalance() { return balance; }
}
Account a = new Account();   // instantiation
a.deposit(500);
```

A **static** member belongs to the class, not to an object: one copy for all.

## Inheritance, with a picture

```mermaid
flowchart BT
  Car --> Vehicle
  Bike --> Vehicle
  ElectricCar --> Car
```

Read the arrow as "is a kind of". ElectricCar gets everything from Car and Vehicle and adds a battery. Inheritance saves repeated code, but too many levels make it hard to follow.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q46.

## Abstract classes and interfaces

"Shape" has an area, but you cannot work it out until you know which shape. So Shape is **abstract**: it names area() and leaves the body to Circle and Square. You cannot make a plain Shape object.

An **interface** (Java) is only a list of promised actions. A class may follow many interfaces, but it can extend only one class in Java.

## Polymorphism: two kinds

| | Compile time | Run time |
|---|---|---|
| Also called | Static, early binding | Dynamic, late binding |
| Done by | Overloading, templates | Overriding, virtual functions |
| Chosen by | Types of the arguments | Real object |

**Worked example.** A list holds a Circle and a Square, both seen as Shape. Calling area() on each runs the right version. The loop never needs to ask "what are you?".

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q57.

## Association, aggregation and composition

- **Association:** they know each other. A teacher and a student.
- **Aggregation:** "has a", but the part can live alone. A team and its players.
- **Composition:** "owns a"; the part ends with the whole. A house and its rooms.

## Java points that papers like

- A variable of a class or array type holds a **reference**. Passing it copies the reference, not the object, so a method can change the object's contents.
- a = b for arrays makes both names show the **same** array. To copy the contents use clone() or a loop.
- **final** variable: cannot change. **final** method: cannot be overridden. **final** class: cannot be extended.
- A class extends **one** class but implements many interfaces.
- An **abstract** class may have constructors and ordinary methods; it cannot be instantiated.
- Replacing an inherited method is **overriding** (not overloading).

```java
int[] p = {3, 4, 5};
int[] q = p;        // same array
q[1] = 9;           // p[1] is now 9 too
```

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q37, Q38, Q40; [July 2018](../../previous-papers/july-2018-paper-2.md) Q3, Q6.

## == and equals() in Java

**==** asks: are these the same object? **equals()** asks: is the content equal, if the class defines it so?

```java
String a = new String("tea"), b = new String("tea");
a == b          // false: two objects
a.equals(b)     // true: same letters
```

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q23.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q37: Abstraction and encapsulation.
- Q38: Java arrays: copy the elements, then assign a reference.
- Q39: Recursive Java method called with 60.
- Q40: Abstract classes in Java.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q3: Java: a method changes one element of an array parameter and returns it.
- Q6: Java: `final` class, single inheritance with interfaces, replacing an inherited method.

---

[Previous: Programming in C](../unit-03/03-programming-in-c.md) · [Next: Programming in C++](../unit-03/05-programming-in-c.md)
