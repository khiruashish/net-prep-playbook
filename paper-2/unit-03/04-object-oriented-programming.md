# Object-oriented programming

[Unit 3: Programming Languages and Computer Graphics](../03-programming-languages-graphics.md)

*Building programs from objects that hold data and actions: class, object, encapsulation, polymorphism*

**Exam weight:** 9 questions in 5 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

A cookie cutter is a class and each cookie is an object. One cutter makes many cookies of the same shape, each with its own topping.

### Words you need first

| Word | Meaning |
|---|---|
| **Class** | a plan |
| **Object** | a thing made from the plan |
| **Attribute** | what it knows |
| **Method** | what it does |
| **Message** | a call to a method |

### The whole picture

```mermaid
classDiagram
class Animal { +name
+speak() }
class Dog { +speak() }
class Cat { +speak() }
Animal <|-- Dog
Animal <|-- Cat
```

### Object-oriented programming: the basics

Build a program from objects that keep their data and actions together.

**Advantages**

- Reuse
- Easy to change
- Fits the real world

**Disadvantages and limits**

- More planning
- Can be slower
- Too much for tiny programs

**Where it is used**

- Large business software, games, apps with windows

### Class, object and instantiation: the basics

Making an object from a class is called instantiation. Each object has its own data.

**Example:** Class Car; objects myCar (red) and yourCar (blue).

**Where it is used**

- One class Student, thousands of student objects

### Encapsulation

Data is wrapped with the methods that use it, and hidden from outside.

**Picture it:** A cash machine: you use the buttons and never touch the money box.

**Advantages**

- Safe data
- The inside can change without breaking other code

**Disadvantages and limits**

- Extra methods to read and write

### Inheritance

A new class takes over the features of an old one and adds its own. It is an "is a" relation.

**Main points**

- Single, multiple, multilevel, hierarchical, hybrid

```mermaid
flowchart BT
D[Dog] --> A[Animal]
K[Cat] --> A
P[Puppy] --> D
```

**Advantages**

- Reuse of tested code

**Disadvantages and limits**

- **Tight link:** a change in the parent hits all children
- Multiple inheritance can be ambiguous (diamond problem)

### Abstract class

A class that is only a common idea, so no object can be made from it. Children must fill in the missing methods.

**Example:** "Shape" has area() without a body. Circle and Square give the body.

**Advantages**

- Forces every child to supply the promised function

**Disadvantages and limits**

- Cannot be made into an object itself

### Polymorphism

One name, many forms. The same call behaves differently for different objects.

**Main points**

- **Compile time:** overloading
- **Run time:** overriding with virtual methods

**Example:** speak() gives "Woof" for a dog and "Meow" for a cat.

**Advantages**

- New kinds can be added without changing old code

**Disadvantages and limits**

- Run-time choice costs a little time

## Learn

### The basics

**Object-oriented programming** builds a program from **objects**. An object has data and actions. A **class** is the plan, and an object is the thing made from it. "Car" is a class; your own car is an object.

```mermaid
flowchart LR
  R["Four ideas of OOP"] --> N0["Encapsulation: data and functions together"]
  R --> N1["Abstraction: show only what is needed"]
  R --> N2["Inheritance: build on a parent"]
  R --> N3["Polymorphism: one name, many forms"]
```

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

### Class, object and instantiation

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

### Inheritance, with a picture

```mermaid
flowchart BT
  Car --> Vehicle
  Bike --> Vehicle
  ElectricCar --> Car
```

Read the arrow as "is a kind of". ElectricCar gets everything from Car and Vehicle and adds a battery. Inheritance saves repeated code, but too many levels make it hard to follow.

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q46.

### Abstract classes and interfaces

"Shape" has an area, but you cannot work it out until you know which shape. So Shape is **abstract**: it names area() and leaves the body to Circle and Square. You cannot make a plain Shape object.

An **interface** (Java) is only a list of promised actions. A class may follow many interfaces, but it can extend only one class in Java.

### Polymorphism: two kinds

```mermaid
flowchart LR
  R["Polymorphism"] --> N0["Compile time: overloading"]
  R --> N1["Run time: overriding, virtual functions"]
```

| | Compile time | Run time |
|---|---|---|
| Also called | Static, early binding | Dynamic, late binding |
| Done by | Overloading, templates | Overriding, virtual functions |
| Chosen by | Types of the arguments | Real object |

**Worked example.** A list holds a Circle and a Square, both seen as Shape. Calling area() on each runs the right version. The loop never needs to ask "what are you?".

**Asked in:** [June 2025](../../previous-papers/2025.md?id=june-2025) Q57.

### Association, aggregation and composition

- **Association:** they know each other. A teacher and a student.
- **Aggregation:** "has a", but the part can live alone. A team and its players.
- **Composition:** "owns a"; the part ends with the whole. A house and its rooms.

### Java points that papers like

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

### == and equals() in Java

**==** asks: are these the same object? **equals()** asks: is the content equal, if the class defines it so?

```java
String a = new String("tea"), b = new String("tea");
a == b          // false: two objects
a.equals(b)     // true: same letters
```

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q23.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Which OOP idea is this?

Look for the key sign in each story.

**1.** Car is a general plan, and your red car is one real thing made from it.

<details><summary>Show the working</summary>

- The class is the plan. The object is made from it.
- **Class and object**

</details>

**2.** Balance is private and changes only through deposit() and withdraw().

<details><summary>Show the working</summary>

- Data and its methods are kept together, and the data is guarded.
- **Encapsulation**

</details>

**3.** You press the brake without knowing how it works inside.

<details><summary>Show the working</summary>

- Only what you need is shown.
- **Abstraction**

</details>

**4.** Student and Teacher both take name and age from Person.

<details><summary>Show the working</summary>

- The children get the parent’s members.
- **Inheritance**

</details>

**5.** draw() makes a circle for Circle and a square for Square.

<details><summary>Show the working</summary>

- One name, and the real object decides the action.
- **Polymorphism (overriding)**

</details>

**6.** add(int, int) and add(double, double) are in one class.

<details><summary>Show the working</summary>

- The same name with different parameters.
- **Method overloading**

</details>

**7.** A child class writes its own body for the parent’s method, with the same parameters.

<details><summary>Show the working</summary>

- The child replaces the parent’s version.
- **Method overriding**

</details>

**8.** Dog is a child of Animal, and Animal is a child of LivingThing.

<details><summary>Show the working</summary>

- A chain of parents.
- **Multilevel inheritance**

</details>

**9.** Cat, Dog and Cow are all children of Animal.

<details><summary>Show the working</summary>

- One parent with many children.
- **Hierarchical inheritance**

</details>

**10.** Class C has two parents, A and B.

<details><summary>Show the working</summary>

- C++ allows it. Java classes do not.
- **Multiple inheritance**

</details>

**11.** D gets two copies of A, through B and through C.

<details><summary>Show the working</summary>

- In C++, virtual inheritance keeps only one copy.
- **Diamond problem**

</details>

**12.** A class has a method without a body, so no object can be made from it.

<details><summary>Show the working</summary>

- A child must fill in the method.
- **Abstract class**

</details>

**13.** A Java type lists methods that a class promises to provide.

<details><summary>Show the working</summary>

- A class may follow many interfaces.
- **Interface**

</details>

**14.** A method runs by itself when an object is made.

<details><summary>Show the working</summary>

- It has the same name as the class in C++ and Java.
- **Constructor**

</details>

**15.** A C++ method runs by itself when an object ends.

<details><summary>Show the working</summary>

- It is written ~Name().
- **Destructor**

</details>

**16.** One count is shared by all objects of a class.

<details><summary>Show the working</summary>

- It belongs to the class, not to an object.
- **Static member**

</details>

**17.** A car has an engine, and the engine is built and ends with the car.

<details><summary>Show the working</summary>

- A strong "has a" link: the part does not live alone.
- **Composition**

</details>

**18.** A team has players, and the players remain if the team ends.

<details><summary>Show the working</summary>

- A weak "has a" link.
- **Aggregation**

</details>

**19.** A member can be used in the class and its children, but not outside.

<details><summary>Show the working</summary>

- It lies between private and public (this is the C++ rule).
- **Protected access**

</details>

**20.** A C++ function outside the class may still read its private data.

<details><summary>Show the working</summary>

- The class itself gives this permission.
- **Friend function**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### The four ideas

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

## Practice

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Ideas.* Match each idea with its example.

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

**Q2.** *Inheritance.* Which are true?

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

**Q3.** *Has-a or is-a.* Which pair should use composition and not inheritance?

- (A) Car and Engine
- (B) Dog and Animal
- (C) Circle and Shape
- (D) Car and Vehicle

<details><summary>Show answer</summary>

**(A)** Car and Engine

A car **has** an engine. It is not a kind of engine.

</details>

**Q4.** *Data hiding.* Read the assertion and the reason, then choose.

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

## Past papers

3 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 57 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 46 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 23 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q37: Abstraction and encapsulation.
- Q38: Java arrays: copy the elements, then assign a reference.
- Q39: Recursive Java method called with 60.
- Q40: Abstract classes in Java.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q3: Java: a method changes one element of an array parameter and returns it.
- Q6: Java: `final` class, single inheritance with interfaces, replacing an inherited method.
