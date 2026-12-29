# Input-output organization

[Back to Unit 2 lessons](../unit-02.md) · [Detailed notes for this unit](../../paper-2/02-computer-system-architecture.md)

*Talking to keyboard and disk: interfaces, interrupts, priority, DMA, serial communication*

**In this lesson:** the basics; Peripheral devices and the I/O interface; Asynchronous transfer: strobe and handshake; Three modes of transfer compared; Priority interrupt; DMA in detail; Serial communication and the I/O processor; Kinds of interrupts; Direction words: read and write; Programmed I/O against DMA, worked; Synchronous bus, and growing I/O helpers.

**Exam weight:** 19 questions in 12 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## Peripheral devices and the I/O interface

**Peripherals** are the keyboard, mouse, screen, printer and disk. They need an interface because they are slower, use other signals and other data codes, and work in their own ways.

| | Memory-mapped I/O | Isolated I/O |
|---|---|---|
| Addresses | Shared with memory | Separate |
| Instructions | Ordinary load and store | Special IN and OUT |
| Loses | Some memory addresses | Nothing, but needs extra control lines |

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q87.

## Asynchronous transfer: strobe and handshake

Two devices with different clocks need a signal to agree.

- **Strobe:** one signal says "take it now". The sender never learns whether the data was taken.
- **Handshake:** two signals. "Data valid" from the sender, "data accepted" from the receiver. Safer.

```mermaid
sequenceDiagram
  Sender->>Receiver: Data on the bus, valid = 1
  Receiver->>Sender: accepted = 1
  Sender->>Receiver: valid = 0
  Receiver->>Sender: accepted = 0 (ready again)
```

## Three modes of transfer compared

| | Programmed | Interrupt | DMA |
|---|---|---|---|
| CPU while waiting | Keeps asking | Does other work | Does other work |
| CPU moves the data | Yes | Yes | No |
| Good for | Very simple systems | Keyboard | Disk, network |

**Worked example.** A disk sends 1 MB. With interrupts for each 4-byte word there would be 262,144 interrupts. With DMA there is one, at the end.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q65; [June 2025](../../previous-papers/sessions/june-2025.md) Q89.

## Priority interrupt

- **Software polling:** ask each device in order. Cheap but slow.
- **Daisy chain (serial):** the "OK" signal passes from device to device. The first one that called keeps it.
- **Parallel priority:** a register shows all calls together and a priority encoder picks the highest at once. A **mask register** can block chosen devices.

## DMA in detail

The CPU gives the DMA controller four facts: the start address, the word count, read or write, and "go". The controller asks for the bus with **bus request**, and the CPU answers with **bus grant**.

**Worked example.** Cycle stealing: a device sends 1 byte every 10 µs and a memory cycle takes 1 µs. The CPU loses 1 cycle in 10, so it slows by 10%.

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q44; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q85.

## Serial communication and the I/O processor

**Asynchronous serial:** the line rests at 1. A **start bit** (0) wakes the receiver; then come the data bits, perhaps a parity bit, and **stop bits** (1).

**Worked example.** 8 data bits, 1 start, 1 parity, 2 stop: 12 bits per character. At 2400 bps that is 200 characters per second. Efficiency 8/12 = 66.7%.

An **I/O processor (channel)** is a small CPU only for input and output. It runs its own channel program, so the main CPU only starts it and hears when it is done.

**Asked in:** [June 2026](../../previous-papers/sessions/june-2026.md) Q75.

## Kinds of interrupts

| Kind | Meaning |
|---|---|
| Maskable | Can be delayed or ignored |
| Non-maskable | Must be served, such as power failure |
| Vectored | Tells where its program is |
| Non-vectored | Always goes to a fixed place |
| Hardware | From a device |
| Software | From an instruction (used for system calls) |
| Internal (exception, trap) | Caused by the program: divide by zero, page fault |
| External | From outside the CPU |
| Synchronous | In step with the clock or the program |
| Asynchronous | At any time |

**Order in the 8085:** TRAP, RST 7.5, RST 6.5, RST 5.5, INTR. TRAP cannot be masked; INTR is not vectored.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q1; [July 2018](../../previous-papers/july-2018-paper-2.md) Q97; [November 2021](../../previous-papers/sessions/november-2021.md) Q73; [December 2024](../../previous-papers/sessions/december-2024.md) Q76.

## Direction words: read and write

"Read" and "write" are seen from the **CPU**. An **input** (I/O read) brings data from a device towards memory. An **output** (I/O write) sends data from memory to the device.

**I/O components:** the **interface** changes signals and data forms, the **controller** runs one device, the **channel** or **I/O processor** runs whole programs of transfers.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q38; [June 2025](../../previous-papers/sessions/june-2025.md) Q46.

## Programmed I/O against DMA, worked

**Worked example.** Move 1000 bytes. Programmed I/O needs 8 CPU cycles a byte: **8000** cycles. DMA needs 150 cycles to set up, and then the controller moves the data itself: the CPU spends about **150**. At 2 GHz, 8000 cycles take 4 µs.

Read the question: "total DMA time" includes the transfer, while "CPU time used" is only the set-up and the final interrupt.

**Double buffered:** an **asynchronous serial interface** has two registers in each direction. One is being filled while the other is being read, so no character is lost.

**Which bus master next?** With 16 processors, parallel arbitration uses a 16-to-4 priority encoder and a 4-to-16 decoder.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q146, Q147, Q148, Q149, Q150; [June 2026](../../previous-papers/sessions/june-2026.md) Q75.

## Synchronous bus, and growing I/O helpers

**Synchronous bus:** both sides follow one clock, so each item moves in a time slot known in advance. **Asynchronous bus:** the sides use **handshake** signals instead.

**From simple to clever:** I/O module (CPU does the moving) → DMA (moves a block alone) → I/O channel (runs its own I/O program) → I/O processor (has its own memory, nearly a small computer).

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q65; [November 2021](../../previous-papers/sessions/november-2021.md) Q86; [December 2023](../../previous-papers/sessions/december-2023.md) Q15.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q38: Match I/O components.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q1: Interrupt classified by its timing with the system clock.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q97: Match kinds of interrupt.

---

[Previous: Pipelining and vector processing](../unit-02/09-pipelining-and-vector-processing.md) · [Next: Memory hierarchy](../unit-02/11-memory-hierarchy.md)
