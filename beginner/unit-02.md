# Unit 2 from zero: Computer System Architecture

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/02-computer-system-architecture.md)

This unit has 12 lessons and 106 detailed sub-topics.

**Practise the whole unit:** [56 questions in the same order](../practice/units/paper-2-unit-02.md).

## [1. Logic gates and Boolean algebra](unit-02/01-logic-gates-and-boolean-algebra.md)

AND, OR, NOT, NAND, NOR, XOR, XNOR and their laws

- All the laws of Boolean algebra, one by one
- Naming the laws: a favourite question
- Commutative, associative and distributive laws, explained
- De Morgan's laws, proved and drawn
- Absorption, idempotent and consensus, proved
- Laws of XOR and XNOR
- Gates with more than two inputs
- Building other gates from NAND
- Integrated circuits and logic families

## [2. K-maps and combinational circuits](unit-02/02-k-maps-and-combinational-circuits.md)

Simplifying, then building adders, decoders and multiplexers

- A four-variable map, worked
- Don't-care conditions
- Product of sums from a map
- Quine-McCluskey method
- Half adder and full adder
- Decoder and multiplexer, worked
- Reading a map with don't cares, worked
- Demultiplexer, decoder and multiplexer in one line each
- Selection lines from a number

## [3. Flip-flops and sequential circuits](unit-02/03-flip-flops-and-sequential-circuits.md)

Circuits that remember: registers, shift registers, counters, memory units

- Latch and flip-flop
- Excitation tables and conversion
- Designing a sequential circuit
- Shift registers, worked
- Counters, worked
- Memory unit: address and data lines
- Designing a down counter with JK flip-flops
- Set-up time, hold time and clock speed
- Joining counters

## [4. Data representation](unit-02/04-data-representation.md)

Writing numbers in bits: number systems, complements, fixed point, floating point, error detection codes

- Changing between number systems
- Codes: BCD, Excess-3, Gray and ASCII
- Complements and subtraction
- Floating point (IEEE 754), worked
- Multiplication: shift-add and Booth
- Division: restoring and non-restoring
- Error-detecting and error-correcting codes
- Adding and subtracting in other bases
- Fractions and quick base changes
- Hamming distance and the Hamming bound
- Finding the base from an equation; codes that complement themselves

## [5. Register transfer and microoperations](unit-02/05-register-transfer-and-microoperations.md)

Tiny steps that move and change data inside the processor: bus transfers, arithmetic, logic and shift steps

- Register transfer language
- Common bus with multiplexers and three-state buffers
- Arithmetic micro-operations
- Logic micro-operations and their uses
- Shift micro-operations, worked

## [6. Basic computer organization](unit-02/06-basic-computer-organization.md)

How an instruction is stored, fetched and carried out: instruction codes, timing, interrupts

- Stored program idea
- Registers of the basic computer
- Three kinds of instructions
- Instruction cycle with timing
- Interrupt cycle
- Hardwired and microprogrammed control
- Skip instructions, and what happens at an interrupt

## [7. Assembly and microprogrammed control](unit-02/07-assembly-and-microprogrammed-control.md)

Short word codes for machine instructions, and control signals stored as small programs

- A complete assembly program with a loop
- How a two-pass assembler works
- Subroutines
- Input-output programming
- Control memory and address sequencing
- Horizontal and vertical microinstructions, worked
- The 8085 microprocessor in brief
- Shift, rotate and carry, worked
- Blocks of a microprogrammed control unit
- Rewriting the slow part in assembly, worked

## [8. Central processing unit](unit-02/08-central-processing-unit.md)

The part that does the work: registers, stack, instruction formats, addressing modes, RISC and CISC

- General register organisation
- Stack organisation
- Instruction formats, one sum four ways
- All addressing modes, worked
- Status flags and program control
- RISC and CISC
- Matching addressing modes to uses
- Special registers and RISC, in exam words

## [9. Pipelining and vector processing](unit-02/09-pipelining-and-vector-processing.md)

Starting the next instruction before the last ends, like a factory line; hazards and array processors

- Parallel processing and Flynn's classes
- The instruction pipeline picture
- Arithmetic pipeline
- Speed-up, efficiency and throughput
- Hazards and stalls, worked
- Vector and array processors
- Reservation table and collisions
- Pipelined multiplication: carry-save adders
- Latency, delay and throughput
- A pipeline for multiplication
- Vector lanes, worked

## [10. Input-output organization](unit-02/10-input-output-organization.md)

Talking to keyboard and disk: interfaces, interrupts, priority, DMA, serial communication

- Peripheral devices and the I/O interface
- Asynchronous transfer: strobe and handshake
- Three modes of transfer compared
- Priority interrupt
- DMA in detail
- Serial communication and the I/O processor
- Kinds of interrupts
- Direction words: read and write
- Programmed I/O against DMA, worked
- Synchronous bus, and growing I/O helpers

## [11. Memory hierarchy](unit-02/11-memory-hierarchy.md)

Small fast memory near, big slow memory far: cache mapping, virtual memory, associative memory

- Main memory and memory chips
- Auxiliary memory
- Associative memory
- Cache mapping, all three worked
- Misses, replacement and writing
- Virtual memory and memory management hardware
- Ways to state memory performance
- Ordering the storage hierarchy
- Tag, line and word bits, worked

## [12. Multiprocessors](unit-02/12-multiprocessors.md)

Many processors sharing work: interconnection, arbitration, cache coherence, multicore

- Characteristics of multiprocessors
- Interconnection structures compared
- Interprocessor arbitration
- Communication and synchronisation
- Cache coherence and the MESI protocol
- Multicore processors and false sharing
- Gustafson's law and measuring supercomputers
- Finishing time with n processors
