from core import *
import subprocess, tempfile, os, sqlite3
def run(code, lang):
    with tempfile.TemporaryDirectory() as d:
        if lang == 'js': open(d+'/a.js', 'w').write(code); return subprocess.run(['node', d+'/a.js'], capture_output=True, text=True, check=True).stdout.strip()
        e = 'c' if lang == 'c' else 'cpp'; open(f'{d}/a.{e}', 'w').write(('#include <stdio.h>\n#include <string.h>\n' if e == 'c' else '#include <iostream>\n#include <string>\nusing namespace std;\n')+code)
        p = subprocess.run(['gcc' if e == 'c' else 'g++', '-w', '-fsanitize=undefined', '-fno-sanitize-recover', '-o', d+'/a', f'{d}/a.{e}'], capture_output=True, text=True); assert not p.returncode, code+p.stderr
        return subprocess.run([d+'/a'], capture_output=True, text=True, check=True).stdout.strip()
def ps(t, lang='c'):
    for b in t.strip().split('\n@@'):
        b = b.lstrip('@').strip('\n'); code, w = b.rsplit('\n#', 1); full = code if lang == 'js' or 'main()' in code else 'int main() {\n' + code + '\nreturn 0; }'; o = run(full, lang)
        yield f'What does this print?\n\n```{lang}\n{code.strip()}\n```', [w.strip(), '**Output:** ' + ' / '.join(f'`{l}`' for l in o.split('\n')) + (' (a slash here means a new line)' if '\n' in o else '')]
C = '2/unit-03/03-programming-in-c'
S(C, 'Output of C: operators', 'The code is the inside of main(). Every program was compiled and run to get its output (64-bit GCC).', ps(r'''
@@int a = 7, b = 2;
printf("%d %d", a / b, a % b);
# Integer division throws away the fraction. % gives the remainder.
@@int a = 7, b = 2;
printf("%.1f", (float)a / b);
# The cast changes a to float first, so the division keeps the fraction.
@@int x = 5;
int y = x++ + 2;
printf("%d %d", x, y);
# x++ uses the old value 5, then x becomes 6.
@@int x = 5;
int y = ++x + 2;
printf("%d %d", x, y);
# ++x changes x to 6 first, then uses it.
@@printf("%d", 2 + 3 * 4 - 6 / 2);
# × and ÷ first: 2 + 12 − 3.
@@printf("%d", 5 & 3);
# 101 AND 011 = 001.
@@printf("%d %d", 5 | 3, 5 ^ 3);
# 101 OR 011 = 111, and 101 XOR 011 = 110.
@@printf("%d %d", 3 << 2, 40 >> 3);
# Left shift by 2 multiplies by 4. Right shift by 3 divides by 8.
@@printf("%d", ~5);
# In 2’s complement, ~x = −x − 1.
@@int a = 0, b = 5;
if (a && b++) ;
printf("%d", b);
# a is 0, so && stops at once and b++ never runs.
@@int a = 1, b = 5;
if (a || b++) ;
printf("%d", b);
# a is true, so || stops at once and b++ never runs.
@@int a = 10;
printf("%d", a > 5 ? a * 2 : a / 2);
# The condition is true, so the first choice is used.
@@int a = 10, b = 20, c = 5;
printf("%d", a < b > c);
# a < b gives 1. Then 1 > 5 is false, so 0.
@@int a;
a = (3, 7, 9);
printf("%d", a);
# The comma operator works from left to right and gives the last value.
@@printf("%d %d", 5 == 5, 5 != 5);
# True is 1 and false is 0.
@@int a = 5;
a += a * 2;
printf("%d", a);
# a = 5 + 10.
@@printf("%d", 'A' + 2);
# The code of 'A' is 65.
@@printf("%c", 'a' + 3);
# Three letters after a.
@@printf("%d", (int)sizeof(char) + (int)sizeof(int));
# 1 + 4 bytes on this machine. The size of int can differ on others.
@@printf("%d", !5 + !0);
# !5 is 0 and !0 is 1.
'''))
S(C, 'Output of C: loops and conditions', 'Make a small table of the variables and go round by round.', ps(r'''
@@int i;
for (i = 0; i < 5; i++) printf("%d ", i);
# i goes from 0 to 4. At 5 the loop stops.
@@int i;
for (i = 0; i < 5; i++) ;
printf("%d", i);
# The semicolon is an empty body. i is 5 after the loop.
@@int i, s = 0;
for (i = 1; i <= 10; i++) s += i;
printf("%d", s);
# 1 + 2 + … + 10 = 10 × 11 ÷ 2.
@@int i = 10;
while (i > 0) { printf("%d ", i); i -= 3; }
# 10, 7, 4, 1, then −2 stops it.
@@int i = 5;
do { printf("%d ", i); i++; } while (i < 5);
# A do-while body always runs at least once.
@@int i;
for (i = 1; i <= 10; i++) { if (i % 3 == 0) continue; printf("%d ", i); }
# continue skips the multiples of 3.
@@int i;
for (i = 1; i <= 10; i++) { if (i * i > 30) break; }
printf("%d", i);
# The first i with i² above 30 is 6.
@@int i, j, c = 0;
for (i = 0; i < 4; i++) for (j = 0; j < 3; j++) c++;
printf("%d", c);
# 4 × 3 rounds.
@@int i, j;
for (i = 1; i <= 3; i++) { for (j = 1; j <= i; j++) printf("*"); printf("\n"); }
# Row i has i stars.
@@int n = 1234, r = 0;
while (n) { r = r * 10 + n % 10; n /= 10; }
printf("%d", r);
# Take the last digit each time and put it on r. This turns the number round.
@@int n = 5, f = 1;
while (n > 1) f *= n--;
printf("%d", f);
# 5 × 4 × 3 × 2 = 5!.
@@int x = 2;
switch (x) { case 1: printf("A"); case 2: printf("B"); case 3: printf("C"); }
# There is no break, so it falls through from case 2 to case 3.
@@int x = 7;
switch (x) { case 1: printf("A"); break; default: printf("D"); }
# No case matches, so default runs.
@@int x = 0;
if (x = 5) printf("yes"); else printf("no");
# This is = and not ==. x becomes 5, which counts as true.
@@int a = 0, b = 1, i, t;
for (i = 0; i < 7; i++) { printf("%d ", a); t = a + b; a = b; b = t; }
# Each number is the sum of the two before it: Fibonacci.
@@int n = 36, c = 0, i;
for (i = 1; i <= n; i++) if (n % i == 0) c++;
printf("%d", c);
# It counts the divisors: 1, 2, 3, 4, 6, 9, 12, 18, 36.
@@int i, j;
for (i = 0, j = 10; i < j; i++, j--) ;
printf("%d %d", i, j);
# They walk towards each other and meet at 5.
@@int n = 13, c = 0;
while (n) { c += n & 1; n >>= 1; }
printf("%d", c);
# It counts the 1 bits: 13 = 1101.
@@int a = 48, b = 18, t;
while (b) { t = a % b; a = b; b = t; }
printf("%d", a);
# Euclid’s method for the gcd: (48, 18), (18, 12), (12, 6), (6, 0).
@@int i;
for (i = 1; i < 100; i *= 2) ;
printf("%d", i);
# i = 1, 2, 4, …, 64, 128. The first value not below 100 is 128.
'''))
S(C, 'Output of C: pointers, arrays, strings and functions', '&x is the address of x. *p is the thing p points to.', ps(r'''
@@int x = 5, *p = &x;
*p = 9;
printf("%d", x);
# p points to x, so changing *p changes x.
@@int a[] = {10, 20, 30, 40};
int *p = a;
printf("%d %d", *(p + 2), *p + 2);
# *(p + 2) is a[2]. *p + 2 is a[0] + 2.
@@int a[] = {10, 20, 30};
int *p = a;
printf("%d ", *p++);
printf("%d", *p);
# *p++ gives the old item, then moves p to the next one.
@@int a[] = {10, 20, 30};
int *p = a;
printf("%d ", ++*p);
printf("%d", a[0]);
# ++*p adds 1 to the item. The pointer does not move.
@@int a[] = {5, 6, 7, 8};
printf("%d %d", a[2], 2[a]);
# a[2] means *(a + 2), and 2[a] means *(2 + a). They are the same.
@@int a[5] = {1, 2};
printf("%d %d", a[1], a[4]);
# Items that are not given become 0.
@@int a[] = {3, 1, 4, 1, 5};
printf("%d", (int)(sizeof(a) / sizeof(a[0])));
# Whole size ÷ size of one item = number of items.
@@int a[2][3] = {1, 2, 3, 4, 5, 6};
printf("%d", a[1][0]);
# The array is filled row by row, so row 1 starts with 4.
@@int a[] = {1, 2, 3, 4, 5};
int *p = a, *q = a + 4;
printf("%d", (int)(q - p));
# The difference of two pointers is counted in items, not in bytes.
@@char s[] = "HELLO";
printf("%d %d", (int)strlen(s), (int)sizeof(s));
# strlen does not count the ending '\0'. sizeof does.
@@char s[] = "HELLO";
printf("%s", s + 2);
# Printing starts from the third letter.
@@char s[] = "HELLO";
s[2] = '\0';
printf("%s", s);
# '\0' ends the string, so only two letters are left.
@@char *s = "NET";
while (*s) printf("%d ", *s++ - 'A');
# Place of each letter, counting A as 0.
@@printf("%d", strcmp("abc", "abc"));
# strcmp gives 0 when the two strings are equal.
@@void f(int x) { x = 100; }
int main() { int a = 5; f(a); printf("%d", a); }
# C passes a copy, so a does not change.
@@void f(int *x) { *x = 100; }
int main() { int a = 5; f(&a); printf("%d", a); }
# The address is passed, so f changes the real a.
@@int f(int n) { return n == 0 ? 0 : n % 10 + f(n / 10); }
int main() { printf("%d", f(2026)); }
# It adds the digits: 6 + 2 + 0 + 2.
@@int f() { static int c = 0; return ++c; }
int main() { f(); f(); printf("%d", f()); }
# A static variable keeps its value between calls.
@@void f(int n) { if (n > 0) { printf("%d ", n); f(n - 1); printf("%d ", n); } }
int main() { f(3); }
# The first print happens on the way in, the second on the way back.
@@#define SQ(x) x * x
int main() { printf("%d", SQ(2 + 3)); }
# The macro only copies text: 2 + 3 * 2 + 3. Put brackets round x to get 25.
'''))
S('2/unit-03/05-programming-in-cpp', 'Output of C++', 'Every program was compiled and run to get its output.', ps(r'''
@@struct A { A() { cout << "A "; } ~A() { cout << "~A "; } };
int main() { A x; cout << "main "; }
# The constructor runs when x is made, and the destructor at the closing bracket.
@@struct A { A() { cout << "A "; } };
struct B : A { B() { cout << "B "; } };
int main() { B x; }
# The base class is built first.
@@struct A { ~A() { cout << "~A "; } };
struct B : A { ~B() { cout << "~B "; } };
int main() { B x; }
# Destructors run in the opposite order: child first.
@@struct A { void f() { cout << "A"; } };
struct B : A { void f() { cout << "B"; } };
int main() { B b; A *p = &b; p->f(); }
# f is not virtual, so the type of the pointer decides.
@@struct A { virtual void f() { cout << "A"; } };
struct B : A { void f() { cout << "B"; } };
int main() { B b; A *p = &b; p->f(); }
# f is virtual, so the real object decides at run time.
@@struct A { virtual void f() { cout << "A"; } };
struct B : A { void f() { cout << "B"; } };
int main() { B b; A a = b; a.f(); }
# Copying b into an A cuts off the B part (object slicing).
@@void f(int) { cout << "int"; }
void f(double) { cout << "double"; }
int main() { f(3.5); }
# Overloading: the best matching type is chosen while compiling.
@@int f(int a, int b = 10) { return a + b; }
int main() { cout << f(5) << " " << f(5, 1); }
# If the second value is not given, the default 10 is used.
@@void f(int &x) { x *= 2; }
int main() { int a = 7; f(a); cout << a; }
# A reference is another name for the same variable.
@@int main() { int a = 5; int &r = a; r++; cout << a; }
# r and a are the same place in memory.
@@struct C { static int n; C() { n++; } };
int C::n = 0;
int main() { C a, b, c; cout << C::n; }
# All objects share one static member.
@@template <class T> T big(T a, T b) { return a > b ? a : b; }
int main() { cout << big(3, 9) << " " << big('a', 'z'); }
# The compiler makes one version for int and one for char.
@@int main() { try { throw 5; } catch (int e) { cout << "got " << e; } cout << " end"; }
# throw jumps to the matching catch, and the program goes on after it.
@@int main() { try { throw 'x'; } catch (int) { cout << "int"; } catch (...) { cout << "other"; } }
# A char does not match int in a catch, so catch (...) takes it.
@@struct P { int x; P(int a) : x(a) {} P operator+(P o) { return P(x + o.x); } };
int main() { P a(2), b(3); cout << (a + b).x; }
# operator+ says what + means for P.
@@struct A { int x = 1; };
struct B : A { int x = 2; };
int main() { B b; cout << b.x << " " << b.A::x; }
# Both exist. The child’s x hides the parent’s x.
@@struct A { A() { cout << "new "; } A(const A &) { cout << "copy "; } };
int main() { A a; A b = a; }
# The second object is made from the first, so the copy constructor runs.
@@int main() { string s = "NET"; s += "2026"; cout << s << " " << s.size(); }
# += joins strings, and size() counts the letters.
@@struct A { virtual ~A() { cout << "~A "; } };
struct B : A { ~B() { cout << "~B "; } };
int main() { A *p = new B; delete p; }
# The destructor is virtual, so the child’s destructor runs too.
@@struct M { M(int i) { cout << i << " "; } };
struct A { M a, b; A() : b(2), a(1) {} };
int main() { A x; }
# Members are built in the order they are declared, not in the order of the list.
''', 'cpp'))
S('2/unit-03/06-web-programming', 'Output of JavaScript', 'Every program was run in Node.js. console.log prints a line.', ps(r'''
@@console.log(1 + "2");
# With a string, + joins. The 1 becomes "1".
@@console.log("5" - 2);
# − works only on numbers, so "5" becomes 5.
@@console.log(1 + 2 + "3");
# Left to right: 3 first, then "3" is joined.
@@console.log(5 == "5", 5 === "5");
# == changes the type before it compares. === does not.
@@console.log(typeof [], typeof null);
# Both say object. For null this is an old mistake in the language.
@@let x;
console.log(x);
# A variable without a value is undefined.
@@console.log(y);
var y = 5;
# var is lifted to the top without its value (hoisting).
@@const a = [1, 2, 3];
a.push(4);
console.log(a.length);
# const stops a new assignment, but the array can still change.
@@const a = [1, 2, 3];
const b = a;
b[0] = 9;
console.log(a[0]);
# a and b are the same array.
@@console.log([1, 2, 3].map(x => x * 2));
# map makes a new array by changing each item.
@@console.log([5, 8, 2, 9].filter(x => x > 4).length);
# 5, 8 and 9 pass the test.
@@console.log([10, 9, 1].sort());
# Without a compare function, sort compares as text, and "10" comes before "9".
@@console.log("exam".toUpperCase(), "exam".indexOf("a"));
# Places start at 0.
@@console.log(0.1 + 0.2 === 0.3);
# 0.1 and 0.2 cannot be stored exactly in binary.
@@console.log(isNaN("abc"), Number("12"));
# "abc" cannot become a number.
@@function f() { return; }
console.log(f());
# A function that returns nothing gives undefined.
@@function add() { let c = 0; return () => ++c; }
const g = add();
g(); g();
console.log(g());
# The inner function remembers c. This is a closure.
@@setTimeout(() => console.log("B"), 0);
console.log("A");
# The timer waits until the running code is finished.
@@const p = { name: "Asha", age: 20 };
const { age } = p;
console.log(age, "name" in p);
# Destructuring takes age out of the object.
@@console.log(Boolean(""), Boolean("0"), Boolean([]));
# An empty string is false. A string with any letter, and any array, is true.
''', 'js'))
db = sqlite3.connect(':memory:'); E_ = [(1, 'Asha', 'IT', 50, None), (2, 'Bala', 'HR', 30, 1), (3, 'Chitra', 'IT', 70, 1), (4, 'Dev', 'Sales', 40, 3), (5, 'Esha', 'HR', 45, 3), (6, 'Farid', None, 35, 4)]; D_ = [('IT', 'Pune'), ('HR', 'Delhi'), ('Sales', 'Mumbai'), ('Legal', 'Delhi')]
db.execute('create table Emp(id,name,dept,pay,boss)'); db.executemany('insert into Emp values(?,?,?,?,?)', E_); db.execute('create table Dept(dept,city)'); db.executemany('insert into Dept values(?,?)', D_)
sq = """Names of people in IT.|SELECT name FROM Emp WHERE dept = 'IT'|WHERE keeps only the matching rows.
Names of people who earn between 35 and 50.|SELECT name FROM Emp WHERE pay BETWEEN 35 AND 50|BETWEEN includes both ends.
All different departments in Emp.|SELECT DISTINCT dept FROM Emp WHERE dept IS NOT NULL|DISTINCT removes repeats.
Names in order of pay, highest first.|SELECT name FROM Emp ORDER BY pay DESC|DESC means from high to low.
Names that start with a letter after C.|SELECT name FROM Emp WHERE name >= 'D'|Text is compared in alphabetical order.
Names that contain "sh".|SELECT name FROM Emp WHERE name LIKE '%sh%'|% stands for any letters, or none.
Who has no department?|SELECT name FROM Emp WHERE dept IS NULL|Use IS NULL. "= NULL" never matches.
How many people are there, and how many have a department?|SELECT COUNT(*), COUNT(dept) FROM Emp|COUNT(*) counts rows. COUNT(dept) leaves out NULL.
The highest, lowest and average pay.|SELECT MAX(pay), MIN(pay), AVG(pay) FROM Emp|These functions turn many rows into one.
The number of people in each department.|SELECT dept, COUNT(*) FROM Emp WHERE dept IS NOT NULL GROUP BY dept ORDER BY dept|GROUP BY makes one row for each department.
Departments with more than one person.|SELECT dept FROM Emp WHERE dept IS NOT NULL GROUP BY dept HAVING COUNT(*) > 1 ORDER BY dept|WHERE filters rows. HAVING filters groups.
Average pay in each department, only if it is above 40.|SELECT dept, AVG(pay) FROM Emp WHERE dept IS NOT NULL GROUP BY dept HAVING AVG(pay) > 40|The average of HR is 37.5 and of Sales is 40, so both drop out.
Each person with the city of the department.|SELECT name, city FROM Emp JOIN Dept ON Emp.dept = Dept.dept ORDER BY name|Farid is missing, because an inner join needs a match.
Everybody with a city, even without a department.|SELECT name, city FROM Emp LEFT JOIN Dept ON Emp.dept = Dept.dept ORDER BY name|LEFT JOIN keeps every row of the left table. Farid gets NULL.
Departments with nobody in them.|SELECT dept FROM Dept WHERE dept NOT IN (SELECT dept FROM Emp WHERE dept IS NOT NULL)|Take NULL out of the inner list, or NOT IN gives no rows at all.
Who earns more than the average?|SELECT name FROM Emp WHERE pay > (SELECT AVG(pay) FROM Emp)|The inner query gives 45 first.
Who has the second highest pay?|SELECT name FROM Emp WHERE pay = (SELECT MAX(pay) FROM Emp WHERE pay < (SELECT MAX(pay) FROM Emp))|Find the highest among those below the top.
Each person with the name of the boss.|SELECT e.name, b.name FROM Emp e JOIN Emp b ON e.boss = b.id ORDER BY e.name|A self join uses the same table twice, with two short names.
Who earns the most in each department?|SELECT name FROM Emp e WHERE pay = (SELECT MAX(pay) FROM Emp x WHERE x.dept = e.dept) ORDER BY name|The inner query runs again for each row (correlated subquery).
Cities that have an employee.|SELECT DISTINCT city FROM Dept d WHERE EXISTS (SELECT * FROM Emp e WHERE e.dept = d.dept) ORDER BY city|EXISTS is true when the inner query finds at least one row.""".split('\n')
nl = lambda v: 'NULL' if v is None else num(v) if isinstance(v, (int, float)) else str(v)
it = []
for l in sq:
    q, s, w = l.split('|'); R_ = db.execute(s).fetchall(); it.append((f'{q} Write the SQL.', [f'`{s};`', w, '**Result:** ' + ('; '.join('(' + seq(map(nl, x)) + ')' for x in R_) if len(R_[0]) > 1 else seq(nl(x[0]) for x in R_))]))
S('2/unit-04/03-sql', 'Writing SQL queries', 'All queries use these two tables, and each one was run to get its result.\n\n**Emp**\n\n' + table(['id', 'name', 'dept', 'pay', 'boss'], [[nl(x) for x in e] for e in E_]) + '\n\n**Dept**\n\n' + table(['dept', 'city'], D_), it)
