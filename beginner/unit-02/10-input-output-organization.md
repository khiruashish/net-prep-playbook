# Input-output organization

[Back to Unit 2 lessons](../unit-02.md) · [Detailed notes for this unit](../../paper-2/02-computer-system-architecture.md)

*Talking to keyboard and disk: interfaces, interrupts, priority, DMA, serial communication*

**In this lesson:** the basics; Peripheral devices and the I/O interface; Asynchronous transfer: strobe and handshake; Three modes of transfer compared; Priority interrupt; DMA in detail; Serial communication and the I/O processor.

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

## Priority interrupt

- **Software polling:** ask each device in order. Cheap but slow.
- **Daisy chain (serial):** the "OK" signal passes from device to device. The first one that called keeps it.
- **Parallel priority:** a register shows all calls together and a priority encoder picks the highest at once. A **mask register** can block chosen devices.

## DMA in detail

The CPU gives the DMA controller four facts: the start address, the word count, read or write, and "go". The controller asks for the bus with **bus request**, and the CPU answers with **bus grant**.

**Worked example.** Cycle stealing: a device sends 1 byte every 10 µs and a memory cycle takes 1 µs. The CPU loses 1 cycle in 10, so it slows by 10%.

## Serial communication and the I/O processor

**Asynchronous serial:** the line rests at 1. A **start bit** (0) wakes the receiver; then come the data bits, perhaps a parity bit, and **stop bits** (1).

**Worked example.** 8 data bits, 1 start, 1 parity, 2 stop: 12 bits per character. At 2400 bps that is 200 characters per second. Efficiency 8/12 = 66.7%.

An **I/O processor (channel)** is a small CPU only for input and output. It runs its own channel program, so the main CPU only starts it and hears when it is done.

---

[Previous: Pipelining and vector processing](../unit-02/09-pipelining-and-vector-processing.md) · [Next: Memory hierarchy](../unit-02/11-memory-hierarchy.md)
