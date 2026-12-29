# Unit 2 from zero: Computer System Architecture

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/02-computer-system-architecture.md)

## Logic gates and Boolean algebra

*AND, OR, NOT, NAND, NOR, XOR, XNOR and their laws*

A computer is made of millions of tiny switches. Each switch is off or on. We write off as **0** and on as **1**. One 0 or 1 is a **bit**. Numbers, letters, photos and songs are all stored as long rows of bits.

**Counting with 0 and 1.** In 235 the places are worth 100, 10 and 1. In binary the places are worth 8, 4, 2 and 1. So 1011 means 8 + 0 + 2 + 1 = 11.

You can press the switches yourself in the [logic lab](beginner/logic-lab.html ':ignore').

### The seven logic gates

A **logic gate** takes one or two bits in and gives one bit out. A **truth table** lists every possible input with its output. With n inputs it has 2ⁿ rows.

#### AND: A·B

![AND gate symbol](../assets/diagrams/gate-and.svg)

1 only when both inputs are 1. **Example:** A bank locker that needs your key and the bank’s key.

| A | B | Y |
|---|---|---|
| 0 | 0 | **0** |
| 0 | 1 | **0** |
| 1 | 0 | **0** |
| 1 | 1 | **1** |

#### OR: A + B

![OR gate symbol](../assets/diagrams/gate-or.svg)

1 when at least one input is 1. **Example:** A doorbell with a front button and a back button.

| A | B | Y |
|---|---|---|
| 0 | 0 | **0** |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | **1** |

#### NOT: A′

![NOT gate symbol](../assets/diagrams/gate-not.svg)

The opposite of its one input. **Example:** A fridge light: door closed, light off.

| A | Y |
|---|---|
| 0 | **1** |
| 1 | **0** |

#### NAND: (A·B)′

![NAND gate symbol](../assets/diagrams/gate-nand.svg)

AND, then flipped. 0 only when both inputs are 1. **Example:** An alarm that is quiet only when both doors are shut.

| A | B | Y |
|---|---|---|
| 0 | 0 | **1** |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | **0** |

#### NOR: (A + B)′

![NOR gate symbol](../assets/diagrams/gate-nor.svg)

OR, then flipped. 1 only when both inputs are 0. **Example:** A “room free” sign, lit when neither person is inside.

| A | B | Y |
|---|---|---|
| 0 | 0 | **1** |
| 0 | 1 | **0** |
| 1 | 0 | **0** |
| 1 | 1 | **0** |

#### XOR: A ⊕ B

![XOR gate symbol](../assets/diagrams/gate-xor.svg)

1 when the inputs are different. **Example:** A staircase light with a switch upstairs and one downstairs.

| A | B | Y |
|---|---|---|
| 0 | 0 | **0** |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | **0** |

#### XNOR: A ⊙ B

![XNOR gate symbol](../assets/diagrams/gate-xnor.svg)

1 when the inputs are the same. **Example:** Checking whether two answers match.

| A | B | Y |
|---|---|---|
| 0 | 0 | **1** |
| 0 | 1 | **0** |
| 1 | 0 | **0** |
| 1 | 1 | **1** |

**Universal gates.** NAND and NOR are universal: every other gate can be built from only NANDs, or only NORs. NOT from NAND: join both inputs, so (A·A)′ = A′. A NAND followed by that NOT gives AND.

### Boolean algebra

Three signs are enough. **A·B** (or AB) means A AND B. **A + B** means A OR B. **A′** means NOT A. The plus sign is not addition: 1 + 1 = 1, because "yes or yes" is still "yes". Work out brackets first, then NOT, then AND, then OR. The full table of laws is in [Boolean algebra](../paper-2/unit-01/06-boolean-algebra.md).

**Worked example.** Make A·B + A·B′ smaller.

1. Both parts contain A. Take it out: A·(B + B′).
2. B or not-B is always true, so B + B′ = 1.
3. A·1 = **A**.

We began with two ANDs, an OR and a NOT, and finished with one wire. Fewer gates means a cheaper, faster circuit that uses less power.

**Worked example.** Make A + A′·B smaller.

1. Distribute OR over AND: (A + A′)·(A + B).
2. A + A′ = 1.
3. 1·(A + B) = **A + B**.

**De Morgan's theorem in plain words.** "Not (tea and coffee)" means "no tea, or no coffee", so (A·B)′ = A′ + B′. "Not (tea or coffee)" means "no tea and no coffee", so (A + B)′ = A′·B′. Break the bar and change the sign.

### How to draw a circuit diagram

Take **Y = A·B + C′**. Work from the inside out and draw from left to right.

1. Write the inputs A, B and C on the left.
2. C has a bar, so C goes through a NOT gate.
3. A and B are multiplied, so they enter an AND gate.
4. The plus sign joins the two results in an OR gate.
5. The wire leaving the OR gate is Y.

![Circuit: A and B enter an AND gate, C enters a NOT gate, and both results enter an OR gate that gives Y](../assets/diagrams/circuit-ab-or-not-c.svg)

**The other way round.** Start at the inputs, write the result on the wire leaving each gate, and carry it to the next gate. The label on the last wire is the expression.

**Exam tip.** De Morgan changes both the letters and the sign. Changing only one of them is the usual wrong option.

**Quick check.** Which gate gives 1 only when its inputs are different?

<details>
<summary>Show the answer</summary>

XOR.

</details>

## K-maps and combinational circuits

*Simplifying, then building adders, decoders and multiplexers*

A **Karnaugh map (K-map)** is a truth table folded into a grid, so that neighbouring squares differ in only one letter. It helps you save gates without long algebra.

- Circle neighbouring 1s in groups of 1, 2, 4, 8 or 16.
- The letter that changes inside a group drops out.
- The edges wrap around. Bigger groups give shorter answers.
- Columns run 00, 01, 11, 10 (**Gray code**), not 00, 01, 10, 11.
- Every 1 must be in at least one group, and may be used twice.

**Worked example.** F(A, B, C) = Σ(1, 3, 5, 6, 7).

| A \\ BC | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| **0** | 0 | 1 | 1 | 0 |
| **1** | 0 | 1 | 1 | 1 |

1. The four 1s in columns 01 and 11 form one group. A changes and B changes, but C stays 1. The group gives **C**.
2. The 1 at A = 1, BC = 10 joins its neighbour at BC = 11. A and B stay 1, and C changes. The group gives **AB**.
3. F = **C + AB**.

Written out in full, F needs 9 gates (3 NOT, 5 AND, 1 OR). Now it needs 2. Try your own map in the [logic lab](beginner/logic-lab.html ':ignore').

A **don't care (X)** is an input that never happens; treat it as 1 only when that makes a group bigger. A **prime implicant** is a group that cannot grow. It is **essential** if it covers a 1 that no other group covers.

**Combinational circuits** depend only on the inputs right now, like a calculator key.

| Circuit | What it does | Remember |
|---|---|---|
| Half adder | Adds 2 bits: S = A ⊕ B, C = A·B | 1 XOR and 1 AND |
| Full adder | Adds 3 bits, with a carry coming in | 2 half adders and 1 OR |
| Multiplexer (MUX) | Picks one of many inputs, like a TV channel selector | 2ⁿ inputs need n select lines |
| Demultiplexer | Sends one input to one of many outputs | The reverse of a MUX |
| Decoder | Turns a code into one active line | n inputs, up to 2ⁿ outputs |
| Encoder | Turns one active line into a code | 2ⁿ inputs, n outputs |
| Comparator | Says whether A is greater, equal or smaller | Equality uses XNOR |

**Exam tip.** On an n-variable map, a group of 2ᵏ ones gives a term with n − k letters.

**Quick check.** How many select lines does an 8-to-1 multiplexer need?

<details>
<summary>Show the answer</summary>

3, because 2³ = 8.

</details>

## Flip-flops and sequential circuits

*Circuits that remember: registers, shift registers, counters, memory units*

**Sequential circuits** remember the past, like a lift that knows its floor. A **flip-flop** keeps one bit, called Q, until a clock pulse tells it to change. The **clock** is a steady tick that keeps every part in step.

| Type | At the clock tick | Next Q |
|---|---|---|
| SR | S = 1 sets, R = 1 resets; S = R = 1 is not allowed | S + R′Q |
| D | Copies the input D | D |
| JK | Like SR, but J = K = 1 flips Q | JQ′ + K′Q |
| T | T = 1 flips Q, T = 0 holds it | T ⊕ Q |

**Race-around** happens in a level-triggered JK when J = K = 1 and the clock stays high too long, so Q keeps flipping. A **master-slave** or edge-triggered flip-flop fixes it.

- **Register:** flip-flops side by side that store a number.
- **Shift register:** moves its bits one place per tick.
- **Counter:** steps through numbers. n flip-flops give at most 2ⁿ states.
- **Ripple counter:** passes the clock along, so it is slower. In a **synchronous** counter all flip-flops tick together.
- A ring counter has n states and a Johnson counter has 2n.

**Worked example.** A counter from 0 to 9 has 10 states. 2³ = 8 is too few and 2⁴ = 16 is enough, so it needs **4** flip-flops.

**Exam tip.** Learn the next-Q column. Most flip-flop questions need only that.

**Quick check.** A JK flip-flop has J = K = 1 and Q = 0. What is Q after the tick?

<details>
<summary>Show the answer</summary>

1. The JK flips.

</details>

## Data representation

*Writing numbers in bits: number systems, complements, fixed point, floating point, error detection codes*

Computers store everything in bits, so we need ways to write numbers, negatives and fractions with 0 and 1.

- **Decimal** uses base 10, **binary** base 2, **octal** base 8, **hexadecimal** base 16 (digits 0 to 9, then A to F for 10 to 15).

**Worked example.** Decimal 25 to binary: divide by 2 and note the remainders. 25→12 r1, 12→6 r0, 6→3 r0, 3→1 r1, 1→0 r1. Read upwards: 11001.

- **Binary to hex:** group in fours from the right. 1101 0110 = D6.

**Negative numbers.** **1's complement:** flip every bit. **2's complement:** flip every bit and add 1. Computers use 2's complement because subtraction becomes addition.

**Worked example.** −5 in 4 bits: 5 is 0101, flip to 1010, add 1 to get 1011.

With n bits, 2's complement covers −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1. For 8 bits that is −128 to 127.

**Fixed point** keeps the dot in one place. **Floating point** is like scientific notation: a sign, an exponent and a fraction. In IEEE 754 single precision these take 1, 8 and 23 bits, with an exponent bias of 127. Double precision uses 1, 11 and 52 bits, with bias 1023.

**Error detection:** a **parity bit** makes the count of 1s even (or odd). It catches any single wrong bit. **Hamming distance** is how many positions differ between two codes. To detect d errors you need distance d + 1; to correct d errors, 2d + 1.

**Exam tip.** Overflow in 2's complement happens when two numbers of the same sign give an answer of the opposite sign.

**Quick check.** What is hex 2F in decimal?

<details>
<summary>Show the answer</summary>

2 × 16 + 15 = 47.

</details>

## Register transfer and microoperations

*Tiny steps that move and change data inside the processor: bus transfers, arithmetic, logic and shift steps*

A **register** is a tiny, very fast box inside the processor that holds one number. A **microoperation** is one small step done on registers in one clock tick.

We write R2 ← R1, which means "copy R1 into R2". R1 keeps its value. A condition is written before a colon: P: R2 ← R1 means "do this only when P is 1".

- **Bus:** a shared set of wires, like a common road. Only one register may send at a time. A bus can be built from multiplexers or from **three-state buffers**.
- **Memory read:** DR ← M[AR]. AR holds the address (which box) and DR receives the data (what is inside).
- **Memory write:** M[AR] ← R1.
- **Arithmetic steps:** add, subtract (R1 + R2′ + 1), increment, decrement.
- **Logic steps:** work bit by bit. AND with 0 clears a bit (mask), OR with 1 sets it, XOR with 1 flips it.
- **Shift steps:** a **logical shift** fills with 0. A **circular shift** brings the lost bit back to the other end. An **arithmetic shift** keeps the sign.

**Worked example.** Shift 0110 (6) left by one: 1100 = 12. A left shift doubles. Shift 0110 right by one: 0011 = 3. A right shift halves.

**Worked example.** Bus for 8 registers of 16 bits each: you need 16 multiplexers (one per bit), each 8-to-1 (one input per register).

**Exam tip.** An arithmetic left shift overflows if the sign bit changes.

**Quick check.** R1 = 1010. What is R1 after XOR with 1111?

<details>
<summary>Show the answer</summary>

0101. Every bit flips.

</details>

## Basic computer organization

*How an instruction is stored, fetched and carried out: instruction codes, timing, interrupts*

A program is a list of instructions kept in memory. The processor repeats one loop for each of them, called the **instruction cycle**.

- **Fetch:** get the instruction from memory.
- **Decode:** work out what it asks for.
- **Get the address and the data** if it needs any.
- **Execute:** do it. Then move to the next one.

It is like cooking from a recipe book: read a line, understand it, take the item from the shelf, do the step.

An **instruction** has an **opcode** (what to do) and an **address** (where the data is). With a 16-bit instruction and a 12-bit address, 4 bits remain, which allow 2⁴ = 16 codes.

Important registers: **PC** (address of the next instruction), **IR** (the current instruction), **AR** (an address), **DR** (data), **AC** (accumulator, holds results).

**Worked example.** Fetch in register language: AR ← PC. Then IR ← M[AR] and PC ← PC + 1.

An **interrupt** is a signal that says "please stop and look at this", like a phone ringing while you cook. The processor saves its place, runs a short service program, and then returns.

**Hardwired control** makes the control signals with gates: fast but hard to change. **Microprogrammed control** reads them from a small memory: slower but easy to change.

**Exam tip.** Direct address: the field gives the location of the data. Indirect address: it gives the location where the address is kept, so one more memory visit is needed.

**Quick check.** A memory has 4096 words. How many address bits are needed?

<details>
<summary>Show the answer</summary>

12, because 2¹² = 4096.

</details>

## Assembly and microprogrammed control

*Short word codes for machine instructions, and control signals stored as small programs*

**Machine language** is only 0s and 1s. **Assembly language** replaces those with short words, such as ADD, LDA (load) and STA (store). A program called an **assembler** changes it back to machine code.

**Worked example.** Add two numbers in a simple assembly language: LDA A (load A), ADD B (add B), STA C (store the answer in C), HLT (stop).

- A **label** is a name for a memory place.
- A **pseudo-instruction** (such as ORG or END) guides the assembler and does not become machine code.
- A **two-pass assembler** first notes where each label is, then translates. It needs two passes because a label may be used before it is defined.

**Microprogrammed control.** Every machine instruction needs several tiny control signals. We can store those signals as rows in a **control memory**. One row is a **microinstruction**, and a full list for one instruction is a **microprogram**.

- **Horizontal format:** one bit per signal. Wide, fast, many signals at once.
- **Vertical format:** signals are encoded. Narrow, but needs a decoder and is slower.

**Worked example.** 64 signals of which only one is active at a time: horizontal needs 64 bits, vertical needs 6 bits, because 2⁶ = 64.

**Exam tip.** Control memory is usually ROM. The part that picks the next microinstruction is called the **microprogram sequencer**.

**Quick check.** Which control unit is easier to change later?

<details>
<summary>Show the answer</summary>

Microprogrammed, because you only change what is stored.

</details>

## Central processing unit

*The part that does the work: registers, stack, instruction formats, addressing modes, RISC and CISC*

The **central processing unit (CPU)** has three parts: **registers** (hold data), the **ALU** (does arithmetic and logic) and the **control unit** (gives orders).

A **stack** is a pile where the last item in is the first out, like plates. **PUSH** adds to the top and **POP** removes from it.

**Instruction formats** by number of addresses:

- Three: ADD R1, A, B. Two: ADD R1, B. One: ADD B, using the accumulator. Zero: ADD, using the top two items of the stack.

**Addressing modes** say where the data is:

- **Immediate:** the data is inside the instruction. "Take 5."
- **Direct:** the instruction gives the data's address.
- **Indirect:** it gives a place that holds the address.
- **Register** and **register indirect:** the same two ideas using a register.
- **Relative:** address = PC + offset. **Indexed:** address = base address + index register, useful for arrays.

**Worked example.** PC is 201 after fetching, and the offset is 50. The relative address is 251.

**Worked example.** Evaluate the postfix 3 4 × 5 +: push 3, push 4, × gives 12, push 5, + gives 17.

**RISC** has few simple instructions of equal length, many registers, and only load and store touch memory. **CISC** has many complex instructions of different lengths.

**Exam tip.** Immediate mode needs no memory visit for data, direct needs one, and indirect needs two.

**Quick check.** Which mode suits walking through an array?

<details>
<summary>Show the answer</summary>

Indexed. You only change the index.

</details>

## Pipelining and vector processing

*Starting the next instruction before the last ends, like a factory line; hazards and array processors*

**Pipelining** starts the next instruction before the last one ends. Think of laundry: while the first load dries, the second one washes.

With k stages and n instructions, time = (k + n − 1) clock ticks. Without a pipeline it is n × k ticks.

**Worked example.** 5 stages, 100 instructions: 5 + 100 − 1 = 104 ticks instead of 500. Speed-up = 500 / 104 ≈ 4.8. The best possible is 5, the number of stages.

**Hazards** are things that make the pipeline wait:

- **Structural:** two instructions need the same hardware at once.
- **Data:** one needs a result that is not ready. Fixes: **forwarding**, or a pause called a **stall**.
- **Control:** a jump changes which instruction comes next. Fixes: **branch prediction**, delayed branch.

Data hazards have three names: **RAW** (read after write, a true dependency), **WAR** and **WAW**.

**Flynn's classification** counts instruction and data streams: **SISD** (ordinary single processor), **SIMD** (one order, many data items), **MISD** (rare), **MIMD** (many processors).

**Vector processing** applies one operation to a whole list of numbers at once. **Array processors** use many calculating units together, which is SIMD.

**Exam tip.** The clock tick must fit the slowest stage plus the latch delay. Stages of 10, 12 and 8 ns with a 1 ns latch need a 13 ns tick.

**Quick check.** 4 stages and 10 instructions: how many ticks?

<details>
<summary>Show the answer</summary>

4 + 10 − 1 = 13.

</details>

## Input-output organization

*Talking to keyboard and disk: interfaces, interrupts, priority, DMA, serial communication*

Keyboards, disks and printers are far slower than the processor and speak in different ways. An **I/O interface** sits between them, like a translator.

Three ways to move data:

- **Programmed I/O:** the CPU keeps asking "ready yet?". Simple but wasteful.
- **Interrupt-driven I/O:** the device calls the CPU when it is ready.
- **DMA (direct memory access):** a DMA controller moves a whole block between device and memory, and tells the CPU only at the end. Best for disks.

In DMA, **burst mode** takes the bus for the whole block. **Cycle stealing** takes one bus cycle at a time.

**Memory-mapped I/O** treats devices like memory addresses. **Isolated I/O** uses separate addresses and special instructions.

**Priority:** if two devices call together, who goes first? **Daisy chaining** connects them in a line, and the one nearest the CPU wins. **Polling** asks each in turn using software.

**Handshaking** uses two signals, "data is ready" and "data received", so neither side runs ahead.

**Serial communication** sends one bit after another. **Asynchronous** serial adds a start bit and stop bits to each character. **Synchronous** sends long blocks with a shared clock.

**Worked example.** 1 start, 8 data and 1 stop bit at 9600 bits per second: each character uses 10 bits, so 960 characters per second.

**Exam tip.** A **vectored** interrupt tells the CPU where its service program is. A **non-maskable** interrupt cannot be ignored.

**Quick check.** Which method frees the CPU most during a large disk read?

<details>
<summary>Show the answer</summary>

DMA.

</details>

## Memory hierarchy

*Small fast memory near, big slow memory far: cache mapping, virtual memory, associative memory*

Fast memory is costly and small. Cheap memory is big and slow. So computers use layers: **registers → cache → main memory (RAM) → disk**. It is like keeping today's books on your desk, others on a shelf and the rest in a library.

This works because of **locality**: programs reuse the same data soon (**temporal**) and nearby data next (**spatial**).

A **hit** means the data was found in the cache. A **miss** means we must go to main memory.

**Worked example.** Hit rate 90%, cache 10 ns, memory 100 ns. If a miss checks the cache and then memory: average = 10 + 0.1 × 100 = 20 ns.

**Cache mapping:**

- **Direct:** each block has one fixed line: block number mod number of lines. Simple, but clashes happen.
- **Fully associative:** any block goes anywhere. Flexible, but costly to search.
- **Set associative:** a fixed set, any place inside it. A middle path.

**Worked example.** Cache of 1024 lines, 16-byte blocks, 32-bit address, direct mapping: offset 4 bits, line 10 bits, tag 32 − 14 = 18 bits.

**Write-through** updates memory every time. **Write-back** updates it only when the block leaves the cache.

**Virtual memory** lets a program use more memory than the RAM has, by keeping some pages on disk. The **TLB** is a small cache for page addresses. **Associative memory** is searched by content, not by address.

**Exam tip.** RAM loses data without power. **SRAM** (used in cache) is faster; **DRAM** (used in main memory) needs refreshing.

**Quick check.** In direct mapping with 8 lines, where does block 21 go?

<details>
<summary>Show the answer</summary>

21 mod 8 = line 5.

</details>

## Multiprocessors

*Many processors sharing work: interconnection, arbitration, cache coherence, multicore*

A **multiprocessor** is one computer with several processors sharing the work, like several cooks in one kitchen.

- **Tightly coupled:** they share one memory. Fast, but they compete for it.
- **Loosely coupled:** each has its own memory, and they send messages.

**Ways to connect them:** a **common bus** (cheap, only one transfer at a time), a **crossbar switch** (a switch at every crossing, fast but costly), a **multistage network** (small switches in steps), and a **hypercube** (2ⁿ processors, each joined to n neighbours).

**Worked example.** A hypercube with 16 processors: 2⁴ = 16, so each has 4 neighbours, and the longest route is 4 steps.

**Arbitration** decides who uses the bus next: daisy chain, polling, or a fixed or rotating priority.

**Synchronisation** stops two processors changing the same data together. A **test-and-set** instruction checks and locks a variable in one step that cannot be interrupted.

**Cache coherence:** each processor has its own cache. If one changes a value, the others may hold an old copy. **Snooping** makes every cache watch the bus. **Write-invalidate** tells the others to throw their copy away, and **write-update** sends them the new value. **MESI** labels each block Modified, Exclusive, Shared or Invalid.

**Multicore** means several processors on one chip.

**Amdahl's law:** speed-up = 1 / (s + (1 − s)/n), where s is the part that cannot be shared.

**Worked example.** 20% cannot be shared and there are 4 processors: 1 / (0.2 + 0.8/4) = 1 / 0.4 = 2.5 times.

**Exam tip.** Even with endless processors, Amdahl's limit is 1/s. For s = 20% that is 5.

**Quick check.** A crossbar joins 8 processors to 8 memories. How many crossing points?

<details>
<summary>Show the answer</summary>

8 × 8 = 64.

</details>

[Previous unit](unit-01.md) · [Next unit](unit-03.md)
