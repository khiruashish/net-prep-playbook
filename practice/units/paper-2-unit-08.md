# Paper 2, Unit 8: questions on Theory of Computation and Compilers

[All question sets](../README.md) · [Lessons for this unit](../../beginner/unit-08.md)

52 questions in the order of the syllabus. They are original practice questions, **not** previous-year questions. Choose your answer first, then open the solution.

**Topics**

- 1. Theory of computation basics: Q1 to Q4
- 2. Regular languages: Q5 to Q12
- 3. Context-free languages: Q13 to Q20
- 4. Turing machines: Q21 to Q28
- 5. Unsolvable problems: Q29 to Q32
- 6. Lexical and syntax analysis: Q33 to Q40
- 7. Semantic analysis: Q41 to Q44
- 8. Run-time system and intermediate code: Q45 to Q48
- 9. Code generation and optimization: Q49 to Q52

## 1. Theory of computation basics

[Read the lesson first](../../beginner/unit-08/01-theory-of-computation-basics.md)

**Q1.** *Words.* How many words of length 3 are there over an alphabet of 4 letters?

- (A) 12
- (B) 81
- (C) 24
- (D) 64

<details><summary>Show answer</summary>

**(D)** 64

4³ = 64.

</details>

**Q2.** *Kleene star.* Which is always in L\*, whatever L is?

- (A) The empty word
- (B) A word of length 1
- (C) Nothing
- (D) Every single letter

<details><summary>Show answer</summary>

**(A)** The empty word

Zero words from L joined together give ε, even if L is empty.

</details>

**Q3.** *Counting.* Read the assertion and the reason, then choose.

- **Assertion A:** There are languages that no program can decide.
- **Reason R:** There are more languages than programs.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

Programs can be listed one by one. Languages cannot, as the diagonal argument shows.

</details>

**Q4.** *Operations.* L = {a, ab} and M = {b}. Match each operation with its result.

| | List I | | List II |
|---|---|---|---|
| **A** | L ∪ M | **I** | {ab, abb} |
| **B** | LM | **II** | ∅ |
| **C** | ML | **III** | {a, ab, b} |
| **D** | L ∩ M | **IV** | {ba, bab} |

Options:

- (A) A-III, B-II, C-I, D-IV
- (B) A-I, B-IV, C-III, D-II
- (C) A-III, B-I, C-IV, D-II
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(C)** A-III, B-I, C-IV, D-II

LM and ML differ: the order of joining matters.

</details>


## 2. Regular languages

[Read the lesson first](../../beginner/unit-08/02-regular-languages.md)

**Q5.** *Counting states.* What is the smallest number of states of a complete DFA over {0, 1} for binary words whose number of 1s divides by 5?

- (A) 32
- (B) 5
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(B)** 5

Only the remainder of the count of 1s matters: 0, 1, 2, 3 or 4. That is five states.

</details>

**Q6.** *Third from the end.* The smallest DFA for words over {a, b} whose third letter from the end is a has how many states?

- (A) 8
- (B) 3
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(A)** 8

The DFA must remember the last 3 letters: 2³ = 8 cases. An NFA needs only 4 states.

</details>

**Q7.** *Regular expression.* Which expression describes all words over {a, b} that contain **no** two a's side by side?

- (A) (a + b)\*bb(a + b)\*
- (B) (ab + ba)\*
- (C) (b + ab)\*
- (D) (b + ab)\*(a + ε)

<details><summary>Show answer</summary>

**(D)** (b + ab)\*(a + ε)

Every a must be followed by b, except perhaps the last one. (b + ab)\* alone misses words that end in a, such as "a".

</details>

**Q8.** *Not regular.* Which language is **not** regular?

- (A) Words that begin and end with the same letter
- (B) Words with equal numbers of a's and b's
- (C) Words whose length divides by 7
- (D) {aⁿbᵐ ∣ n, m ≥ 0}

<details><summary>Show answer</summary>

**(B)** Words with equal numbers of a's and b's

Comparing two counts without a limit needs unlimited memory. The other three need only a fixed number of states.

</details>

**Q9.** *Closure.* L and M are regular. Which languages must be regular too?

- **A.** L ∩ M
- **B.** The complement of L
- **C.** The reverse of L
- **D.** Every subset of L

Options:

- (A) B, C and D only
- (B) A, B and D only
- (C) A, B and C only
- (D) B only

<details><summary>Show answer</summary>

**(C)** A, B and C only

Subsets can be anything. For example, {aⁿbⁿ} is a subset of the regular language a\*b\*.

</details>

**Q10.** *Machines.* Match each idea with its fact.

| | List I | | List II |
|---|---|---|---|
| **A** | Moore machine | **I** | May have several arrows for one letter |
| **B** | Mealy machine | **II** | Output belongs to the state |
| **C** | NFA | **III** | Output belongs to the arrow |
| **D** | ε-NFA | **IV** | Can move without reading a letter |

Options:

- (A) A-II, B-III, C-I, D-IV
- (B) A-I, B-III, C-II, D-IV
- (C) A-IV, B-III, C-II, D-I
- (D) A-IV, B-II, C-I, D-III

<details><summary>Show answer</summary>

**(A)** A-II, B-III, C-I, D-IV

All of these can be turned into an ordinary DFA or into each other, as far as accepted words or outputs go.

</details>

**Q11.** *Expression to small DFA.* Put the usual steps from a regular expression to a smallest DFA in order.

- **A.** Build an NFA with ε-moves
- **B.** Join states that behave the same
- **C.** Write the regular expression
- **D.** Use the subset construction

Options:

- (A) C, B, A, D
- (B) B, C, D, A
- (C) C, D, B, A
- (D) C, A, D, B

<details><summary>Show answer</summary>

**(D)** C, A, D, B

The subset construction makes the DFA. Joining equal states comes last.

</details>

**Q12.** *Finite languages.* Read the assertion and the reason, then choose.

- **Assertion A:** Every finite language is regular.
- **Reason R:** Every regular language is finite.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

A finite union of single words is a regular expression, so A is true. But a\* is regular and has endlessly many words.

</details>


## 3. Context-free languages

[Read the lesson first](../../beginner/unit-08/03-context-free-languages.md)

**Q13.** *Ambiguous grammar.* Which grammar is ambiguous?

- (A) S → S + S ∣ a
- (B) S → aSa ∣ bSb ∣ c
- (C) S → aSb ∣ ε
- (D) S → aS ∣ b

<details><summary>Show answer</summary>

**(A)** S → S + S ∣ a

a + a + a has two parse trees. In the other grammars each word has only one.

</details>

**Q14.** *CNF steps.* A grammar is in Chomsky normal form. How many rule steps make a word of length 6?

- (A) 5
- (B) 12
- (C) 11
- (D) 6

<details><summary>Show answer</summary>

**(C)** 11

n − 1 = 5 steps make the variables and n = 6 steps make the letters: 2n − 1 = 11.

</details>

**Q15.** *Language of a grammar.* S → aSbb ∣ ε generates

- (A) {aⁿbⁿ ∣ n ≥ 0}
- (B) (abb)\*
- (C) {a²ⁿbⁿ ∣ n ≥ 0}
- (D) {aⁿb²ⁿ ∣ n ≥ 0}

<details><summary>Show answer</summary>

**(D)** {aⁿb²ⁿ ∣ n ≥ 0}

Every step puts one a on the left and two b's on the right.

</details>

**Q16.** *Which are context-free?.* Which languages are context-free?

- **A.** {aⁿbⁿcᵐ ∣ n, m ≥ 0}
- **B.** {aⁿbⁿcⁿ ∣ n ≥ 0}
- **C.** {aⁿbᵐcᵐ⁺ⁿ ∣ n, m ≥ 0}
- **D.** {ww ∣ w over {a, b}}

Options:

- (A) C only
- (B) A and C only
- (C) A and B only
- (D) A, B and C only

<details><summary>Show answer</summary>

**(B)** A and C only

One stack can check one pair, or nested pairs. It cannot check three equal counts or a plain copy.

</details>

**Q17.** *Closure.* The family of context-free languages is closed under

- **A.** Union
- **B.** Intersection
- **C.** Joining (concatenation)
- **D.** Complement

Options:

- (A) A and C only
- (B) C only
- (C) C and D only
- (D) A and D only

<details><summary>Show answer</summary>

**(A)** A and C only

The intersection of two CFLs can be {aⁿbⁿcⁿ}, which is not context-free. Because union is closed, complement cannot be.

</details>

**Q18.** *Cleaning a grammar.* Put the safe order of cleaning a grammar for CNF.

- **A.** Remove unit rules
- **B.** Remove ε-rules
- **C.** Remove useless symbols
- **D.** Break long right sides into pairs

Options:

- (A) B, C, D, A
- (B) B, D, C, A
- (C) B, A, C, D
- (D) B, A, D, C

<details><summary>Show answer</summary>

**(C)** B, A, C, D

Removing ε-rules can create unit rules, so it comes first.

</details>

**Q19.** *Automata and languages.* Match each machine with its language family.

| | List I | | List II |
|---|---|---|---|
| **A** | Finite automaton | **I** | Recursively enumerable |
| **B** | Pushdown automaton | **II** | Context-sensitive |
| **C** | Linear bounded automaton | **III** | Regular |
| **D** | Turing machine | **IV** | Context-free |

Options:

- (A) A-I, B-IV, C-III, D-II
- (B) A-III, B-IV, C-II, D-I
- (C) A-III, B-I, C-II, D-IV
- (D) A-III, B-I, C-IV, D-II

<details><summary>Show answer</summary>

**(B)** A-III, B-IV, C-II, D-I

More memory means a larger family: none, a stack, a tape as long as the input, an endless tape.

</details>

**Q20.** *Deterministic PDA.* Read the assertion and the reason, then choose.

- **Assertion A:** Deterministic and non-deterministic pushdown automata accept the same languages.
- **Reason R:** Even-length palindromes {wwᴿ} need a guess of where the middle is.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

No deterministic PDA accepts {wwᴿ}, but a non-deterministic one does. For finite automata, guessing adds no power.

</details>


## 4. Turing machines

[Read the lesson first](../../beginner/unit-08/04-turing-machines.md)

**Q21.** *Which class.* A Turing machine halts on every input. The language it accepts is

- (A) Recursively enumerable but not recursive
- (B) Always regular
- (C) Not computable
- (D) Recursive (decidable)

<details><summary>Show answer</summary>

**(D)** Recursive (decidable)

Always halting means that it always answers yes or no.

</details>

**Q22.** *Complement.* L and its complement are both recursively enumerable. Then L is

- (A) Not recursive
- (B) Regular
- (C) Recursive
- (D) Context-free

<details><summary>Show answer</summary>

**(C)** Recursive

Run both machines side by side. One of them must say yes, so there is always an answer.

</details>

**Q23.** *Same power.* Which changes give a Turing machine **more** power than the standard one?

- **A.** Several tapes
- **B.** A tape without end on both sides
- **C.** Non-deterministic moves
- **D.** Several heads on one tape

Options:

- (A) None of them
- (B) D only
- (C) B only
- (D) A and D only

<details><summary>Show answer</summary>

**(A)** None of them

None of them. They can make a machine quicker or easier to build, but it accepts the same languages.

</details>

**Q24.** *Closure.* Recursively enumerable languages are closed under

- **A.** Union
- **B.** Intersection
- **C.** Complement
- **D.** Joining (concatenation)

Options:

- (A) A only
- (B) A, B and C only
- (C) A and B only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

If they were closed under complement, the halting problem could be solved.

</details>

**Q25.** *Chomsky's families.* Order from smallest to largest.

- **A.** Context-sensitive
- **B.** Context-free
- **C.** Recursively enumerable
- **D.** Regular

Options:

- (A) C, B, A, D
- (B) D, B, A, C
- (C) B, D, A, C
- (D) D, A, B, C

<details><summary>Show answer</summary>

**(B)** D, B, A, C

Each family contains the one before it. (For context-free inside context-sensitive, the empty word is treated separately.)

</details>

**Q26.** *One move.* Put one step of a Turing machine in order.

- **A.** Write the new symbol
- **B.** Move the head and take the new state
- **C.** Read the symbol under the head
- **D.** Look up the rule for state and symbol

Options:

- (A) C, D, A, B
- (B) D, A, C, B
- (C) B, C, A, D
- (D) D, B, A, C

<details><summary>Show answer</summary>

**(A)** C, D, A, B

The rule δ(q, a) = (p, b, R) holds all of this in one line.

</details>

**Q27.** *Grammar types.* Match each type with the shape of its rules.

| | List I | | List II |
|---|---|---|---|
| **A** | Type 3 | **I** | The right side is never shorter than the left |
| **B** | Type 2 | **II** | A → aB or A → a |
| **C** | Type 1 | **III** | One variable on the left, anything on the right |
| **D** | Type 0 | **IV** | No limits, except a variable on the left |

Options:

- (A) A-IV, B-III, C-II, D-I
- (B) A-II, B-IV, C-III, D-I
- (C) A-I, B-II, C-III, D-IV
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(D)** A-II, B-III, C-I, D-IV

Every step to a lower number allows more.

</details>

**Q28.** *Linear bounded automaton.* Read the assertion and the reason, then choose.

- **Assertion A:** No linear bounded automaton accepts {aⁿbⁿcⁿ ∣ n ≥ 1}.
- **Reason R:** A linear bounded automaton may use only as much tape as the input needs.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

It can cross off one a, one b and one c in each round on the same cells, so it does accept the language.

</details>


## 5. Unsolvable problems

[Read the lesson first](../../beginner/unit-08/05-unsolvable-problems.md)

**Q29.** *Decidable.* Which are decidable?

- **A.** Does a given DFA accept a given word?
- **B.** Does a given Turing machine halt on a given input?
- **C.** Is the language of a given CFG finite?
- **D.** Is a given CFG ambiguous?

Options:

- (A) B and C only
- (B) A and C only
- (C) C only
- (D) A only

<details><summary>Show answer</summary>

**(B)** A and C only

For regular languages nearly every question can be decided, for Turing machines nearly none.

</details>

**Q30.** *Post.* The pairs are (upper, lower): 1 = (a, ab), 2 = (ba, a). Which order of pairs gives the same word above and below?

- (A) 2, 2
- (B) 1, 1
- (C) 1, 2
- (D) 2, 1

<details><summary>Show answer</summary>

**(C)** 1, 2

Above: a·ba = aba. Below: ab·a = aba.

</details>

**Q31.** *Rice.* Rice's theorem speaks about

- (A) non-trivial properties of the language of a Turing machine
- (B) the length of a program
- (C) properties of finite automata
- (D) the number of states of a machine

<details><summary>Show answer</summary>

**(A)** non-trivial properties of the language of a Turing machine

"Has the machine 5 states?" is about the machine, not about its language, and can be decided.

</details>

**Q32.** *Halting.* Read the assertion and the reason, then choose.

- **Assertion A:** The halting problem is recursively enumerable.
- **Reason R:** One can run the program and say "yes" when it stops.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

But if it never stops, no answer comes. So the problem is not decidable.

</details>


## 6. Lexical and syntax analysis

[Read the lesson first](../../beginner/unit-08/06-lexical-and-syntax-analysis.md)

**Q33.** *FIRST.* S → AB, A → a ∣ ε, B → b ∣ c. What is FIRST(S)?

- (A) {a, b, c, ε}
- (B) {a, ε}
- (C) {a, b, c}
- (D) {b, c}

<details><summary>Show answer</summary>

**(C)** {a, b, c}

A can vanish, so B's first letters count too. B cannot vanish, so ε is not in FIRST(S).

</details>

**Q34.** *FOLLOW.* S → AB, A → a ∣ ε, B → b ∣ c. What is FOLLOW(A)?

- (A) {b, c, $}
- (B) {b, c}
- (C) {a, b}
- (D) {$}

<details><summary>Show answer</summary>

**(B)** {b, c}

B comes right after A and never vanishes, so FOLLOW(A) = FIRST(B).

</details>

**Q35.** *Left recursion.* Which grammar replaces E → E + T ∣ T without left recursion?

- (A) E → E T X, X → + ∣ ε
- (B) E → T + E ∣ E
- (C) E → X T, X → T + ∣ ε
- (D) E → T X, X → + T X ∣ ε

<details><summary>Show answer</summary>

**(D)** E → T X, X → + T X ∣ ε

A → Aα ∣ β becomes A → βX, X → αX ∣ ε. Here α is "+ T" and β is "T".

</details>

**Q36.** *Tokens.* How many tokens has the C line: total = total + 25 ; ?

- (A) 7
- (B) 5
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(C)** 6

total, =, total, +, 25, ; are six tokens. Spaces are not tokens.

</details>

**Q37.** *Parser power.* Order these parsers from weakest to strongest.

- **A.** LR(0)
- **B.** LALR(1)
- **C.** LR(1)
- **D.** SLR(1)

Options:

- (A) D, B, A, C
- (B) A, B, D, C
- (C) B, D, C, A
- (D) A, D, B, C

<details><summary>Show answer</summary>

**(D)** A, D, B, C

SLR and LALR have equally many states. LR(1) can have many more.

</details>

**Q38.** *Parser ideas.* Match.

| | List I | | List II |
|---|---|---|---|
| **A** | LL(1) | **I** | Top-down, one symbol of look-ahead |
| **B** | Shift-reduce | **II** | One function for each variable |
| **C** | Recursive descent | **III** | Compares the strength of signs |
| **D** | Operator precedence | **IV** | Bottom-up with a stack |

Options:

- (A) A-II, B-I, C-IV, D-III
- (B) A-I, B-IV, C-II, D-III
- (C) A-I, B-III, C-IV, D-II
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-IV, C-II, D-III

LL reads left to right and makes a **leftmost** derivation; LR makes a rightmost one backwards.

</details>

**Q39.** *Conflicts.* Which statements are true?

- **A.** An ambiguous grammar is never LL(1)
- **B.** Every LR(1) grammar is also LL(1)
- **C.** A reduce-reduce conflict means that two rules fit
- **D.** Joining LR(1) states for LALR can make a new shift-reduce conflict

Options:

- (A) A and C only
- (B) A, C and D only
- (C) All of them
- (D) A and D only

<details><summary>Show answer</summary>

**(A)** A and C only

Joining states with the same core can create only new reduce-reduce conflicts.

</details>

**Q40.** *Lexer.* Read the assertion and the reason, then choose.

- **Assertion A:** A finite automaton is enough to find names and numbers.
- **Reason R:** The patterns of names and numbers are regular.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

Nested brackets are not regular, so they are left to the parser.

</details>


## 7. Semantic analysis

[Read the lesson first](../../beginner/unit-08/07-semantic-analysis.md)

**Q41.** *Attributes.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Synthesised attribute | **I** | Comes from the parent or from brothers |
| **B** | Inherited attribute | **II** | Comes from the children |
| **C** | S-attributed | **III** | Only synthesised attributes |
| **D** | L-attributed | **IV** | Can be worked out from left to right |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-I, B-III, C-II, D-IV
- (C) A-II, B-I, C-IV, D-III
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-III, D-IV

Every S-attributed definition is also L-attributed.

</details>

**Q42.** *Value.* E → E₁ + T {E.v = E₁.v + 2 × T.v} ∣ T {E.v = T.v}, and T is a number. What is the value of 3 + 4 + 1?

- (A) 8
- (B) 16
- (C) 11
- (D) 13

<details><summary>Show answer</summary>

**(D)** 13

3, then 3 + 8 = 11, then 11 + 2 = 13.

</details>

**Q43.** *Semantic error.* Which mistake is found by **semantic** analysis?

- (A) A letter that the language does not know
- (B) A missing semicolon
- (C) Adding a number to an array
- (D) An unclosed bracket

<details><summary>Show answer</summary>

**(C)** Adding a number to an array

Lexical analysis finds the unknown letter. The parser finds the other two.

</details>

**Q44.** *Dependency graph.* Put the steps of working out attributes in order.

- **A.** Work out the values
- **B.** Build the parse tree
- **C.** Draw arrows between attributes
- **D.** Find an order without contradictions

Options:

- (A) B, C, A, D
- (B) B, C, D, A
- (C) C, D, B, A
- (D) B, D, C, A

<details><summary>Show answer</summary>

**(B)** B, C, D, A

The third step is a topological sort. A cycle makes it impossible.

</details>


## 8. Run-time system and intermediate code

[Read the lesson first](../../beginner/unit-08/08-run-time-system-and-intermediate-code.md)

**Q45.** *Memory areas.* Match each area with its content.

| | List I | | List II |
|---|---|---|---|
| **A** | Code | **I** | Instructions |
| **B** | Static | **II** | Activation records |
| **C** | Stack | **III** | Global variables |
| **D** | Heap | **IV** | Memory asked for while running |

Options:

- (A) A-I, B-IV, C-II, D-III
- (B) A-I, B-III, C-II, D-IV
- (C) A-IV, B-III, C-I, D-II
- (D) A-III, B-I, C-II, D-IV

<details><summary>Show answer</summary>

**(B)** A-I, B-III, C-II, D-IV

Stack and heap usually grow towards each other.

</details>

**Q46.** *Quadruple.* Which quadruples belong to a = b + c × d?

- (A) (×, c, d, t1), (+, b, t1, t2), (=, t2, –, a)
- (B) (=, a, b, t1), (+, t1, c, t2), (×, t2, d, a)
- (C) (×, c, d, a), (+, a, b, a), (=, a, –, a)
- (D) (+, b, c, t1), (×, t1, d, t2), (=, t2, –, a)

<details><summary>Show answer</summary>

**(A)** (×, c, d, t1), (+, b, t1, t2), (=, t2, –, a)

Multiplication comes first. Its result gets the name t1.

</details>

**Q47.** *Activation record.* Which is **not** in an activation record?

- (A) The local variables
- (B) The return address
- (C) The code of the function
- (D) The parameters

<details><summary>Show answer</summary>

**(C)** The code of the function

The code exists only once, however often the function is called.

</details>

**Q48.** *DAG.* How many inner nodes (operations) has the DAG of (a + b) × (a + b)?

- (A) 3
- (B) 4
- (C) 1
- (D) 2

<details><summary>Show answer</summary>

**(D)** 2

The repeated part a + b is drawn only once: one + and one ×.

</details>


## 9. Code generation and optimization

[Read the lesson first](../../beginner/unit-08/09-code-generation-and-optimization.md)

**Q49.** *Optimisations.* Match each name with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | Constant folding | **I** | × 2 becomes a shift |
| **B** | Dead code removal | **II** | 3 × 4 becomes 12 |
| **C** | Loop-invariant motion | **III** | A fixed sum moves out of the loop |
| **D** | Strength reduction | **IV** | A line whose result is never used goes away |

Options:

- (A) A-I, B-IV, C-II, D-III
- (B) A-III, B-IV, C-II, D-I
- (C) A-IV, B-I, C-III, D-II
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(D)** A-II, B-IV, C-III, D-I

Common subexpressions are also worked out only once.

</details>

**Q50.** *Leaders.* 1: i = 1; 2: t = i × 4; 3: i = i + 1; 4: if i &lt; 10 goto 2; 5: x = t. How many basic blocks are there?

- (A) 3
- (B) 4
- (C) 5
- (D) 2

<details><summary>Show answer</summary>

**(A)** 3

Leaders are line 1 (start), 2 (target of the jump) and 5 (after the jump).

</details>

**Q51.** *Peephole.* Which can a peephole optimiser do?

- **A.** Remove a load directly after a store of the same value
- **B.** Remove a jump to the next line
- **C.** Move code between far-away functions
- **D.** Drop x = x + 0

Options:

- (A) A, C and D only
- (B) B and D only
- (C) A, B and D only
- (D) A, B and C only

<details><summary>Show answer</summary>

**(C)** A, B and D only

It looks only at a small window of neighbouring instructions.

</details>

**Q52.** *Registers.* Two values can share a register if

- (A) they have the same type
- (B) they are never needed at the same time
- (C) they have similar names
- (D) they are used in the same loop

<details><summary>Show answer</summary>

**(B)** they are never needed at the same time

In graph colouring, values that are alive together get an edge and so different colours.

</details>

---

[Previous: Unit 7](paper-2-unit-07.md) · [Next: Unit 9](paper-2-unit-09.md)
