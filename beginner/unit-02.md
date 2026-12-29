# Unit 2 from zero: Computer System Architecture

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/02-computer-system-architecture.md)

This unit has 12 lessons and 69 detailed sub-topics.

## [1. Logic gates and Boolean algebra](unit-02/01-logic-gates-and-boolean-algebra.md)

AND, OR, NOT, NAND, NOR, XOR, XNOR and their laws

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

## [3. Flip-flops and sequential circuits](unit-02/03-flip-flops-and-sequential-circuits.md)

Circuits that remember: registers, shift registers, counters, memory units

- Latch and flip-flop
- Excitation tables and conversion
- Designing a sequential circuit
- Shift registers, worked
- Counters, worked
- Memory unit: address and data lines

## [4. Data representation](unit-02/04-data-representation.md)

Writing numbers in bits: number systems, complements, fixed point, floating point, error detection codes

- Changing between number systems
- Codes: BCD, Excess-3, Gray and ASCII
- Complements and subtraction
- Floating point (IEEE 754), worked
- Multiplication: shift-add and Booth
- Division: restoring and non-restoring
- Error-detecting and error-correcting codes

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

## [7. Assembly and microprogrammed control](unit-02/07-assembly-and-microprogrammed-control.md)

Short word codes for machine instructions, and control signals stored as small programs

- A complete assembly program with a loop
- How a two-pass assembler works
- Subroutines
- Input-output programming
- Control memory and address sequencing
- Horizontal and vertical microinstructions, worked

## [8. Central processing unit](unit-02/08-central-processing-unit.md)

The part that does the work: registers, stack, instruction formats, addressing modes, RISC and CISC

- General register organisation
- Stack organisation
- Instruction formats, one sum four ways
- All addressing modes, worked
- Status flags and program control
- RISC and CISC

## [9. Pipelining and vector processing](unit-02/09-pipelining-and-vector-processing.md)

Starting the next instruction before the last ends, like a factory line; hazards and array processors

- Parallel processing and Flynn's classes
- The instruction pipeline picture
- Arithmetic pipeline
- Speed-up, efficiency and throughput
- Hazards and stalls, worked
- Vector and array processors

## [10. Input-output organization](unit-02/10-input-output-organization.md)

Talking to keyboard and disk: interfaces, interrupts, priority, DMA, serial communication

- Peripheral devices and the I/O interface
- Asynchronous transfer: strobe and handshake
- Three modes of transfer compared
- Priority interrupt
- DMA in detail
- Serial communication and the I/O processor

## [11. Memory hierarchy](unit-02/11-memory-hierarchy.md)

Small fast memory near, big slow memory far: cache mapping, virtual memory, associative memory

- Main memory and memory chips
- Auxiliary memory
- Associative memory
- Cache mapping, all three worked
- Misses, replacement and writing
- Virtual memory and memory management hardware

## [12. Multiprocessors](unit-02/12-multiprocessors.md)

Many processors sharing work: interconnection, arbitration, cache coherence, multicore

- Characteristics of multiprocessors
- Interconnection structures compared
- Interprocessor arbitration
- Communication and synchronisation
- Cache coherence and the MESI protocol
- Multicore processors and false sharing
