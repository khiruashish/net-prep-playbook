# Operating system basics

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*The manager between you and the hardware: structure, services, system calls, booting*

**In this lesson:** the basics; What the operating system does for you; System calls, step by step; Structures compared; Policy and mechanism; System boot; Memory-mapped I/O and protection; Real-time operating systems; Passing values to a system call, and layers.

**Exam weight:** 12 questions in 9 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

The **operating system (OS)** is the manager between you and the hardware. It decides which program runs, how memory is shared, and how files are saved. Windows, Linux and Android are examples.

**Types:**

- **Batch:** jobs run in groups without a user.
- **Multiprogramming:** several programs in memory; when one waits, another runs.
- **Time-sharing (multitasking):** each gets a small turn, so all seem to run together.
- **Real-time:** must answer in time. **Hard** (airbag) can never be late; **soft** (video) may slip a little.
- **Distributed** and **multiprocessor** systems.

**Two modes:** **user mode** for ordinary programs, **kernel mode** for the OS. This stops a faulty app from damaging the system. The **mode bit** shows which: 0 for kernel, 1 for user.

A **system call** is how a program asks the OS for a service, such as opening a file. In Linux, **fork** makes a new process.

**Structures:** **monolithic** (everything in one kernel, fast), **layered**, **microkernel** (a tiny kernel, the rest outside; safer but slower), **modular** and **hybrid**.

**Booting:** power on → firmware (BIOS or UEFI) checks the hardware → the **bootstrap loader** loads the kernel → the kernel starts the services.

**Worked example.** How many processes exist after calling fork() 3 times in a row? Each call doubles them: 2³ = 8 in total, so 7 are new.

**Exam tip.** Privileged instructions (I/O, changing the timer, disabling interrupts) run only in kernel mode.

**Quick check.** Which OS type suits a pacemaker?

<details>
<summary>Show the answer</summary>

Hard real-time.

</details>

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q16.

## What the operating system does for you

**For users:** runs programs, input and output, files, communication, finding errors. **For the system:** sharing resources, accounting, protection.

You reach it through a **command line**, a **graphical screen** or, for programs, **system calls**.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q42; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q57; [June 2026](../../previous-papers/sessions/june-2026.md) Q98.

## System calls, step by step

```mermaid
sequenceDiagram
  Program->>Library: printf("Hi")
  Library->>Kernel: write() - trap, switch to kernel mode
  Kernel->>Screen: show the text
  Kernel->>Program: return, back to user mode
```

| Group | Linux examples |
|---|---|
| Processes | fork, exec, wait, exit |
| Files | open, read, write, close |
| Devices | ioctl |
| Information | getpid, time |
| Communication | pipe, socket |
| Protection | chmod |

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q86.

## Structures compared

| Structure | Good | Bad | Example |
|---|---|---|---|
| Simple | Small | No protection | MS-DOS |
| Monolithic | Fast | One bug may crash all | Traditional UNIX |
| Layered | Easy to test | Slow, hard to divide | THE |
| Microkernel | Safe, easy to extend | Many messages | Mach, QNX |
| Modular | Flexible | More complex | Linux, Solaris |

## Policy and mechanism

**Mechanism** is how; **policy** is what. A timer is a mechanism. "Each program gets 10 ms" is a policy. Keeping them apart lets you change the rule without rewriting the machine.

## System boot

1. Power on; firmware in ROM starts.
2. **POST** (power-on self-test) checks memory and devices.
3. The firmware finds the boot disk and reads the first small program.
4. The **boot loader** (GRUB in Linux) loads the kernel.
5. The kernel starts the drivers and the first process, which starts everything else.

Dual-mode, a **timer** that stops endless loops, and memory limits protect the system from then on.

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q80.

## Memory-mapped I/O and protection

With special I/O instructions, the OS makes them **privileged**. With memory-mapped I/O there is no special instruction, so the OS keeps the device addresses **out of the user's address space**, and the memory hardware enforces it.

| System | Users | Tasks |
|---|---|---|
| MS-DOS | One | One |
| OS/2 | One | Many |
| XENIX, UNIX, Linux | Many | Many |

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q66; [July 2018](../../previous-papers/july-2018-paper-2.md) Q54.

## Real-time operating systems

An **RTOS** must answer within a fixed time. It has several tasks with **priorities**, quick interrupts that the programmer can define, pre-emptive scheduling by priority or deadline, small size and predictable delays. Good ones go on with less service after a fault (**graceful degradation**).

**I/O protection:** user programs cannot touch devices directly; a try causes a **trap** to the OS.

**Library call or system call?** strlen works in user mode only. read enters the kernel. printf is a library function that calls write inside.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q9; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q84, Q86.

## Passing values to a system call, and layers

**Three ways:** in **registers** (few values); in a **block in memory**, giving its address; on the **stack**. The last two allow any number of values.

**Starting a computer:** power on → self-test → BIOS or UEFI finds the disk → boot loader → kernel → first process → login.

**Microkernel:** keeps only messages, basic scheduling and memory in the kernel. It lets **client** programs talk to **services** that run as ordinary programs.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q31; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q18, Q80.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q66: Which of MS-DOS, XENIX and OS/2 lack multi-user support?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q54: How is I/O protected with memory-mapped I/O?

---

[Previous: System software](../unit-05/01-system-software.md) · [Next: Process management](../unit-05/03-process-management.md)
