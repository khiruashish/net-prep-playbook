# Unit 8 from zero: Theory of Computation and Compilers

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/08-theory-of-computation-compilers.md)

## Theory of computation basics

*What can a machine compute? Alphabets, strings, languages, countable sets*

**Theory of computation** asks: what can a machine solve at all?

- **Alphabet (Σ):** a set of symbols, such as {0, 1}.
- **String:** symbols in a row, such as 0110. Its length is 4. The **empty string** ε has length 0.
- **Language:** a set of strings, such as "all strings ending in 0".
- **Σ\*:** all possible strings, including ε.

**Actions:** **union** (in either), **concatenation** (join one after another), **star** (repeat zero or more times).

An **automaton** is an imaginary simple machine that reads a string and says yes or no, as a gate accepts only a valid ticket.

**Four families (Chomsky hierarchy)**, each inside the next:

- **Type 3, regular:** finite automaton (no extra memory).
- **Type 2, context-free:** pushdown automaton (a stack).
- **Type 1, context-sensitive:** linear bounded automaton.
- **Type 0, recursively enumerable:** Turing machine.

**Countable** means you can list the items as first, second, third. Σ\* is countable. The set of all languages is **not** countable. Programs are countable, so some languages have no program at all.

**Worked example.** Σ = {a, b}. Strings of length 3: 2³ = 8. Strings of length at most 2: 1 + 2 + 4 = 7.

**Worked example.** String "abc": prefixes are ε, a, ab, abc. Substrings: ε, a, b, c, ab, bc, abc, so 7.

**Exam tip.** A string of n different symbols has n(n + 1)/2 + 1 substrings, counting ε.

**Quick check.** Is ε the same as the empty language ∅?

<details>
<summary>Show the answer</summary>

No. ε is a string. ∅ is a language with no strings.

</details>

## Regular languages

*Patterns a simple machine can check: DFA, NFA, regular expressions, pumping lemma, minimisation*

A **regular language** is one that a machine with no extra memory can check.

**DFA:** has states, one start, some accepting states, and exactly one move for each symbol. **NFA:** may have several moves or none, and may move on ε. Both are equally powerful. An NFA with n states can become a DFA with at most 2ⁿ states (**subset construction**).

**Worked example.** DFA for strings with an even number of 1s: two states, Even (start, accepting) and Odd. On 1, switch. On 0, stay. For 1010: Even → Odd → Odd → Even → Even. Accepted.

**Regular expressions** describe patterns: + means or, joining means "then", \* means zero or more. (0+1)\*01 is "all strings ending in 01".

**Fewest states, common results:**

- "n-th symbol from the end is 1": DFA 2ⁿ states, NFA n + 1.
- "Number divisible by n" in binary, n odd: n states.
- "Ends with a given word of length m": m + 1 states.

**Minimisation** joins states that no string can tell apart.

**Pumping lemma** proves that a language is **not** regular. A long enough string must have a middle part that can be repeated.

**Worked example.** aⁿbⁿ is not regular. The machine would have to remember how many a's it saw, without limit, but it has a fixed number of states.

**Closed under:** union, intersection, complement, concatenation, star and reversal.

**Moore machine:** output depends on the state. **Mealy machine:** output depends on the state and the input.

**Exam tip.** The pumping lemma can only show that a language is not regular, never that it is.

**Quick check.** How many states does the smallest DFA for "ends in 01" have?

<details>
<summary>Show the answer</summary>

3.

</details>

## Context-free languages

*Grammars and machines with a stack: ambiguity, normal forms, pushdown automata*

A **context-free grammar (CFG)** makes strings using rules. S → aSb | ε means: replace S with aSb, or with nothing.

**Worked example.** Make aabb: S → aSb → aaSbb → aabb. This grammar gives aⁿbⁿ, which no finite automaton can check.

**Parse tree:** a picture of how the string was built. **Leftmost derivation:** always replace the leftmost symbol.

**Ambiguous grammar:** some string has two different parse trees. E → E + E | E × E | a is ambiguous, because a + a × a can be read in two ways. Some languages have only ambiguous grammars; they are **inherently ambiguous**.

**Pushdown automaton (PDA):** a finite automaton with a **stack**. For aⁿbⁿ: push for each a, pop for each b, accept if the stack ends empty.

- **Non-deterministic PDAs** are stronger than **deterministic** ones. They accept all context-free languages, such as even palindromes wwᴿ. Deterministic ones cannot do that one.

**Normal forms:**

- **Chomsky (CNF):** every rule is A → BC or A → a. A string of length n takes 2n − 1 steps.
- **Greibach (GNF):** every rule starts with a terminal: A → aα. It takes n steps.

**CYK algorithm** checks whether a string belongs, using CNF, in O(n³).

**Closed under:** union, concatenation, star. **Not closed under:** intersection, complement. But a context-free language ∩ a regular one is context-free.

**Exam tip.** aⁿbⁿcⁿ and ww are **not** context-free. One stack cannot match three counts.

**Quick check.** A grammar in CNF makes a string of length 5. How many steps?

<details>
<summary>Show the answer</summary>

2 × 5 − 1 = 9.

</details>

## Turing machines

*The simplest model of a full computer, and context-sensitive languages*

A **Turing machine (TM)** is the simplest model of a full computer. It has an endless **tape** of cells, a **head** that reads, writes and moves left or right, and a set of states. Imagine a person with a very long paper strip, a pencil, an eraser and a small rule book.

Each rule says: in this state, seeing this symbol → write this, move this way, go to that state.

**Worked example.** Check aⁿbⁿ: mark the first a as X, go right to the first b and mark it Y, come back, repeat. If all are marked together, accept.

**Results:** the machine may **accept**, **reject**, or **run forever**.

- **Recursive (decidable) language:** some TM always stops with yes or no.
- **Recursively enumerable (RE):** some TM says yes for members, but may run forever for the others.

**Church-Turing thesis:** anything that can be worked out by a step-by-step method can be done by a Turing machine.

**Same power as the basic TM:** many tapes, many heads, non-deterministic, two-way endless tape. They may be faster, but cannot solve more. A PDA with **two stacks** is also equal to a TM.

**Universal Turing machine:** reads the description of another machine and copies its behaviour. This is the idea behind stored programs.

**Context-sensitive languages** are accepted by a **linear bounded automaton**: a TM that may use only the space of its input. aⁿbⁿcⁿ is one. In its grammar rules, the right side is never shorter than the left.

**Exam tip.** If a language and its complement are both RE, then the language is recursive.

**Quick check.** Is every recursive language also RE?

<details>
<summary>Show the answer</summary>

Yes. The reverse is not true.

</details>

## Unsolvable problems

*Questions no program can always answer: halting problem, decidability, Chomsky hierarchy*

Some questions can never be answered by any program for all inputs. They are **undecidable**.

**Halting problem:** given a program and its input, will it stop or run forever? No program can always tell.

**Worked example.** Why: suppose H always answers correctly. Build D: if H says "D stops", then D runs forever; if H says "D runs forever", then D stops. Whatever H says about D is wrong. So H cannot exist.

**Reduction:** if a solution to B would also solve the halting problem, then B is undecidable too.

**Rice's theorem:** every non-trivial question about the **language** of a Turing machine is undecidable. For example, "does it accept anything at all?".

**What can be decided?**

- **Regular languages:** membership, emptiness, finiteness, equality: all decidable.
- **Context-free:** membership, emptiness, finiteness: decidable. Equality, ambiguity, "does it make every string?": undecidable.
- **Context-sensitive:** membership decidable; emptiness undecidable.
- **RE:** membership, emptiness and equality: all undecidable.

**Post correspondence problem (PCP):** given dominoes with a top and a bottom word, can you line them up so that both rows read the same? Undecidable.

**Chomsky hierarchy:** regular ⊂ context-free ⊂ context-sensitive ⊂ recursively enumerable. Recursive languages sit between the last two.

**Exam tip.** The halting problem is RE but not recursive. Its complement is not even RE.

**Quick check.** Can a program check whether any two DFAs accept the same language?

<details>
<summary>Show the answer</summary>

Yes. That is decidable.

</details>

## Lexical and syntax analysis

*A compiler reads words, then grammar: tokens, top-down LL, bottom-up LR parsing*

A **compiler** works in stages, like reading a sentence: letters into words, words into grammar, grammar into meaning.

**Stages:** lexical → syntax → semantic → intermediate code → optimization → code generation. The **symbol table** and **error handler** help all of them.

**Lexical analysis (scanner)** groups letters into **tokens** and removes spaces and comments. It uses regular expressions and DFAs. The tool is **Lex**.

**Worked example.** count = a + 5; has 6 tokens: count, =, a, +, 5 and ;

**Syntax analysis (parser)** checks the grammar and builds a parse tree. It uses context-free grammars. The tool is **YACC**.

**Top-down** starts from S and goes down. **LL(1)** reads left to right with one symbol of look-ahead.

- Remove **left recursion:** A → Aα | β becomes A → βA′, A′ → αA′ | ε.
- Do **left factoring** when two rules begin alike.
- **FIRST(A):** symbols that can begin A. **FOLLOW(A):** symbols that can come right after A.

**Worked example.** S → aB, B → b | ε. FIRST(B) = {b, ε}. FOLLOW(B) = FOLLOW(S) = {$}. The table has no clash, so it is LL(1).

**Bottom-up** starts from the string and goes up, by **shift** (read on) and **reduce** (replace by the left side).

**Power:** LR(0) &lt; SLR(1) &lt; LALR(1) &lt; CLR(1). YACC uses **LALR**. LALR and SLR have the same number of states; CLR can have many more.

**Exam tip.** Every LL(1) grammar is LR(1). No ambiguous grammar is LL or LR.

**Quick check.** Which stage reports a missing semicolon?

<details>
<summary>Show the answer</summary>

Syntax analysis.

</details>

## Semantic analysis

*Checking meaning: attributes, syntax-directed translation, type checking*

**Semantic analysis** checks **meaning**. "int x; x = "hello";" has correct grammar, but the types do not match.

**It checks:** is the variable declared? Do the types fit? Is the number of arguments right? Is break inside a loop?

**Syntax-directed definition (SDD):** attach small rules to the grammar. Each symbol carries **attributes**, which are values such as a type or number.

- **Synthesized attribute:** comes from the children, going up the tree.
- **Inherited attribute:** comes from the parent or from siblings on the left or right.
- **S-attributed:** only synthesized. Works during bottom-up parsing.
- **L-attributed:** synthesized, or inherited from the parent and left siblings only. Works in one pass from left to right.

Every S-attributed definition is also L-attributed.

**Worked example.** Rules: E → E₁ + T {E.val = E₁.val + T.val}, T → T₁ × F {T.val = T₁.val × F.val}, F → digit. For 2 + 3 × 4: T.val = 12, E.val = 14.

**Syntax-directed translation (SDT):** puts actions inside the rules, for example to print postfix.

**Worked example.** E → E + T {print +} | T, T → digit {print digit}. For 5 + 3 it prints 5 3 +.

**Dependency graph:** shows which attribute must be found first. It must have no loop.

**Type checking:** **static** before running, **dynamic** during running. **Coercion** is automatic change, such as int to float in 2 + 3.5.

**Type equivalence:** **name** (the same type name) or **structural** (the same shape).

**Exam tip.** In a question, if an attribute uses a right sibling, the definition is not L-attributed.

**Quick check.** E.val = E₁.val + T.val: is val synthesized or inherited?

<details>
<summary>Show the answer</summary>

Synthesized.

</details>

## Run-time system and intermediate code

*Storage while running, activation records, three-address code*

**Run-time memory** of a program has four areas: **code**, **static** (global data), **stack** (function calls, grows and shrinks) and **heap** (memory asked for while running).

**Activation record:** one block on the stack for each function call. It holds the arguments, return address, return value, local variables, saved registers, **control link** (who called me) and **access link** (where to find outer variables).

**Allocation:** **static** (fixed, no recursion), **stack** (allows recursion), **heap** (any order of freeing).

**Worked example.** fact(3) calls fact(2), which calls fact(1). Three records are on the stack at the deepest point. They leave in reverse order.

**Intermediate code** is halfway between your code and machine code. It lets one front part serve many machines, and is easy to improve.

**Three-address code:** at most one operator on the right side.

**Worked example.** a = b × c + b × c becomes: t1 = b × c, t2 = b × c, t3 = t1 + t2, a = t3.

**Ways to store it:**

- **Quadruples:** (operator, arg1, arg2, result). Easy to move around.
- **Triples:** (operator, arg1, arg2). The result is known by its line number. Hard to move.
- **Indirect triples:** a list of pointers to triples. Easy to move.

**DAG:** a graph in which repeated parts appear once. In the example, b × c is made only once.

**Static single assignment (SSA):** every variable gets its value only once.

**Backpatching:** leave a jump target empty and fill it in later. It allows one-pass translation.

**Exam tip.** Dangling reference: using memory that has already been freed. Garbage: memory nobody can reach but not yet freed.

**Quick check.** Which area holds memory from malloc?

<details>
<summary>Show the answer</summary>

The heap.

</details>

## Code generation and optimization

*Writing machine code, then making it faster: basic blocks, loops, data flow*

**Code generation** turns intermediate code into machine instructions. It must choose the instructions, choose the **registers** (few and precious) and choose the order.

**Basic block:** lines that always run together, entered only at the top and left only at the bottom.

**Leaders** begin blocks: the first line, any target of a jump, and any line right after a jump.

**Flow graph:** blocks joined by arrows showing where control can go.

**Register allocation** can be seen as **graph colouring**: values needed at the same time are neighbours and need different registers. If there are too few, some values go to memory (**spilling**).

**Optimization** makes code faster or smaller without changing its result:

- **Constant folding:** 3 × 4 becomes 12.
- **Constant and copy propagation:** use the known value.
- **Common subexpression elimination:** work out b × c once.
- **Dead code elimination:** remove what is never used.
- **Strength reduction:** x × 2 becomes x + x.
- **Loop work:** **code motion** (move fixed work out of the loop), **induction variable** removal, **unrolling**.
- **Peephole:** look at a few lines at a time.

**Worked example.** for i = 1 to 100: x = y × z + i. y × z never changes, so do t = y × z before the loop. 100 multiplications become 1.

**Local** works in one block, **global** in one function. **Data-flow analysis** finds facts: **live variables** (backward), **reaching definitions** (forward), **available expressions** (forward).

**Exam tip.** A variable is **live** if its present value may be used later. This decides whether it needs a register.

**Quick check.** x = 5 is written but x is never used again. Which optimization removes it?

<details>
<summary>Show the answer</summary>

Dead code elimination.

</details>

[Previous unit](unit-07.md) · [Next unit](unit-09.md)
