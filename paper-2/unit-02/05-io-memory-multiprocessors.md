# Input-output, memory and multiprocessors

[Back to Unit 2](../02-computer-system-architecture.md)

**Syllabus covered:** peripheral devices; I/O interface; asynchronous transfer; modes of transfer; priority interrupt; DMA; serial communication; main, auxiliary, associative, cache and virtual memory; memory management hardware; multiprocessors; interconnection; arbitration; synchronisation; cache coherence; multicore.

## Why an I/O interface?

**Start here.** A keyboard sends a few characters a second. The CPU runs billions of steps. The interface sits between them: it buffers data, converts signals and reports status.

| | Memory-mapped I/O | Isolated I/O |
|---|---|---|
| Address space | Shared with memory | Separate |
| Instructions | Ordinary load and store | IN and OUT |
| Cost | Loses some memory addresses | Extra control lines |

## Asynchronous transfer

The two sides have no common clock.

- **Strobe:** one signal says "data is ready". The sender does not know if it was taken.
- **Handshaking:** two signals, so each side confirms.

```mermaid
sequenceDiagram
  participant S as Source
  participant D as Destination
  S->>D: Data valid
  D->>S: Data accepted
  S->>D: Data no longer valid
  D->>S: Ready for new data
```

**Serial frames.** Asynchronous: start bit, data, parity, stop. At 9,600 bits/s with 1 + 8 + 1 bits per character: **960 characters/s**. Synchronous transfer sends blocks on a common clock, with less overhead.

## Modes of transfer

| Mode | CPU's work | Daily life |
|---|---|---|
| Programmed I/O | Asks again and again | Standing at the door for a parcel |
| Interrupt | Moves data when told | The bell rings |
| **DMA** | Starts it, then is told at the end | A guard receives the whole load |

**DMA** needs the start address, word count and direction. It takes the bus by *bus request* and *bus grant*.

- **Burst:** keeps the bus for the whole block. **Cycle stealing:** takes one bus cycle at a time.
- DMA requests are served between *bus cycles*; interrupts between *instructions*.

**Worked example.** A device gives 1 MB/s in 4-byte words, so one word arrives every 4 µs. The bus cycle is 0.1 µs. Cycle stealing takes 0.1/4 = **2.5%** of the bus time.

## Priority interrupt

If two devices interrupt together, who is first?

- **Daisy chain:** the acknowledge signal passes from device to device. The nearest to the CPU wins.
- **Parallel priority:** a priority encoder and a mask register.
- **Vectored:** the device gives the address of its routine. **Non-vectored:** the routine is at a fixed place and must search.

## Memory hierarchy

```mermaid
flowchart TD
  R["Registers: under 1 ns"] --> C["Cache: about 1 to 20 ns"]
  C --> M["Main memory: about 100 ns"]
  M --> S["SSD: about 100 µs"]
  S --> H["Hard disk: about 10 ms"]
```

Going down: larger, cheaper per bit, slower. It works because of **locality**: *temporal* (used again soon) and *spatial* (neighbours are used soon).

**Average access time.** With hit time h, miss rate m and miss penalty p: **h + m × p**. For 1 ns, 5%, 100 ns: **6 ns**.

**Trap.** Read the question. In *simultaneous* access, time = H·Tc + (1 − H)·Tm. In *hierarchical* access, time = H·Tc + (1 − H)(Tc + Tm).

## Cache mapping

**Start here.** The cache is smaller than memory, so where may a block go?

| Mapping | A block may go to | Theatre seats |
|---|---|---|
| Direct | One line: block mod lines | Numbered seat |
| Fully associative | Any line | Sit anywhere |
| k-way set | Any of k lines in one set: block mod sets | Numbered row, any seat |

**Worked example.** 32-bit addresses, 64 KB cache, 64-byte blocks. The cache has 1,024 lines.

| | Tag | Line or set | Offset |
|---|---|---|---|
| Direct | 16 | 10 | 6 |
| 4-way (256 sets) | 18 | 8 | 6 |
| Fully associative | 26 | – | 6 |

- **Misses (3 Cs):** compulsory (first use), capacity (cache too small), conflict (mapping). A fully associative cache has no conflict misses.
- **Write-through:** write to both. **Write-back:** write to memory only when a *dirty* block leaves.
- **On a write miss:** write-back usually goes with *write-allocate*; write-through with *no-write-allocate*.
- **Replacement:** LRU, FIFO, random. Direct mapping needs none.

## Associative memory

It is searched by **content**, not by address: "who has this tag?" All words are compared at once. It is fast but costly, and is used in the TLB and in cache tags. The *argument* register holds the search word, and the *key* register masks parts of it.

## Virtual memory

Programs use logical addresses. Hardware changes them to physical ones through a page table. The **TLB** keeps recent translations.

**Worked example.** TLB 10 ns, memory 100 ns, TLB hit rate 90%, one-level page table: 0.9 × 110 + 0.1 × 210 = **120 ns**.

More in [Unit 5](../05-system-software-operating-system.md). The memory management unit also checks protection: read, write, execute.

**Auxiliary memory.** Disk time = seek + rotational delay (half a turn on average) + transfer. At 7,200 rpm, half a turn is 60/7200/2 s = **4.17 ms**.

**Interleaving:** put neighbouring addresses in different modules, so that their accesses overlap.

## Multiprocessors

| | Tightly coupled | Loosely coupled |
|---|---|---|
| Memory | Shared | Each has its own |
| Talk by | Shared variables | Messages |
| Example | Multicore PC | Cluster |

**UMA:** equal memory time for all processors. **NUMA:** near memory is faster.

### Interconnection for p processors

| Network | Switches or links | Note |
|---|---|---|
| Shared bus | 1 | Cheap; becomes a bottleneck |
| Crossbar | p² switches | Non-blocking, costly |
| Omega (multistage) | (p/2) log₂ p switches of 2 × 2 | Can block |
| Hypercube, p = 2ⁿ | degree n, longest path n | Route by XOR of the addresses |
| Mesh, √p × √p | longest path 2(√p − 1) | Simple to build |

For p = 8: the Omega network has 3 stages of 4 = **12** switches. In a hypercube, from 010 to 111 the XOR is 101, so there are **2** hops.

**Arbitration** decides who gets the bus: daisy chain, parallel priority, or rotating priority.

### Synchronisation

Two processors must not enter a critical section together. Hardware gives an *atomic* instruction: test-and-set or compare-and-swap. Java's `AtomicInteger` uses compare-and-swap.

### Cache coherence

**Start here.** Two cores hold a copy of x = 5. One writes 6. The other still sees 5. Coherence stops this.

- **Snooping:** every cache watches the bus. Good for small systems.
- **Directory:** a table records who has a copy. Good for large systems.

**MESI states**

| State | Only copy? | Same as memory? |
|---|---|---|
| Modified | Yes | No |
| Exclusive | Yes | Yes |
| Shared | No | Yes |
| Invalid | – | – |

```mermaid
stateDiagram-v2
  I --> E: read miss, no other copy
  I --> S: read miss, others have it
  I --> M: write miss
  E --> M: write, no bus message
  S --> M: write, invalidate others
  M --> S: another core reads, write back
  E --> S: another core reads
  M --> I: another core writes
  S --> I: another core writes
```

**Expert note.** *False sharing:* two cores use different variables in the same cache block, so the block jumps between them. Java's `@Contended` adds padding to avoid it. **Coherence** is about one address; **consistency** is about the order of accesses to *different* addresses.

**Multicore:** several cores on one chip, usually with private L1 and L2 and a shared L3 cache.

## Check yourself

1. A direct-mapped cache has 128 lines. In which line does block 1,000 go?
2. A 2-way cache of 32 KB has 32-byte blocks. How many sets are there?
3. How many 2 × 2 switches are in a 16 × 16 Omega network?
4. Which transfer mode suits a fast disk?

<details>
<summary>Show answers</summary>

1. **104**. 1000 − 7 × 128.
2. **512**. 1,024 blocks ÷ 2.
3. **32**. 8 × 4.
4. **DMA**.

</details>
