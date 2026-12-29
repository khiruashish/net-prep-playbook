# Unit 8 from zero: Theory of Computation and Compilers

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/08-theory-of-computation-compilers.md)

This unit has 9 lessons and 71 detailed sub-topics.

**Practise the whole unit:** [52 questions in the same order](../practice/units/paper-2-unit-08.md).

## [1. Theory of computation basics](unit-08/01-theory-of-computation-basics.md)

What can a machine compute? Alphabets, strings, languages, countable sets

- Working with strings and languages
- Non-computational problems
- The diagonal argument
- Russell's paradox

## [2. Regular languages](unit-08/02-regular-languages.md)

Patterns a simple machine can check: DFA, NFA, regular expressions, pumping lemma, minimisation

- DFA, formally and by example
- NFA to DFA, worked
- Minimising a DFA, worked
- Regular expressions
- Regular grammars
- Pumping lemma, worked
- Lexical analysis as an application
- Reading regular expressions from UNIX tools
- When are two machines equivalent?
- More rules for regular languages
- Homomorphisms, substrings and final states

## [3. Context-free languages](unit-08/03-context-free-languages.md)

Grammars and machines with a stack: ambiguity, normal forms, pushdown automata

- Writing grammars, worked
- Ambiguity and how to remove it
- Cleaning a grammar
- Chomsky and Greibach forms, worked
- Pushdown automaton, worked
- Properties and the pumping lemma
- Linear and deterministic context-free languages
- Height and steps of a derivation
- Which counts can one stack check?
- Cleaning a grammar in the safe order

## [4. Turing machines](unit-08/04-turing-machines.md)

The simplest model of a full computer, and context-sensitive languages

- A Turing machine at work
- Variations of the Turing machine
- Models of computation and the Church-Turing thesis
- Recursive and recursively enumerable, compared
- Grammars and the Chomsky hierarchy
- The universal Turing machine
- Machines compared by power
- Primitive recursion and Ackermann's function
- Turing machines with several tapes

## [5. Unsolvable problems](unit-08/05-unsolvable-problems.md)

Questions no program can always answer: halting problem, decidability, Chomsky hierarchy

- The halting problem as a story
- Proving a problem undecidable by reduction
- Post correspondence problem, worked
- What is decidable? A table
- Measuring complexity: tractable and intractable

## [6. Lexical and syntax analysis](unit-08/06-lexical-and-syntax-analysis.md)

A compiler reads words, then grammar: tokens, top-down LL, bottom-up LR parsing

- Associativity and precedence
- Grammar transformations, worked
- FIRST and FOLLOW, worked
- Building and using an LL(1) table
- Bottom-up: shift and reduce, worked
- LR items and conflicts
- Operator precedence and error recovery
- What each compiler part produces
- FIRST, FOLLOW and table counting, worked
- Finding handles
- Start and end of LL and LR parsing

## [7. Semantic analysis](unit-08/07-semantic-analysis.md)

Checking meaning: attributes, syntax-directed translation, type checking

- Annotated parse tree, worked
- Inherited attributes, worked
- Dependency graph and evaluation order
- Type checking

## [8. Run-time system and intermediate code](unit-08/08-run-time-system-and-intermediate-code.md)

Storage while running, activation records, three-address code

- Storage organisation
- Activation tree and activation records
- Parameter passing mechanisms
- Symbol table
- Heap management and garbage collection
- Translating assignments and arrays
- Translating conditions, loops and calls
- Quadruples, triples and DAG, worked

## [9. Code generation and optimization](unit-08/09-code-generation-and-optimization.md)

Writing machine code, then making it faster: basic blocks, loops, data flow

- Basic blocks and flow graph, worked
- Local optimisation, worked
- Loop optimisation
- Peephole optimisation
- Global data-flow analysis
- Register allocation, worked
- Instruction scheduling
- Kinds of peephole optimisation
- Trees and optimisation, short facts
