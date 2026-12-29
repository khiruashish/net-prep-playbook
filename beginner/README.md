# Paper 2 from zero: beginner lessons

[Back to index](../README.md)

Short first lessons for people with **no computer background**: 91 topics in simple words, one page for each unit. Most have a worked example, an exam tip and a quick check. Read the lesson here first, then open the detailed notes for exam depth.

New to computers? Start with [Unit 2: logic gates](unit-02.md), and press the switches in the [logic lab](beginner/logic-lab.html ':ignore').

## [Unit 1: Discrete Structures and Optimization](unit-01.md)

- [Mathematical logic](unit-01.md?id=mathematical-logic): Rules for deciding if a statement is true: propositions, quantifiers (“for all”, “there exists”), normal forms, inference
- [Sets and relations](unit-01.md?id=sets-and-relations): Groups of things and links between them: equivalence relations, partial order, lattices
- [Counting and induction](unit-01.md?id=counting-and-induction): Counting without listing: permutations, combinations, pigeonhole, inclusion-exclusion, mathematical induction
- [Probability](unit-01.md?id=probability): How likely something is, and Bayes’ theorem for updating a guess after new facts
- [Group theory](unit-01.md?id=group-theory): Sets with one operation that follow fixed rules: groups, subgroups, cosets, homomorphism, rings, fields
- [Graph theory](unit-01.md?id=graph-theory): Dots joined by lines, like cities and roads: trees, Euler and Hamilton paths, shortest path, colouring, cut sets
- [Boolean algebra](unit-01.md?id=boolean-algebra): Algebra with 0 and 1, and simplifying functions
- [Optimization](unit-01.md?id=optimization): Finding the best plan within limits: linear programming, simplex, transportation, assignment, PERT-CPM

## [Unit 2: Computer System Architecture](unit-02.md)

- [Logic gates and Boolean algebra](unit-02.md?id=logic-gates-and-boolean-algebra): AND, OR, NOT, NAND, NOR, XOR, XNOR and their laws
- [K-maps and combinational circuits](unit-02.md?id=k-maps-and-combinational-circuits): Simplifying, then building adders, decoders and multiplexers
- [Flip-flops and sequential circuits](unit-02.md?id=flip-flops-and-sequential-circuits): Circuits that remember: registers, shift registers, counters, memory units
- [Data representation](unit-02.md?id=data-representation): Writing numbers in bits: number systems, complements, fixed point, floating point, error detection codes
- [Register transfer and microoperations](unit-02.md?id=register-transfer-and-microoperations): Tiny steps that move and change data inside the processor: bus transfers, arithmetic, logic and shift steps
- [Basic computer organization](unit-02.md?id=basic-computer-organization): How an instruction is stored, fetched and carried out: instruction codes, timing, interrupts
- [Assembly and microprogrammed control](unit-02.md?id=assembly-and-microprogrammed-control): Short word codes for machine instructions, and control signals stored as small programs
- [Central processing unit](unit-02.md?id=central-processing-unit): The part that does the work: registers, stack, instruction formats, addressing modes, RISC and CISC
- [Pipelining and vector processing](unit-02.md?id=pipelining-and-vector-processing): Starting the next instruction before the last ends, like a factory line; hazards and array processors
- [Input-output organization](unit-02.md?id=input-output-organization): Talking to keyboard and disk: interfaces, interrupts, priority, DMA, serial communication
- [Memory hierarchy](unit-02.md?id=memory-hierarchy): Small fast memory near, big slow memory far: cache mapping, virtual memory, associative memory
- [Multiprocessors](unit-02.md?id=multiprocessors): Many processors sharing work: interconnection, arbitration, cache coherence, multicore

## [Unit 3: Programming Languages and Computer Graphics](unit-03.md)

- [Language design and translation](unit-03.md?id=language-design-and-translation): How languages are designed and turned into machine steps: models, binding, virtual computers
- [Data types and control](unit-03.md?id=data-types-and-control): Kinds of data, and how a program chooses and repeats: abstraction, inheritance, subprograms
- [Programming in C](unit-03.md?id=programming-in-c): Variables, operators, loops, functions, arrays, pointers, structures, files, command-line arguments
- [Object-oriented programming](unit-03.md?id=object-oriented-programming): Building programs from objects that hold data and actions: class, object, encapsulation, polymorphism
- [Programming in C++](unit-03.md?id=programming-in-c): C with objects: constructors, overloading, templates, inheritance, virtual functions, exceptions
- [Web programming](unit-03.md?id=web-programming): Making web pages: HTML, DHTML, XML, scripting, Java, servlets, applets
- [Graphics basics](unit-03.md?id=graphics-basics): Drawing on a screen dot by dot: raster and random scan, line, circle and ellipse drawing, filling
- [2-D geometry and viewing](unit-03.md?id=_2-d-geometry-and-viewing): Move, turn and resize shapes with matrices; window to viewport; clipping lines and polygons
- [3-D graphics](unit-03.md?id=_3-d-graphics): Curves, surfaces, 3-D transforms, projection, and hiding surfaces you cannot see

## [Unit 4: Database Management Systems](unit-04.md)

- [Database concepts and architecture](unit-04.md?id=database-concepts-and-architecture): A database is an organised store of facts: schemas, instances, three levels, data independence
- [Data modelling](unit-04.md?id=data-modelling): Planning tables: ER diagrams, relational model, keys, constraints, relational algebra and calculus
- [SQL](unit-04.md?id=sql): The language for asking a database questions: create, insert, select, join, views, triggers, injection
- [Normalisation](unit-04.md?id=normalisation): Splitting tables to avoid repeated facts: functional dependency, 1NF to 5NF, BCNF
- [Transactions and concurrency](unit-04.md?id=transactions-and-concurrency): Many users at once without mistakes: ACID, serializability, locks, recovery
- [Query processing and optimization](unit-04.md?id=query-processing-and-optimization): How the database finds the fastest way to answer
- [Enhanced data models](unit-04.md?id=enhanced-data-models): Time-based, multimedia, deductive, XML, mobile, geographic and distributed databases
- [Data warehousing and mining](unit-04.md?id=data-warehousing-and-mining): A big store for analysis, and finding patterns: OLAP, association rules, classification, clustering
- [Big data and NoSQL](unit-04.md?id=big-data-and-nosql): Data too large for ordinary databases: Hadoop, MapReduce, CAP, key-value, document and graph stores

## [Unit 5: System Software and Operating System](unit-05.md)

- [System software](unit-05.md?id=system-software): Helper programs: assemblers, macro processors, compilers, interpreters, linkers, loaders, debuggers
- [Operating system basics](unit-05.md?id=operating-system-basics): The manager between you and the hardware: structure, services, system calls, booting
- [Process management](unit-05.md?id=process-management): A running program and its life: scheduling, communication, synchronisation, critical section, semaphores
- [Threads](unit-05.md?id=threads): Several workers inside one process
- [CPU scheduling](unit-05.md?id=cpu-scheduling): Who uses the processor next: FCFS, SJF, priority, round robin, multilevel queues
- [Deadlocks](unit-05.md?id=deadlocks): Everyone waits for everyone else: four conditions, prevention, Banker’s algorithm, detection, recovery
- [Memory management](unit-05.md?id=memory-management): Sharing memory: allocation, paging, segmentation, demand paging, page replacement, thrashing
- [Storage and files](unit-05.md?id=storage-and-files): Disk scheduling, disk structure, file access, directories, allocation methods, free space
- [Security and virtual machines](unit-05.md?id=security-and-virtual-machines): Protection, access control, authentication, attacks, hypervisors
- [Linux and Windows](unit-05.md?id=linux-and-windows): How two real systems do all of the above
- [Distributed systems](unit-05.md?id=distributed-systems): Many computers acting as one: network operating systems, clocks, remote calls, distributed files

## [Unit 6: Software Engineering](unit-06.md)

- [Software process models](unit-06.md?id=software-process-models): The steps of building software: waterfall, prototype, spiral, evolutionary, agile, web engineering
- [Requirements](unit-06.md?id=requirements): Writing down what the user needs: functional, non-functional, use cases, data-flow diagrams, SRS
- [Software design](unit-06.md?id=software-design): Planning before coding: architecture, coupling, cohesion, object-oriented design, interface design
- [Software quality](unit-06.md?id=software-quality): Is it good? McCall’s factors, ISO 9126, reviews, CMM levels, reliability
- [Estimation and scheduling](unit-06.md?id=estimation-and-scheduling): How big, how long, how much: LOC, function points, COCOMO, risk, project timeline
- [Testing](unit-06.md?id=testing): Finding mistakes: unit, integration, system, acceptance, black box, white box, path testing
- [Configuration management](unit-06.md?id=configuration-management): Tracking every change: versions, change control, audits, maintenance

## [Unit 7: Data Structures and Algorithms](unit-07.md)

- [Arrays, stacks, queues, linked lists](unit-07.md?id=arrays-stacks-queues-linked-lists): Ways of keeping data in line, like a stack of plates or a ticket queue
- [Trees](unit-07.md?id=trees): Family-tree shaped data: binary, search, AVL, B, B+, heaps, tries, forests
- [Graphs and hashing](unit-07.md?id=graphs-and-hashing): Networks of points, and finding data instantly from a computed address
- [Performance analysis](unit-07.md?id=performance-analysis): How time grows with input: big O, omega, theta, recurrences, master theorem
- [Searching and sorting](unit-07.md?id=searching-and-sorting): Linear and binary search; bubble, insertion, merge, quick, heap, radix sort
- [Design techniques](unit-07.md?id=design-techniques): Divide and conquer, greedy, dynamic programming, backtracking, branch and bound
- [Graph algorithms](unit-07.md?id=graph-algorithms): BFS, DFS, Dijkstra, Bellman-Ford, spanning trees, maximum flow
- [Complexity theory](unit-07.md?id=complexity-theory): Which problems are hard: P, NP, NP-complete, reductions, Cook’s theorem
- [Advanced algorithms](unit-07.md?id=advanced-algorithms): Number theory, polynomials and FFT, string matching, parallel, approximation and randomized methods

## [Unit 8: Theory of Computation and Compilers](unit-08.md)

- [Theory of computation basics](unit-08.md?id=theory-of-computation-basics): What can a machine compute? Alphabets, strings, languages, countable sets
- [Regular languages](unit-08.md?id=regular-languages): Patterns a simple machine can check: DFA, NFA, regular expressions, pumping lemma, minimisation
- [Context-free languages](unit-08.md?id=context-free-languages): Grammars and machines with a stack: ambiguity, normal forms, pushdown automata
- [Turing machines](unit-08.md?id=turing-machines): The simplest model of a full computer, and context-sensitive languages
- [Unsolvable problems](unit-08.md?id=unsolvable-problems): Questions no program can always answer: halting problem, decidability, Chomsky hierarchy
- [Lexical and syntax analysis](unit-08.md?id=lexical-and-syntax-analysis): A compiler reads words, then grammar: tokens, top-down LL, bottom-up LR parsing
- [Semantic analysis](unit-08.md?id=semantic-analysis): Checking meaning: attributes, syntax-directed translation, type checking
- [Run-time system and intermediate code](unit-08.md?id=run-time-system-and-intermediate-code): Storage while running, activation records, three-address code
- [Code generation and optimization](unit-08.md?id=code-generation-and-optimization): Writing machine code, then making it faster: basic blocks, loops, data flow

## [Unit 9: Data Communication and Computer Networks](unit-09.md)

- [Data communication](unit-09.md?id=data-communication): Sending bits: signals, bandwidth, Nyquist and Shannon, modulation, multiplexing, media, errors
- [Networks and topologies](unit-09.md?id=networks-and-topologies): How computers are joined: LAN, MAN, WAN, star, ring, bus, mesh, wireless
- [Network models](unit-09.md?id=network-models): Layers that share the job: OSI’s 7 layers and TCP/IP
- [Functions of the layers](unit-09.md?id=functions-of-the-layers): Framing, error control, flow control, medium access, routing, congestion control
- [Protocols and addressing](unit-09.md?id=protocols-and-addressing): The rules and addresses: IPv4, IPv6, subnetting, TCP, UDP, DNS, HTTP, email
- [Network security](unit-09.md?id=network-security): Keeping messages private: attacks, encryption, RSA, digital signatures, firewalls
- [Mobile technology](unit-09.md?id=mobile-technology): GSM, CDMA, handoff, mobile IP, SMS, wireless ad hoc networks
- [Cloud and Internet of Things](unit-09.md?id=cloud-and-internet-of-things): Renting computers over the internet (SaaS, PaaS, IaaS), and everyday objects that send data

## [Unit 10: Artificial Intelligence](unit-10.md)

- [Approaches to AI](unit-10.md?id=approaches-to-ai): What it means for a machine to be intelligent: Turing test, agents
- [Problem solving and search](unit-10.md?id=problem-solving-and-search): Finding a route to the goal: state space, heuristics, A\*, hill climbing, min-max, alpha-beta
- [Knowledge representation](unit-10.md?id=knowledge-representation): Storing facts so a machine can reason: logic, semantic networks, frames, production rules
- [Planning](unit-10.md?id=planning): Choosing a series of actions to reach a goal
- [Natural language processing](unit-10.md?id=natural-language-processing): Working with human language: grammar, parsing, meaning
- [Multi-agent systems](unit-10.md?id=multi-agent-systems): Several agents that talk, bargain and cooperate
- [Fuzzy sets](unit-10.md?id=fuzzy-sets): Truth in between, like “fairly tall”: membership, operations, fuzzy rules, defuzzification
- [Genetic algorithms](unit-10.md?id=genetic-algorithms): Improving answers as nature does: encoding, fitness, selection, crossover, mutation
- [Artificial neural networks](unit-10.md?id=artificial-neural-networks): Simple units that learn from examples: perceptron, layers, supervised and unsupervised learning
