# Unit 8: Theory of Computation and Compilers

[Paper 2](README.md)

## Topics

| Topic | Practice questions | Asked in past papers |
|---|---|---|
| [1. Theory of computation basics](unit-08/01-theory-of-computation-basics.md) | 6 | 0 |
| [2. Regular languages](unit-08/02-regular-languages.md) | 9 | 49 |
| [3. Context-free languages](unit-08/03-context-free-languages.md) | 8 | 42 |
| [4. Turing machines](unit-08/04-turing-machines.md) | 8 | 29 |
| [5. Unsolvable problems](unit-08/05-unsolvable-problems.md) | 6 | 12 |
| [6. Lexical and syntax analysis](unit-08/06-lexical-and-syntax-analysis.md) | 8 | 28 |
| [7. Semantic analysis](unit-08/07-semantic-analysis.md) | 5 | 1 |
| [8. Run-time system and intermediate code](unit-08/08-run-time-system-and-intermediate-code.md) | 7 | 11 |
| [9. Code generation and optimization](unit-08/09-code-generation-and-optimization.md) | 5 | 10 |

The last column counts questions in 19 papers, December 2016 to June 2026.

## Revision notes

The whole unit in short form. Use it after 1 day, 7 days and 30 days.

### Syllabus checklist

- [ ] Formal languages, Chomsky hierarchy, non-computational problems, diagonal argument, Russell's paradox
- [ ] Regular languages: DFA, NFA, regular expressions, pumping lemma, closure, minimisation
- [ ] Context-free languages: PDA, CFG, normal forms, ambiguity, parse trees, pumping lemma
- [ ] Turing machines: variants, Church-Turing thesis, universal TM, unrestricted grammars
- [ ] Unsolvable problems: halting problem, PCP, Rice's theorem, decidability
- [ ] Compilers: lexical analysis, top-down and bottom-up parsing, LL, LR, SLR, LALR
- [ ] Semantic analysis: attribute grammars, SDT; run-time systems: storage, activation records
- [ ] Intermediate code: three-address code, DAG; code generation and optimisation: loops, local and global, register allocation
- [ ] Further topics named in the official syllabus (section 2.10)

Compared with the official UGC NET syllabus PDF (code 87) on 26 December 2026.

### Concept notes

#### Languages and hierarchy

An **alphabet** Σ is a finite set of symbols. A **language** is any set of strings over Σ. Σ* is countable; the set of *all* languages over Σ is **uncountable** (diagonal argument). Since Turing machines are countable, some languages have no machine.

| Type | Grammar | Language | Machine | Rule form |
|---|---|---|---|---|
| 0 | Unrestricted | Recursively enumerable | Turing machine | α → β |
| 1 | Context-sensitive | CSL | Linear bounded automaton | \|α\| ≤ \|β\| |
| 2 | Context-free | CFL | Pushdown automaton | A → α |
| 3 | Regular | Regular | Finite automaton | A → aB or A → a |

Regular ⊂ DCFL ⊂ CFL ⊂ CSL ⊂ recursive ⊂ RE.

**Typical members**

| Language | Class |
|---|---|
| Strings with an even number of a's | Regular |
| aⁿbⁿ; wcwᴿ | DCFL |
| wwᴿ | CFL, not deterministic |
| aⁿbⁿcⁿ; ww | CSL, not CFL |
| Halting set | RE, not recursive |

#### Finite automata

DFA = (Q, Σ, δ, q₀, F). DFA, NFA and ε-NFA accept the same class. An NFA with n states may need up to **2ⁿ** DFA states.

- "Length divisible by k" or "number mod k": k states.
- "Contains a given substring of length n": n + 1 states. "Ends with a string of length n": n + 1 states.
- "The n-th symbol **from the end** is 1": NFA n + 1 states, DFA **2ⁿ**.
- **Myhill-Nerode:** the number of equivalence classes equals the number of states in the minimal DFA; infinite means not regular.

**Moore:** output depends on state; input length n gives n + 1 outputs. **Mealy:** output depends on state and input; gives n outputs.

**Regular expression identities:** `(a + b)* = (a*b*)* = (a* + b*)*`; `∅* = ε`; `r∅ = ∅`; `rε = r`. **Arden:** R = Q + RP gives `R = QP*` (if P does not contain ε).

**Pumping lemma (regular):** if L is regular, there is p so that each w in L with |w| ≥ p is xyz, |xy| ≤ p, |y| ≥ 1, xyⁱz in L for all i ≥ 0. It is used to prove a language is **not** regular. Satisfying it does not prove regularity.

#### Context-free languages

- **Ambiguous grammar:** some string has two parse trees (equivalently two leftmost derivations). **Inherently ambiguous language:** every grammar for it is ambiguous, for example {aⁱbʲcᵏ : i = j or j = k}.
- **CNF:** A → BC or A → a. A string of length n needs **2n − 1** steps. **CYK** uses CNF, O(n³).
- **GNF:** A → aα. n steps.
- **PDA** = finite automaton + stack. Nondeterministic PDA is **stronger** than deterministic PDA. Acceptance by final state and by empty stack are equivalent for NPDA.
- FA + 2 stacks = Turing machine power.

**Closure**

| Operation | Regular | DCFL | CFL | Recursive | RE |
|---|---|---|---|---|---|
| Union | Y | N | Y | Y | Y |
| Intersection | Y | N | N | Y | Y |
| Complement | Y | Y | N | Y | N |
| Concatenation | Y | N | Y | Y | Y |
| Kleene star | Y | N | Y | Y | Y |
| Intersection with regular | Y | Y | Y | Y | Y |

#### Turing machines

Multi-tape, multi-track, two-way infinite and nondeterministic machines have the **same** power as the basic TM. They may differ in speed.

**Church-Turing thesis:** every effectively computable function can be computed by a TM. It is a thesis, not a theorem.

- **Recursive (decidable):** a TM halts on every input. **RE (semi-decidable):** it halts and accepts members, may loop on others.
- **L is recursive if and only if both L and its complement are RE.**

#### Decidability

| Problem | Regular | CFL | Recursive | RE |
|---|---|---|---|---|
| Membership | D | D | D | U |
| Emptiness | D | D | U | U |
| Finiteness | D | D | U | U |
| Equivalence | D | U | U | U |
| Universality (= Σ*) | D | U | U | U |
| Intersection empty | D | U | U | U |

(D decidable, U undecidable. Ambiguity of a CFG is undecidable. Equivalence of DCFLs *is* decidable.)

- **Halting problem:** undecidable, but RE.
- **PCP:** undecidable (for alphabets of two or more symbols); decidable for one symbol.
- **Rice's theorem:** every non-trivial property of the *language* of a TM is undecidable. It does not concern properties of the machine itself, such as the number of states.
- **Reduction:** if A ≤ B and A is undecidable, B is undecidable.

**Russell's paradox** (the set of all sets that do not contain themselves) and Cantor's diagonal argument share the self-reference idea of the halting proof.

#### Compiler phases

```mermaid
flowchart LR
  S[Source] --> L[Lexical] --> P[Syntax] --> M[Semantic] --> I[Intermediate code] --> O[Optimisation] --> G[Code generation] --> T[Target]
```

The **symbol table** and **error handler** serve all phases. *Front end:* depends on the source language. *Back end:* depends on the target machine.

| Phase | Output | Finds |
|---|---|---|
| Lexical | Tokens (regular expressions, DFA; tool Lex) | Illegal character |
| Syntax | Parse tree (CFG; tool Yacc) | Missing bracket |
| Semantic | Annotated tree | Type mismatch, undeclared name |

**Token** (class), **lexeme** (actual text), **pattern** (rule).

#### Parsing

**Top-down** needs no left recursion and usually left factoring.

- Remove A → Aα | β: **A → βA', A' → αA' | ε**.
- **FIRST(α):** terminals that can begin strings from α. **FOLLOW(A):** terminals that can appear just after A; $ is in FOLLOW(start). FOLLOW never contains ε.
- **LL(1) condition** for A → α | β: FIRST sets are disjoint; if β gives ε, FIRST(α) and FOLLOW(A) are disjoint. An LL(1) grammar is unambiguous and not left-recursive.

**Bottom-up** (shift-reduce) builds a *rightmost derivation in reverse*. A **handle** is the substring reduced at each step.

| Parser | Power and size |
|---|---|
| LR(0) | Weakest; reduces on every input |
| SLR(1) | Reduces on FOLLOW |
| LALR(1) | Merges LR(1) states with the same core; used by Yacc |
| CLR(1) | Most powerful, most states |

LR(0) ⊂ SLR(1) ⊂ LALR(1) ⊂ CLR(1). States: LR(0) = SLR = LALR ≤ CLR. Every LL(1) grammar is LR(1). Merging to LALR may create **reduce-reduce** but never new shift-reduce conflicts.

**Operator precedence** parsing: no ε-productions and no two adjacent non-terminals.

Dangling else: shift-reduce conflict; normally solved by *shift*.

#### Semantics and run time

- **Synthesised** attributes: from children. **Inherited:** from parent or siblings.
- **S-attributed:** only synthesised; evaluated bottom-up. **L-attributed:** inherited attributes depend only on the parent and *left* siblings; evaluated in one left-to-right depth-first pass. Every S-attributed definition is L-attributed.

**Storage:** *static* (no recursion), *stack* (activation records, recursion), *heap* (arbitrary lifetime; garbage collection).

#### Intermediate code and optimisation

**Three-address code** forms: *quadruple* (op, arg1, arg2, result), *triple* (op, arg1, arg2; refers to positions), *indirect triple* (list of pointers to triples). Quadruples are easier to reorder.

**DAG** finds common subexpressions. **SSA:** each variable is assigned once; φ-functions join values.

| Optimisation | Example |
|---|---|
| Constant folding | 2 * 3 becomes 6 |
| Constant/copy propagation | x = 5; y = x becomes y = 5 |
| Common subexpression elimination | Compute a + b once |
| Dead code elimination | Remove unused assignment |
| Strength reduction | x * 2 becomes x + x |
| Loop-invariant code motion | Move a constant expression out of the loop |
| Induction variable elimination | |

**Basic block:** one entry, one exit. **Leaders:** first statement; target of a jump; statement after a jump. *Local* optimisation works in a block; *global* across blocks using **data-flow analysis**; *peephole* works on a small window of target code.

| Analysis | Direction |
|---|---|
| Reaching definitions, available expressions | Forward |
| Live variables, very busy expressions | Backward |

**Register allocation:** graph colouring of the interference graph; *spill* to memory when registers run out.

#### Further topics named in the official syllabus

**Regular grammars:** right-linear (A → aB) or left-linear (A → Ba), but *mixing* both kinds may generate a non-regular language.

**Equivalence of PDA and CFG:** any CFG becomes a one-state NPDA that expands variables and matches terminals; any NPDA becomes a CFG with variables [q, X, p].

**Constructing a Turing machine for aⁿbⁿ:** change the leftmost a to X, move right to the first b, change it to Y, move left to the X, repeat. Accept when only X and Y remain. It takes O(n²) steps on one tape.

**Universal Turing machine:** takes the description of a machine M and an input w, and simulates M on w. It is the idea behind the stored-program computer.

**Classifying complexity:** *tractable* problems are in P. P ⊆ NP ⊆ PSPACE ⊆ EXPTIME, and P ≠ EXPTIME. **Savitch:** NSPACE(f) ⊆ DSPACE(f²), so PSPACE = NPSPACE. *Intractable* is not *undecidable*: an intractable problem can be solved, but not efficiently.

**Precedence and associativity:** a grammar gives higher precedence to operators *lower* in the tree. Left recursion gives left associativity, right recursion right associativity.

```text
E -> E + T | T        (+ left associative, lowest)
T -> T * F | F        (* left associative)
F -> G ^ F | G        (^ right associative, highest)
G -> ( E ) | id
```

**Recursive descent:** one procedure for each non-terminal. *Predictive* parsing is recursive descent without backtracking; the table-driven form uses a stack and an LL(1) table.

**Filling the LL(1) table:** for A → α, put the rule in M[A, a] for every a in FIRST(α). If α can give ε, also in M[A, b] for every b in FOLLOW(A). Two entries in one cell: the grammar is not LL(1).

**Dependency graph:** nodes are attributes, edges show which must be computed first. An evaluation order is a *topological sort*; a cycle makes evaluation impossible.

**Type checking:** *static* or *dynamic*. A type expression may use array, pointer, record, product and function constructors. Type systems may allow coercion, overloading and polymorphism.

**Activation tree:** nodes are procedure calls; control flow is a depth-first walk. The live activations at any time form a path from the root, which is the run-time stack.

**Symbol table:** linear list, binary search tree or hash table; nested scopes use a stack of tables.

**Translating control flow:** Boolean expressions use *short-circuit* jumps. **Backpatching** fills in jump targets later by keeping lists (`truelist`, `falselist`, `nextlist`), so one pass is sufficient.

```text
if (a < b) x = 1; else x = 2;

100: if a < b goto 102
101: goto 104
102: x = 1
103: goto 105
104: x = 2
105:
```

**Array reference:** A[i] with lower bound low and width w: base + (i − low) × w = i × w + (base − low × w). The bracket can be computed at compile time.

**Flow graph and loops:** node d *dominates* n if each path from the entry to n passes d. A **back edge** n → d where d dominates n defines a *natural loop*.

**Instruction scheduling:** reorder instructions to avoid pipeline stalls without breaking dependencies; *list scheduling* works within a block, *software pipelining* overlaps loop iterations.

**Peephole examples:** remove a load just after a store of the same value, remove jumps to jumps, drop x = x + 0 and x = x * 1.

### Comparison to remember

| LL parser | LR parser |
|---|---|
| Top-down, leftmost derivation | Bottom-up, reverse rightmost |
| No left recursion | Left recursion is fine |
| Simpler | More powerful |

### Formulas

- DFA states from NFA: ≤ 2ⁿ
- Product automaton for intersection: ≤ m × n states
- CNF derivation: 2n − 1 steps; GNF: n steps
- Substrings of a string of length n with distinct symbols: n(n + 1)/2 + 1 (including ε)

### Solved examples

**1. DFA count.** Binary strings with even 0s and odd 1s: 2 × 2 = **4 states**.

**2. Divisible by 6 in binary.** 6 = 2 × 3. Minimal DFA has 3 + 1 = **4 states** (value mod 3, and ends in 0).

**3. Third symbol from the end is 1.** NFA 4 states; minimal DFA 2³ = **8**.

**4. Not regular.** L = {aⁿbⁿ}. Take aᵖbᵖ. y consists only of a's, so xy²z has more a's than b's. Contradiction.

**5. FIRST and FOLLOW.** S → AB; A → a | ε; B → b.
FIRST(A) = {a, ε}; FIRST(S) = {a, b}; FOLLOW(A) = {b}; FOLLOW(B) = {$}.

**6. Left recursion.** E → E + T | T becomes **E → T E', E' → + T E' | ε**.

**7. Ambiguity.** E → E + E | id. The string id + id + id has **2** parse trees.

**8. Three-address code** for a = b * −c + b * −c with a DAG: t1 = −c; t2 = b * t1; t3 = t2 + t2; a = t3.

**9. SDT.** E → E₁ * T {E.v = E₁.v × T.v} | T; T → T₁ + F {T.v = T₁.v + F.v} | F; F → num. For 2 * 3 + 4, + binds tighter here: 2 × (3 + 4) = **14**.

**10. Decidability.** "Does TM M accept a finite language?" is a non-trivial language property: **undecidable** by Rice. "Does M have more than 10 states?" is **decidable**.

### Common traps

- A subset of a regular language need not be regular.
- Every finite language is regular.
- CFLs are *not* closed under intersection and complement.
- The complement of a non-recursive RE language is not RE.
- FOLLOW does not include ε.
- LALR and SLR have equal numbers of states; they differ in lookaheads.

### Memory aids

- S-attributed: **S**ynthesised. L-attributed: **L**eft to right.
- CFL fails **I**ntersection and **C**omplement: "**IC** problem".

### Quick revision

- DFA = NFA in power; DPDA < NPDA; DTM = NTM in power.
- L and its complement RE ⇒ recursive.
- Halting: undecidable, RE.
- LR(0) ⊂ SLR ⊂ LALR ⊂ CLR.
- Yacc: LALR.
- Live variables: backward. Reaching definitions: forward.
- Quadruple has a result field; triple has not.

## Unit test

25 original questions on the whole unit. Give yourself 30 minutes. They are not previous-year questions.

**Q1.** The minimal DFA for binary strings whose fourth symbol from the end is 1 has

- (A) 5 states
- (B) 4 states
- (C) 16 states
- (D) 8 states

**Q2.** Which language is NOT context-free?

- (A) {aⁿbᵐ : n ≠ m}
- (B) {wwᴿ : w in {a, b}\*}
- (C) {aⁿbⁿ : n ≥ 0}
- (D) {aⁿbⁿcⁿ : n ≥ 0}

**Q3.** Match the language class with its machine.<br>
I. Regular, II. Context-free, III. Context-sensitive, IV. Recursively enumerable<br>
a. Turing machine, b. Linear bounded automaton, c. Finite automaton, d. Pushdown automaton

- (A) I-c, II-b, III-d, IV-a
- (B) I-c, II-d, III-a, IV-b
- (C) I-d, II-c, III-b, IV-a
- (D) I-c, II-d, III-b, IV-a

**Q4.** Context-free languages are NOT closed under

- (A) Union
- (B) Concatenation
- (C) Intersection
- (D) Kleene star

**Q5.** If a language L and its complement are both recursively enumerable, L is

- (A) Recursive
- (B) Regular
- (C) Context-free but not regular
- (D) Not recursively enumerable

**Q6.** Which problem is decidable?

- (A) Whether a context-free grammar generates an empty language
- (B) Whether a context-free grammar is ambiguous
- (C) Whether a Turing machine halts on every input
- (D) Whether two context-free grammars are equivalent

**Q7.** In Chomsky normal form, the derivation of a string of length 8 takes how many steps?

- (A) 16
- (B) 15
- (C) 7
- (D) 8

**Q8.** **Assertion (A):** Nondeterministic finite automata accept exactly the regular languages.<br>
**Reason (R):** The subset construction converts any NFA into an equivalent DFA.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

**Q9.** **Assertion (A):** Every subset of a regular language is regular.<br>
**Reason (R):** Every finite language is regular.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

**Q10.** In a compiler, the symbol table is used by

- (A) All phases
- (B) The code generator only
- (C) The lexical phase only
- (D) The parser only

**Q11.** For the grammar S → aSb | ε, FOLLOW(S) is

- (A) {a, b}
- (B) {$}
- (C) {b, $}
- (D) {b, ε}

**Q12.** After removing left recursion from A → Ab | Ac | d, the grammar is

- (A) A → A'd, A' → bA' | cA' | ε
- (B) A → dA', A' → A'b | A'c | ε
- (C) A → dA', A' → bA' | cA' | ε
- (D) A → bA | cA | d

**Q13.** Arrange the parsers in increasing power.<br>
A. LALR(1), B. LR(0), C. CLR(1), D. SLR(1)

- (A) B, A, D, C
- (B) B, D, C, A
- (C) B, D, A, C
- (D) D, B, A, C

**Q14.** Merging states of a CLR(1) parser to make an LALR(1) parser may introduce

- (A) A shift-reduce conflict that was not there
- (B) Left recursion
- (C) A shift-shift conflict
- (D) A reduce-reduce conflict

**Q15.** A bottom-up parser traces

- (A) A leftmost derivation
- (B) A leftmost derivation in reverse
- (C) A rightmost derivation from the start symbol
- (D) A rightmost derivation in reverse

**Q16.** An attribute whose value is computed from the attributes of a node's children is

- (A) Dynamic
- (B) Synthesised
- (C) Inherited
- (D) L-attributed only

**Q17.** Replacing i \* 4 inside a loop by a variable that is increased by 4 is

- (A) Dead code elimination
- (B) Loop unrolling
- (C) Strength reduction
- (D) Constant folding

**Q18.** Which is a backward data-flow analysis?

- (A) Available expressions
- (B) Live variable analysis
- (C) Reaching definitions
- (D) Constant propagation

**Q19.** Which statement about Rice's theorem is correct?

- (A) Every non-trivial property of the language accepted by a Turing machine is undecidable
- (B) Only the halting problem is undecidable
- (C) Every property of a Turing machine's code is undecidable
- (D) Every property of regular languages is undecidable

**Q20.** The expression a + b + a + b is compiled with left associativity: ((a+b)+a)+b. How many three-address operations are needed without algebraic rearrangement?

- (A) 4
- (B) 3
- (C) 2
- (D) 1

**Q21.** The number of states in the minimal DFA for binary strings containing the substring 101 is

- (A) 3
- (B) 5
- (C) 4
- (D) 8

**Q22.** Which statements are correct?<br>
I. Every LL(1) grammar is unambiguous.<br>
II. A left-recursive grammar can be LL(1).<br>
III. Yacc generates LALR(1) parsers.

- (A) I, II and III
- (B) II and III only
- (C) I and II only
- (D) I and III only

**Q23.** Recursion in a programming language requires

- (A) Static allocation only
- (B) Stack allocation of activation records
- (C) Heap allocation of all variables
- (D) No run-time storage

**Q24.** Which intermediate representation contains an explicit field for the result?

- (A) Syntax tree
- (B) Indirect triple
- (C) Triple
- (D) Quadruple

**Q25.** The regular expression (0 + 1)\*00 describes binary strings that

- (A) Begin with 00
- (B) Have even length
- (C) Contain 00 only once
- (D) End in 00

### Answer key

<details>
<summary>Show answers</summary>

1. **(C)** 2⁴ = 16, since the last four symbols must be remembered. The NFA needs only 5.
2. **(D)** One stack cannot match three counts. The other languages are accepted by pushdown automata.
3. **(D)** This is the Chomsky hierarchy with its recognisers.
4. **(C)** {aⁿbⁿcᵐ} ∩ {aᵐbⁿcⁿ} = {aⁿbⁿcⁿ}. The other three operations keep a language context-free.
5. **(A)** Run both machines in parallel; one must halt, so L is decidable.
6. **(A)** Emptiness is tested by finding generating symbols. The other three are standard undecidable problems.
7. **(B)** 2n-1 = 15: 7 steps A → BC and 8 steps A → a. In Greibach normal form it would be 8.
8. **(A)** The construction proves that an NFA has no more power than a DFA.
9. **(D)** {aⁿbⁿ} is a subset of the regular language a\*b\* but is not regular. R is true.
10. **(A)** Names are entered early and their types and addresses are used later.
11. **(C)** S is followed by b in aSb, and $ follows the start symbol. ε is never in a FOLLOW set.
12. **(C)** d must come first and the tail repeats. Rules such as A' → A'b are still left-recursive.
13. **(C)** LR(0) ⊂ SLR(1) ⊂ LALR(1) ⊂ CLR(1).
14. **(D)** States with the same core have the same shifts, so a new shift-reduce conflict cannot arise.
15. **(D)** It begins from the string and reduces handles. Top-down parsers produce leftmost derivations.
16. **(B)** Inherited attributes come from the parent or siblings.
17. **(C)** A costly multiplication becomes an addition. Folding evaluates constants at compile time.
18. **(B)** Liveness depends on future use. The others carry facts forward.
19. **(A)** It applies to properties of the language. The number of states, for example, is decidable.
20. **(B)** t1 = a+b, t2 = t1+a, t3 = t2+b. The second a+b is not a subexpression in this grouping.
21. **(C)** n+1 = 4: matched 0, 1, 2 or 3 symbols.
22. **(D)** Left recursion causes overlapping FIRST sets or endless expansion, so II is false.
23. **(B)** Several activations of one procedure exist together, so a single static record is insufficient.
24. **(D)** Triples refer to a result by position.
25. **(D)** Any prefix is allowed, then 00 at the end.

</details>
