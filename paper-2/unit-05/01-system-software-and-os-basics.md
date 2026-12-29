# System software and OS basics

[Back to Unit 5](../05-system-software-operating-system.md)

**Syllabus covered:** machine, assembly and high-level languages; compilers and interpreters; loading, linking and relocation; macros; debuggers; OS structure, operations and services; system calls; design and implementation; system boot.

## From source code to a running program

**Start here.** You write `x = a + b`. The processor understands only numbers. Several programs translate in between.

```mermaid
flowchart LR
  S[main.c] --> P[Preprocessor] --> C[Compiler] --> A[Assembler] --> O[main.o]
  O --> L[Linker]
  LIB[Libraries] --> L
  L --> E[Executable] --> LD[Loader] --> M[Process in memory]
```

| Language level | Example | One line gives |
|---|---|---|
| Machine | 10110000 01100001 | – |
| Assembly | MOV AL, 61h | About one machine instruction |
| High level | x = a + b; | Several |

| | Compiler | Interpreter |
|---|---|---|
| Translates | Whole program first | Statement by statement while running |
| Speed of the program | Faster | Slower |
| Errors | Reported together before the run | Found when reached |
| Example | C | Classic shell, BASIC |

Java uses both: `javac` makes bytecode; the JVM interprets it and compiles the busy parts (JIT).

## Assembler

- **Pass 1:** count addresses with the *location counter*, and put labels in the symbol table.
- **Pass 2:** produce machine code.

A **forward reference** (a label used before it is defined) is the reason for two passes. A one-pass assembler leaves a gap and fills it later (*backpatching*).

## Macros

A macro is a named piece of text that is **copied** into the program before translation.

| | Macro | Subroutine |
|---|---|---|
| Copies of the code | One for each use | One |
| Call and return cost | None | Yes |
| Memory | More | Less |

**Trap in C.** `#define SQ(x) x*x` makes SQ(2+3) into 2+3*2+3 = **11**. Write `((x)*(x))`.

## Linking, relocation, loading

**Linker** joins object files and resolves *external references*: main.o calls `printf`, which is in the library.

**Relocation.** Each file was compiled as if it began at 0. When it is placed at 5000, its addresses must be adjusted by 5000.

| Address binding at | Can the program move later? |
|---|---|
| Compile time | No; must be recompiled |
| Load time | Not after loading |
| Run time | **Yes**, with MMU hardware |

| | Static linking | Dynamic linking |
|---|---|---|
| Library code | Copied into the program | Shared, found when loaded or run |
| File size | Larger | Smaller |
| Library update | Relink | Automatic |
| Risk | – | Missing or wrong version |

**Loader's four jobs:** allocation, linking, relocation, loading. An *absolute* loader only loads. **Debugger:** breakpoints, single steps, watching variables.

## What is an operating system?

**Start here.** An OS is like a hotel manager. It gives rooms (memory), shares the lift (CPU), keeps guests apart (protection) and gives one simple desk for all requests (system calls).

| Type | Aim |
|---|---|
| Batch | Run jobs one after another |
| Multiprogramming | Keep the CPU **busy** |
| Time sharing | Quick **response** |
| Real-time | Meet **deadlines**: *hard* (airbag) or *soft* (video) |
| Distributed | Many machines act as one |

**CPU use.** If each process waits for I/O a fraction p of the time, n processes keep the CPU busy 1 − pⁿ. For p = 0.8 and n = 4: 1 − 0.41 = **59%**.

## Two modes and system calls

A mode bit protects the machine: *user mode* cannot run privileged instructions (I/O, changing the timer, turning off interrupts).

```mermaid
sequenceDiagram
  participant U as User program
  participant L as Library
  participant K as Kernel
  U->>L: read(file)
  L->>K: trap, call number
  Note over K: kernel mode: check, do the work
  K->>L: result
  L->>U: data
```

| Event | Cause |
|---|---|
| Interrupt | Outside hardware, any time |
| Trap | The program itself: a system call |
| Exception | An error, such as division by zero |

| Group | Unix calls |
|---|---|
| Process | fork, exec, wait, exit |
| File | open, read, write, close |
| Communication | pipe, shmget, socket |
| Protection | chmod, chown |

## Structures

| Kernel | Idea | For | Against |
|---|---|---|---|
| Monolithic | All services in one kernel (Linux) | Fast | A fault can stop everything |
| Layered | Each layer uses only the one below | Clear | Slow; layers are hard to define |
| **Microkernel** | Small kernel; services are user processes (Mach, QNX) | Reliable, easy to extend | Message cost |
| Modular | Parts loaded when needed | Flexible | – |
| Hybrid | A mix (Windows, macOS) | Practical | – |

**Design rule:** separate **policy** (what: "the quantum is 10 ms") from **mechanism** (how: the timer).

## System boot

```mermaid
flowchart LR
  P[Power on] --> F["Firmware: BIOS or UEFI, self test"] --> B["Boot loader: GRUB"] --> K[Kernel] --> I["First process: init or systemd"] --> L[Login]
```

## Check yourself

1. Which program resolves a call to a function in another object file?
2. Which binding time allows a process to be moved while running?
3. With 50% I/O wait, how many processes keep the CPU at least 90% busy?
4. Is a system call an interrupt from hardware?

<details>
<summary>Show answers</summary>

1. The **linker**.
2. **Run time**.
3. **4**. 1 − 0.5⁴ = 93.75%.
4. **No**. It is a trap made by the program.

</details>
