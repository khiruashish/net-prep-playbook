# Threads

[Unit 5: System Software and Operating System](../05-system-software-operating-system.md)

*Several workers inside one process*

**Exam weight:** 6 questions in 6 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

In a restaurant kitchen one cook cuts and another fries, using the same fridge. They are threads: workers inside one process, sharing its things.

### Words you need first

| Word | Meaning |
|---|---|
| **Thread** | one line of work in a process |
| **User thread** | managed by a library |
| **Kernel thread** | managed by the kernel |
| **Core** | one processing unit |
| **Pool** | a group of waiting threads |

### The whole picture

```mermaid
flowchart TD
subgraph Process
C[Shared: code, data, files]
T1[Thread 1: own stack, registers]
T2[Thread 2: own stack, registers]
end
C --- T1
C --- T2
```

### What a thread is

A thread has its own stack, registers and program counter. It shares code, data and files.

**Advantages**

- Quick to create and switch
- Program stays responsive
- Easy sharing

**Disadvantages and limits**

- One bad thread can crash all
- Shared data needs locks

**Where it is used**

- Browsers, games, web servers

### Multicore programming: the basics

Real parallel work on several cores.

**Main points**

- **Data parallelism:** same work, other data
- **Task parallelism:** other work

**Disadvantages and limits**

- Hard to divide, balance and test

### Multithreading models: the basics

How user threads meet kernel threads.

**Main points**

- **Many-to-one:** cheap, but one block stops all
- **One-to-one:** real parallelism, more cost
- **Many-to-many:** flexible, complicated

**Where it is used**

- Linux and Windows use one-to-one

### Thread libraries: the basics

Ready functions to make and join threads: Pthreads, Windows threads, Java threads.

**Advantages**

- Programs are portable where the library exists

### Implicit threading: the basics

The compiler or library makes the threads for you: thread pools, OpenMP, Grand Central Dispatch.

**Advantages**

- Fewer mistakes

**Disadvantages and limits**

- Less control

### Threading issues: the basics

Does fork copy all threads or one? Which thread gets a signal? How do we stop a thread safely?

**Main points**

- **Asynchronous cancellation:** at once
- **Deferred:** at a safe point
- **Thread-local storage:** private data

**Where it is used**

- **Stop button in a browser:** the loading threads must be cancelled

## Learn

### The basics

A **thread** is a path of work inside a process. One process can have many. In a word processor, one thread takes your typing, one checks spelling, and one saves.

**Shared by all threads of a process:** code, global data, heap and open files. **Private to each thread:** stack, registers and program counter.

**Why use threads?** They are quick to create, quick to switch, share data easily, and can use several processor cores.

**Process or thread?** Processes are separate houses. Threads are people in one house: they share the kitchen, but one careless person can affect everyone.

- **User-level threads:** managed by a library. Fast, but if one makes a blocking call, the whole process may stop.
- **Kernel-level threads:** managed by the OS. Slower to switch, but others continue when one waits, and they can run on different cores.

**Models:** **many-to-one** (many user threads on one kernel thread), **one-to-one** (used by Linux and Windows) and **many-to-many**.

**Thread pool:** make some threads in advance and reuse them, so that a busy server does not create thousands.

**Worked example.** A web server gets 3 requests. With one thread, the third waits for the first two. With 3 threads, all three progress together, and while one waits for the disk the others use the CPU.

**Exam tip.** Threads share the heap and global data but not the stack. This is a frequent question.

**Quick check.** Which model lets threads of one process run on different cores and is used by Linux?

<details>
<summary>Show the answer</summary>

One-to-one.

</details>

### Process and thread compared

![One process with three threads: code, data and files are shared; each thread has its own registers and stack](../../assets/diagrams/process-and-threads.svg)

| | Process | Thread |
|---|---|---|
| Memory | Own | Shared with its group |
| Creation | Slow | Quick |
| Switch | Slow | Quick |
| Talk | IPC | Shared variables |
| If one crashes | Others go on | Whole process may end |

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q43; [December 2023](../../previous-papers/2023.md?id=december-2023) Q88.

### Multicore programming

**Concurrency** means several jobs make progress. **Parallelism** means they run at the same instant, which needs several cores.

- **Data parallelism:** same work on different parts of the data.
- **Task parallelism:** different work at the same time.

**Worked example.** Adding 1000 numbers on 2 cores: each adds 500, then one final addition.

### User threads, kernel threads and Pthreads

**Weak point of user-level threads:** the kernel sees one process, so one blocking call stops all, and they cannot use several cores.

**Pthreads** is a **specification** (POSIX standard) of thread behaviour, not one fixed implementation. UNIX and Linux systems provide it; Windows has its own thread API.

```c
pthread_t t;
pthread_create(&t, NULL, work, NULL);   // start work() in a new thread
pthread_join(t, NULL);                  // wait for it
```

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q53; [June 2023](../../previous-papers/2023.md?id=june-2023) Q20; [June 2025](../../previous-papers/2025.md?id=june-2025) Q71.

### Multithreading models

![Threading models: many user threads on one kernel thread, one each, or many on some](../../assets/diagrams/threading-models.svg)

| Model | User : kernel | Weak point |
|---|---|---|
| Many-to-one | Many : 1 | One blocking call stops all; no parallelism |
| One-to-one | 1 : 1 | Making many costs more |
| Many-to-many | Many : some | Hard to build |

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q20.

### Thread libraries

**Pthreads** (UNIX and Linux standard), **Windows threads** and **Java threads**.

```java
class Work extends Thread {
    public void run() { System.out.println("working"); }
}
new Work().start();   // start() makes a thread; calling run() does not
```

### Implicit threading

Writing threads by hand is hard, so tools do it.

- **Thread pool:** ready threads wait for jobs.
- **OpenMP:** one line, #pragma omp parallel for, splits a C loop.
- **Fork-join:** split a job, wait for the parts, combine.

### Threading issues

- **fork in a threaded program:** copy all threads or only the caller? Systems differ.
- **Cancellation:** stop at once (**asynchronous**) or at a safe point (**deferred**).
- **Signals:** which thread receives it?
- **Thread-local storage:** private data for each thread.

### Life of a thread

```mermaid
flowchart LR
  N[New] -->|start| R[Ready]
  R -->|gets the CPU| U[Running]
  U -->|time is over| R
  U -->|waits for disk or lock| W[Waiting]
  W -->|event comes| R
  U -->|work is done| T[Ended]
```

The states are the same as for a process. A switch between two threads of **one** process is quicker, because the memory map stays the same. Only the registers, the program counter and the stack pointer change.

### Race condition, step by step

Threads share data, and that can go wrong. Two threads each add 1 to **count**, which is 5. The answer should be 7.

One line, count++, is really three steps: **read, add, write**.

| Step | Thread A | Thread B | count |
|---|---|---|---|
| 1 | reads 5 | | 5 |
| 2 | | reads 5 | 5 |
| 3 | makes 6 | makes 6 | 5 |
| 4 | writes 6 | | 6 |
| 5 | | writes 6 | **6** |

One addition is lost. The result depends on who runs when, so this is called a **race condition**.

**The cure:** a **lock** (mutex) round the shared line, so that only one thread is inside at a time.

```c
pthread_mutex_lock(&m);
count++;                  // critical section
pthread_mutex_unlock(&m);
```

**Advantages of threads:** quick answer to the user, easy sharing, less memory, use of many cores.

**Disadvantages of threads:** races and deadlocks, hard to test, and one bad thread can end the whole process.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Amdahl’s law

Speed-up = 1 ÷ (serial part + parallel part ÷ cores).

**1.** 50% of a program can run in parallel. What is the largest speed-up with 8 cores?

<details><summary>Show the working</summary>

- Serial part = 0.5
- Speed-up = 1 ÷ (0.5 + 0.5 ÷ 8)
- **1.78 times**

</details>

**2.** 75% of a program can run in parallel. What is the largest speed-up with 4 cores?

<details><summary>Show the working</summary>

- Serial part = 0.25
- Speed-up = 1 ÷ (0.25 + 0.75 ÷ 4)
- **2.29 times**

</details>

**3.** 95% of a program can run in parallel. What is the largest speed-up with 16 cores?

<details><summary>Show the working</summary>

- Serial part = 0.05
- Speed-up = 1 ÷ (0.05 + 0.95 ÷ 16)
- **9.14 times**

</details>

**4.** 70% of a program can run in parallel. What is the largest speed-up with 8 cores?

<details><summary>Show the working</summary>

- Serial part = 0.3
- Speed-up = 1 ÷ (0.3 + 0.7 ÷ 8)
- **2.58 times**

</details>

**5.** 95% of a program can run in parallel. What is the largest speed-up with any number of cores?

<details><summary>Show the working</summary>

- Serial part = 0.05
- With endless cores the parallel part takes no time: 1 ÷ 0.05
- **20 times**

</details>

**6.** 50% of a program can run in parallel. What is the largest speed-up with 16 cores?

<details><summary>Show the working</summary>

- Serial part = 0.5
- Speed-up = 1 ÷ (0.5 + 0.5 ÷ 16)
- **1.88 times**

</details>

**7.** 60% of a program can run in parallel. What is the largest speed-up with 16 cores?

<details><summary>Show the working</summary>

- Serial part = 0.4
- Speed-up = 1 ÷ (0.4 + 0.6 ÷ 16)
- **2.29 times**

</details>

**8.** 80% of a program can run in parallel. What is the largest speed-up with 4 cores?

<details><summary>Show the working</summary>

- Serial part = 0.2
- Speed-up = 1 ÷ (0.2 + 0.8 ÷ 4)
- **2.5 times**

</details>

**9.** 95% of a program can run in parallel. What is the largest speed-up with 2 cores?

<details><summary>Show the working</summary>

- Serial part = 0.05
- Speed-up = 1 ÷ (0.05 + 0.95 ÷ 2)
- **1.9 times**

</details>

**10.** 90% of a program can run in parallel. What is the largest speed-up with 8 cores?

<details><summary>Show the working</summary>

- Serial part = 0.1
- Speed-up = 1 ÷ (0.1 + 0.9 ÷ 8)
- **4.71 times**

</details>

**11.** 90% of a program can run in parallel. What is the largest speed-up with 4 cores?

<details><summary>Show the working</summary>

- Serial part = 0.1
- Speed-up = 1 ÷ (0.1 + 0.9 ÷ 4)
- **3.08 times**

</details>

**12.** 75% of a program can run in parallel. What is the largest speed-up with 16 cores?

<details><summary>Show the working</summary>

- Serial part = 0.25
- Speed-up = 1 ÷ (0.25 + 0.75 ÷ 16)
- **3.37 times**

</details>

**13.** 90% of a program can run in parallel. What is the largest speed-up with any number of cores?

<details><summary>Show the working</summary>

- Serial part = 0.1
- With endless cores the parallel part takes no time: 1 ÷ 0.1
- **10 times**

</details>

**14.** 50% of a program can run in parallel. What is the largest speed-up with any number of cores?

<details><summary>Show the working</summary>

- Serial part = 0.5
- With endless cores the parallel part takes no time: 1 ÷ 0.5
- **2 times**

</details>

**15.** 60% of a program can run in parallel. What is the largest speed-up with 8 cores?

<details><summary>Show the working</summary>

- Serial part = 0.4
- Speed-up = 1 ÷ (0.4 + 0.6 ÷ 8)
- **2.11 times**

</details>

**16.** 50% of a program can run in parallel. What is the largest speed-up with 2 cores?

<details><summary>Show the working</summary>

- Serial part = 0.5
- Speed-up = 1 ÷ (0.5 + 0.5 ÷ 2)
- **1.33 times**

</details>

**17.** 90% of a program can run in parallel. What is the largest speed-up with 16 cores?

<details><summary>Show the working</summary>

- Serial part = 0.1
- Speed-up = 1 ÷ (0.1 + 0.9 ÷ 16)
- **6.4 times**

</details>

**18.** 80% of a program can run in parallel. What is the largest speed-up with 16 cores?

<details><summary>Show the working</summary>

- Serial part = 0.2
- Speed-up = 1 ÷ (0.2 + 0.8 ÷ 16)
- **4 times**

</details>

**19.** 70% of a program can run in parallel. What is the largest speed-up with 4 cores?

<details><summary>Show the working</summary>

- Serial part = 0.3
- Speed-up = 1 ÷ (0.3 + 0.7 ÷ 4)
- **2.11 times**

</details>

**20.** 70% of a program can run in parallel. What is the largest speed-up with 2 cores?

<details><summary>Show the working</summary>

- Serial part = 0.3
- Speed-up = 1 ÷ (0.3 + 0.7 ÷ 2)
- **1.54 times**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Threads

**Start here.** Threads are several cooks in one kitchen. They share the kitchen (code, data, heap, files), but each has a **stack, registers and program counter** of its own.

| | Process | Thread |
|---|---|---|
| Creating, switching | Slow | Fast |
| Memory | Separate | Shared |
| A crash | Stays inside | Can end all threads |

| Model | User : kernel threads | Problem |
|---|---|---|
| Many-to-one | n : 1 | One blocking call stops all; no use of several cores |
| One-to-one | 1 : 1 (Linux, Windows) | Many kernel threads cost memory |
| Many-to-many | n : m | Complex |

Java's virtual threads (since version 21) use many-to-many.

- **Concurrency:** progress on several tasks. **Parallelism:** at the same instant, which needs several cores. *Data* parallelism does the same work on parts of the data; *task* parallelism does different work.
- **Libraries:** Pthreads, Windows threads, Java threads.
- **Implicit threading:** thread pools, fork-join, OpenMP, Grand Central Dispatch. You describe tasks, and the library makes the threads.
- **Issues:** does fork copy all threads? Which thread gets a signal? Cancel at once (*asynchronous*) or at a safe point (*deferred*)?

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. Which parts does a thread not share?

<details>
<summary>Show answers</summary>

1. **Stack, registers, program counter**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Shared by threads.* Which do the threads of one process share?

- **A.** Global variables
- **B.** Open files
- **C.** The stack
- **D.** The program code

Options:

- (A) D only
- (B) B and D only
- (C) B, C and D only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

Each thread has its own stack, registers and program counter.

</details>

**Q2.** *Models.* Match each model with its weak or strong point.

| | List I | | List II |
|---|---|---|---|
| **A** | Many-to-one | **I** | Each user thread needs a kernel thread |
| **B** | One-to-one | **II** | One blocking call stops all threads |
| **C** | Many-to-many | **III** | Threads are made beforehand and used again |
| **D** | Thread pool | **IV** | Flexible, but hard to build |

Options:

- (A) A-I, B-III, C-IV, D-II
- (B) A-II, B-IV, C-III, D-I
- (C) A-II, B-I, C-IV, D-III
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(C)** A-II, B-I, C-IV, D-III

Linux and Windows use one-to-one.

</details>

**Q3.** *Speed-up.* A task is 75% parallel. What is the speed-up with 3 cores?

- (A) 2.25
- (B) 2
- (C) 4
- (D) 3

<details><summary>Show answer</summary>

**(B)** 2

1/(0.25 + 0.75/3) = 1/0.5 = 2.

</details>

**Q4.** *User threads.* Read the assertion and the reason, then choose.

- **Assertion A:** Switching between user-level threads is very quick.
- **Reason R:** The kernel is not involved in the switch.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

The library in the program does it alone. The price is that the kernel sees only one thread.

</details>

**Q5.** *Thread cancellation.* In deferred cancellation, the target thread

- (A) Is stopped at once by the calling thread
- (B) Checks at certain points whether it should stop
- (C) Is never stopped
- (D) Is changed into a process

<details><summary>Show answer</summary>

**(B)** This lets the thread release its resources in a safe place. Stopping it at once is asynchronous cancellation.

</details>

**Q6.** *Implicit threading.* Which is an example of implicit threading?

- (A) A call to `fork()` for each task
- (B) An OpenMP directive that runs a loop in parallel
- (C) A direct call to `pthread_create` for each task
- (D) A signal handler

<details><summary>Show answer</summary>

**(B)** In implicit threading the compiler or run-time library creates and manages the threads.

</details>

## Past papers

5 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 71 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 88 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 20 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 20 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 43 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q53: Disadvantage of user-level threads.
