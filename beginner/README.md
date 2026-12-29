# Paper 2 from zero: beginner lessons

[Back to index](../README.md)

Lessons for people with **no computer background**, in simple words: 91 lessons and 756 detailed sub-topics across all ten units. Each lesson starts with the basics, then explains every sub-topic, mostly with worked examples, tables or diagrams.

New to computers? Start with [logic gates](unit-02/01-logic-gates-and-boolean-algebra.md), and press the switches in the [logic lab](beginner/logic-lab.html ':ignore').

## [Unit 1: Discrete Structures and Optimization](unit-01.md)

- [Mathematical logic](unit-01/01-mathematical-logic.md): Rules for deciding if a statement is true: propositions, quantifiers (“for all”, “there exists”), normal forms, inference
- [Sets and relations](unit-01/02-sets-and-relations.md): Groups of things and links between them: equivalence relations, partial order, lattices
- [Counting and induction](unit-01/03-counting-and-induction.md): Counting without listing: permutations, combinations, pigeonhole, inclusion-exclusion, mathematical induction
- [Probability](unit-01/04-probability.md): How likely something is, and Bayes’ theorem for updating a guess after new facts
- [Group theory](unit-01/05-group-theory.md): Sets with one operation that follow fixed rules: groups, subgroups, cosets, homomorphism, rings, fields
- [Graph theory](unit-01/06-graph-theory.md): Dots joined by lines, like cities and roads: trees, Euler and Hamilton paths, shortest path, colouring, cut sets
- [Boolean algebra](unit-01/07-boolean-algebra.md): Algebra with 0 and 1, and simplifying functions
- [Optimization](unit-01/08-optimization.md): Finding the best plan within limits: linear programming, simplex, transportation, assignment, PERT-CPM

## [Unit 2: Computer System Architecture](unit-02.md)

- [Logic gates and Boolean algebra](unit-02/01-logic-gates-and-boolean-algebra.md): AND, OR, NOT, NAND, NOR, XOR, XNOR and their laws
- [K-maps and combinational circuits](unit-02/02-k-maps-and-combinational-circuits.md): Simplifying, then building adders, decoders and multiplexers
- [Flip-flops and sequential circuits](unit-02/03-flip-flops-and-sequential-circuits.md): Circuits that remember: registers, shift registers, counters, memory units
- [Data representation](unit-02/04-data-representation.md): Writing numbers in bits: number systems, complements, fixed point, floating point, error detection codes
- [Register transfer and microoperations](unit-02/05-register-transfer-and-microoperations.md): Tiny steps that move and change data inside the processor: bus transfers, arithmetic, logic and shift steps
- [Basic computer organization](unit-02/06-basic-computer-organization.md): How an instruction is stored, fetched and carried out: instruction codes, timing, interrupts
- [Assembly and microprogrammed control](unit-02/07-assembly-and-microprogrammed-control.md): Short word codes for machine instructions, and control signals stored as small programs
- [Central processing unit](unit-02/08-central-processing-unit.md): The part that does the work: registers, stack, instruction formats, addressing modes, RISC and CISC
- [Pipelining and vector processing](unit-02/09-pipelining-and-vector-processing.md): Starting the next instruction before the last ends, like a factory line; hazards and array processors
- [Input-output organization](unit-02/10-input-output-organization.md): Talking to keyboard and disk: interfaces, interrupts, priority, DMA, serial communication
- [Memory hierarchy](unit-02/11-memory-hierarchy.md): Small fast memory near, big slow memory far: cache mapping, virtual memory, associative memory
- [Multiprocessors](unit-02/12-multiprocessors.md): Many processors sharing work: interconnection, arbitration, cache coherence, multicore

## [Unit 3: Programming Languages and Computer Graphics](unit-03.md)

- [Language design and translation](unit-03/01-language-design-and-translation.md): How languages are designed and turned into machine steps: models, binding, virtual computers
- [Data types and control](unit-03/02-data-types-and-control.md): Kinds of data, and how a program chooses and repeats: abstraction, inheritance, subprograms
- [Programming in C](unit-03/03-programming-in-c.md): Variables, operators, loops, functions, arrays, pointers, structures, files, command-line arguments
- [Object-oriented programming](unit-03/04-object-oriented-programming.md): Building programs from objects that hold data and actions: class, object, encapsulation, polymorphism
- [Programming in C++](unit-03/05-programming-in-c.md): C with objects: constructors, overloading, templates, inheritance, virtual functions, exceptions
- [Web programming](unit-03/06-web-programming.md): Making web pages: HTML, DHTML, XML, scripting, Java, servlets, applets
- [Graphics basics](unit-03/07-graphics-basics.md): Drawing on a screen dot by dot: raster and random scan, line, circle and ellipse drawing, filling
- [2-D geometry and viewing](unit-03/08-2-d-geometry-and-viewing.md): Move, turn and resize shapes with matrices; window to viewport; clipping lines and polygons
- [3-D graphics](unit-03/09-3-d-graphics.md): Curves, surfaces, 3-D transforms, projection, and hiding surfaces you cannot see

## [Unit 4: Database Management Systems](unit-04.md)

- [Database concepts and architecture](unit-04/01-database-concepts-and-architecture.md): A database is an organised store of facts: schemas, instances, three levels, data independence
- [Data modelling](unit-04/02-data-modelling.md): Planning tables: ER diagrams, relational model, keys, constraints, relational algebra and calculus
- [SQL](unit-04/03-sql.md): The language for asking a database questions: create, insert, select, join, views, triggers, injection
- [Normalisation](unit-04/04-normalisation.md): Splitting tables to avoid repeated facts: functional dependency, 1NF to 5NF, BCNF
- [Transactions and concurrency](unit-04/05-transactions-and-concurrency.md): Many users at once without mistakes: ACID, serializability, locks, recovery
- [Query processing and optimization](unit-04/06-query-processing-and-optimization.md): How the database finds the fastest way to answer
- [Enhanced data models](unit-04/07-enhanced-data-models.md): Time-based, multimedia, deductive, XML, mobile, geographic and distributed databases
- [Data warehousing and mining](unit-04/08-data-warehousing-and-mining.md): A big store for analysis, and finding patterns: OLAP, association rules, classification, clustering
- [Big data and NoSQL](unit-04/09-big-data-and-nosql.md): Data too large for ordinary databases: Hadoop, MapReduce, CAP, key-value, document and graph stores

## [Unit 5: System Software and Operating System](unit-05.md)

- [System software](unit-05/01-system-software.md): Helper programs: assemblers, macro processors, compilers, interpreters, linkers, loaders, debuggers
- [Operating system basics](unit-05/02-operating-system-basics.md): The manager between you and the hardware: structure, services, system calls, booting
- [Process management](unit-05/03-process-management.md): A running program and its life: scheduling, communication, synchronisation, critical section, semaphores
- [Threads](unit-05/04-threads.md): Several workers inside one process
- [CPU scheduling](unit-05/05-cpu-scheduling.md): Who uses the processor next: FCFS, SJF, priority, round robin, multilevel queues
- [Deadlocks](unit-05/06-deadlocks.md): Everyone waits for everyone else: four conditions, prevention, Banker’s algorithm, detection, recovery
- [Memory management](unit-05/07-memory-management.md): Sharing memory: allocation, paging, segmentation, demand paging, page replacement, thrashing
- [Storage and files](unit-05/08-storage-and-files.md): Disk scheduling, disk structure, file access, directories, allocation methods, free space
- [Security and virtual machines](unit-05/09-security-and-virtual-machines.md): Protection, access control, authentication, attacks, hypervisors
- [Linux and Windows](unit-05/10-linux-and-windows.md): How two real systems do all of the above
- [Distributed systems](unit-05/11-distributed-systems.md): Many computers acting as one: network operating systems, clocks, remote calls, distributed files

## [Unit 6: Software Engineering](unit-06.md)

- [Software process models](unit-06/01-software-process-models.md): The steps of building software: waterfall, prototype, spiral, evolutionary, agile, web engineering
- [Requirements](unit-06/02-requirements.md): Writing down what the user needs: functional, non-functional, use cases, data-flow diagrams, SRS
- [Software design](unit-06/03-software-design.md): Planning before coding: architecture, coupling, cohesion, object-oriented design, interface design
- [Software quality](unit-06/04-software-quality.md): Is it good? McCall’s factors, ISO 9126, reviews, CMM levels, reliability
- [Estimation and scheduling](unit-06/05-estimation-and-scheduling.md): How big, how long, how much: LOC, function points, COCOMO, risk, project timeline
- [Testing](unit-06/06-testing.md): Finding mistakes: unit, integration, system, acceptance, black box, white box, path testing
- [Configuration management](unit-06/07-configuration-management.md): Tracking every change: versions, change control, audits, maintenance

## [Unit 7: Data Structures and Algorithms](unit-07.md)

- [Arrays, stacks, queues, linked lists](unit-07/01-arrays-stacks-queues-linked-lists.md): Ways of keeping data in line, like a stack of plates or a ticket queue
- [Trees](unit-07/02-trees.md): Family-tree shaped data: binary, search, AVL, B, B+, heaps, tries, forests
- [Graphs and hashing](unit-07/03-graphs-and-hashing.md): Networks of points, and finding data instantly from a computed address
- [Performance analysis](unit-07/04-performance-analysis.md): How time grows with input: big O, omega, theta, recurrences, master theorem
- [Searching and sorting](unit-07/05-searching-and-sorting.md): Linear and binary search; bubble, insertion, merge, quick, heap, radix sort
- [Design techniques](unit-07/06-design-techniques.md): Divide and conquer, greedy, dynamic programming, backtracking, branch and bound
- [Graph algorithms](unit-07/07-graph-algorithms.md): BFS, DFS, Dijkstra, Bellman-Ford, spanning trees, maximum flow
- [Complexity theory](unit-07/08-complexity-theory.md): Which problems are hard: P, NP, NP-complete, reductions, Cook’s theorem
- [Advanced algorithms](unit-07/09-advanced-algorithms.md): Number theory, polynomials and FFT, string matching, parallel, approximation and randomized methods

## [Unit 8: Theory of Computation and Compilers](unit-08.md)

- [Theory of computation basics](unit-08/01-theory-of-computation-basics.md): What can a machine compute? Alphabets, strings, languages, countable sets
- [Regular languages](unit-08/02-regular-languages.md): Patterns a simple machine can check: DFA, NFA, regular expressions, pumping lemma, minimisation
- [Context-free languages](unit-08/03-context-free-languages.md): Grammars and machines with a stack: ambiguity, normal forms, pushdown automata
- [Turing machines](unit-08/04-turing-machines.md): The simplest model of a full computer, and context-sensitive languages
- [Unsolvable problems](unit-08/05-unsolvable-problems.md): Questions no program can always answer: halting problem, decidability, Chomsky hierarchy
- [Lexical and syntax analysis](unit-08/06-lexical-and-syntax-analysis.md): A compiler reads words, then grammar: tokens, top-down LL, bottom-up LR parsing
- [Semantic analysis](unit-08/07-semantic-analysis.md): Checking meaning: attributes, syntax-directed translation, type checking
- [Run-time system and intermediate code](unit-08/08-run-time-system-and-intermediate-code.md): Storage while running, activation records, three-address code
- [Code generation and optimization](unit-08/09-code-generation-and-optimization.md): Writing machine code, then making it faster: basic blocks, loops, data flow

## [Unit 9: Data Communication and Computer Networks](unit-09.md)

- [Data communication](unit-09/01-data-communication.md): Sending bits: signals, bandwidth, Nyquist and Shannon, modulation, multiplexing, media, errors
- [Networks and topologies](unit-09/02-networks-and-topologies.md): How computers are joined: LAN, MAN, WAN, star, ring, bus, mesh, wireless
- [Network models](unit-09/03-network-models.md): Layers that share the job: OSI’s 7 layers and TCP/IP
- [Functions of the layers](unit-09/04-functions-of-the-layers.md): Framing, error control, flow control, medium access, routing, congestion control
- [Protocols and addressing](unit-09/05-protocols-and-addressing.md): The rules and addresses: IPv4, IPv6, subnetting, TCP, UDP, DNS, HTTP, email
- [Network security](unit-09/06-network-security.md): Keeping messages private: attacks, encryption, RSA, digital signatures, firewalls
- [Mobile technology](unit-09/07-mobile-technology.md): GSM, CDMA, handoff, mobile IP, SMS, wireless ad hoc networks
- [Cloud and Internet of Things](unit-09/08-cloud-and-internet-of-things.md): Renting computers over the internet (SaaS, PaaS, IaaS), and everyday objects that send data

## [Unit 10: Artificial Intelligence](unit-10.md)

- [Approaches to AI](unit-10/01-approaches-to-ai.md): What it means for a machine to be intelligent: Turing test, agents
- [Problem solving and search](unit-10/02-problem-solving-and-search.md): Finding a route to the goal: state space, heuristics, A\*, hill climbing, min-max, alpha-beta
- [Knowledge representation](unit-10/03-knowledge-representation.md): Storing facts so a machine can reason: logic, semantic networks, frames, production rules
- [Planning](unit-10/04-planning.md): Choosing a series of actions to reach a goal
- [Natural language processing](unit-10/05-natural-language-processing.md): Working with human language: grammar, parsing, meaning
- [Multi-agent systems](unit-10/06-multi-agent-systems.md): Several agents that talk, bargain and cooperate
- [Fuzzy sets](unit-10/07-fuzzy-sets.md): Truth in between, like “fairly tall”: membership, operations, fuzzy rules, defuzzification
- [Genetic algorithms](unit-10/08-genetic-algorithms.md): Improving answers as nature does: encoding, fitness, selection, crossover, mutation
- [Artificial neural networks](unit-10/09-artificial-neural-networks.md): Simple units that learn from examples: perceptron, layers, supervised and unsupervised learning
