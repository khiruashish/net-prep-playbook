# Web programming

[Back to Unit 3 lessons](../unit-03.md) · [Detailed notes for this unit](../../paper-2/03-programming-languages-graphics.md)

*Making web pages: HTML, DHTML, XML, scripting, Java, servlets, applets*

**In this lesson:** the basics; A complete small web page; CSS and the DOM; XML, DTD and schema; Scripting: client side and server side; Java, applets and servlets; JavaScript scope and closures; HTML alignment, and CSS and XML facts; Java web names and useful HTML tags.

**Exam weight:** 21 questions in 13 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## A complete small web page

```html
<!DOCTYPE html>
<html>
  <head><title>My page</title></head>
  <body>
    <h1>Hello</h1>
    <p>This is <b>bold</b> text.</p>
    <ul><li>Tea</li><li>Coffee</li></ul>
    <a href="about.html">About me</a>
    <form action="/login" method="post">
      <input type="text" name="user">
      <input type="submit">
    </form>
  </body>
</html>
```

&lt;head> holds facts about the page. &lt;body> holds what you see. &lt;ul> is a list with dots and &lt;ol> a list with numbers. In a table, &lt;tr> is a row, &lt;td> a cell and &lt;th> a heading cell.

## CSS and the DOM

CSS can be **inline** (in the tag), **internal** (in the head) or **external** (a separate file, the best for many pages). A dot selects a class and # selects an id: .red { color: red; }.

The browser turns the page into a tree, the **DOM** (document object model). JavaScript changes the tree and the screen changes at once. This is what **DHTML** means.

```html
<p id="msg">Hi</p>
<script> document.getElementById("msg").innerHTML = "Welcome"; </script>
```

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q48.

## XML, DTD and schema

```xml
<?xml version="1.0"?>
<student roll="7">
  <name>Asha</name>
  <marks>82</marks>
</student>
```

**Well-formed rules:** one root element, every tag closed, tags nested properly, attribute values in quotes, and names are case-sensitive.

A **DTD** says which tags are allowed: &lt;!ELEMENT student (name, marks)>. An **XML Schema (XSD)** does more: it knows data types and is itself written in XML. **XSLT** turns XML into HTML or other forms.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q26; [November 2020](../../previous-papers/sessions/november-2020.md) Q45; [September 2022](../../previous-papers/sessions/september-2022.md) Q21; [June 2025](../../previous-papers/sessions/june-2025.md) Q59.

## Scripting: client side and server side

| | Client side | Server side |
|---|---|---|
| Runs in | Your browser | The web server |
| Languages | JavaScript | PHP, JSP, ASP, Python |
| Can see the database | No | Yes |
| You can read the code | Yes | No |

A **cookie** is a small note saved in your browser. A **session** keeps your data on the server. **AJAX** fetches data without reloading the page.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q16; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q52.

## Java, applets and servlets

Java code is compiled to **bytecode**, which the **JVM** runs on any system: "write once, run anywhere". Java has automatic **garbage collection** and no pointers for the programmer.

**Applet life:** init() once, start() each time it is shown, paint() to draw, stop() when hidden, destroy() at the end. Modern browsers no longer support applets.

**Servlet life:** init() once, service() for each request (it calls doGet or doPost), destroy() at the end. One servlet object serves many users with threads.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q66.

## JavaScript scope and closures

```html
<script>
  var y = 1;
  function outer() {
    var y = 2;
    function inner() { console.log(y); }   // looks outwards: 2
    inner();
    console.log(this.y);                   // plain call, non-strict: global y = 1
  }
  outer();
</script>
```

A function remembers the variables around the place where it was **written**. This is a **closure**. **this** depends on how the function is **called**.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q2; [June 2019](../../previous-papers/sessions/june-2019.md) Q25.

## HTML alignment, and CSS and XML facts

- In a table cell: **align** = left, center, right; **valign** = top, middle, bottom. Modern pages use CSS (text-align, vertical-align).
- **colspan** joins columns, **rowspan** joins rows.
- **CSS** is not a programming language; it describes looks. **XML** has no ready-made tags. **JavaScript** is not a short form of Java.
- **Well-formed** = correct syntax. **Valid** = well-formed and follows its DTD or schema.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q41, Q42; [July 2018](../../previous-papers/july-2018-paper-2.md) Q1; [December 2018](../../previous-papers/sessions/december-2018.md) Q50.

## Java web names and useful HTML tags

| Name | Meaning |
|---|---|
| JVM | Runs byte code |
| JRE | JVM plus libraries: enough to run |
| JDK | JRE plus compiler: needed to develop |
| JNDI | Finds things by name (naming and directory) |
| RMI | Calls a method on another computer |
| JDBC | Talks to databases |

**A servlet session** goes on when the user refreshes the page. It ends after a time-out or invalidate(). HTTP itself remembers nothing, so cookies or URL rewriting carry the session number.

| Tag | Use |
|---|---|
| &lt;map> | Clickable areas on an image |
| &lt;ul>, &lt;ol>, &lt;dl> | Bullet, numbered and definition list |
| &lt;tr> | One table row |
| valign | Up-down position in a cell |
| alt | Text for people who cannot see the image |

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q32, Q85; [November 2020](../../previous-papers/sessions/november-2020.md) Q10; [November 2021](../../previous-papers/sessions/november-2021.md) Q1, Q4; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q12, Q47.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q41: HTML that sets vertical alignment.
- Q42: Statements on XML, JavaScript and CSS.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q1: What is an XML document called when it follows its DTD?
- Q2: JavaScript: a global y, a local y, `this.y`, and an inner function that alerts y.

---

[Previous: Programming in C++](../unit-03/05-programming-in-c.md) · [Next: Graphics basics](../unit-03/07-graphics-basics.md)
