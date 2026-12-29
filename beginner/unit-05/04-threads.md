# Threads

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*Several workers inside one process*

**In this lesson:** the basics; Process and thread compared; Multicore programming; Multithreading models; Thread libraries; Implicit threading; Threading issues; User threads, kernel threads and Pthreads.

**Exam weight:** 6 questions in 6 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## Process and thread compared

| | Process | Thread |
|---|---|---|
| Memory | Own | Shared with its group |
| Creation | Slow | Quick |
| Switch | Slow | Quick |
| Talk | IPC | Shared variables |
| If one crashes | Others go on | Whole process may end |

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q43; [December 2023](../../previous-papers/sessions/december-2023.md) Q88.

## Multicore programming

**Concurrency** means several jobs make progress. **Parallelism** means they run at the same instant, which needs several cores.

- **Data parallelism:** same work on different parts of the data.
- **Task parallelism:** different work at the same time.

**Worked example.** Adding 1000 numbers on 2 cores: each adds 500, then one final addition.

## Multithreading models

| Model | User : kernel | Weak point |
|---|---|---|
| Many-to-one | Many : 1 | One blocking call stops all; no parallelism |
| One-to-one | 1 : 1 | Making many costs more |
| Many-to-many | Many : some | Hard to build |

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q20.

## Thread libraries

**Pthreads** (UNIX and Linux standard), **Windows threads** and **Java threads**.

```java
class Work extends Thread {
    public void run() { System.out.println("working"); }
}
new Work().start();   // start() makes a thread; calling run() does not
```

## Implicit threading

Writing threads by hand is hard, so tools do it.

- **Thread pool:** ready threads wait for jobs.
- **OpenMP:** one line, #pragma omp parallel for, splits a C loop.
- **Fork-join:** split a job, wait for the parts, combine.

## Threading issues

- **fork in a threaded program:** copy all threads or only the caller? Systems differ.
- **Cancellation:** stop at once (**asynchronous**) or at a safe point (**deferred**).
- **Signals:** which thread receives it?
- **Thread-local storage:** private data for each thread.

## User threads, kernel threads and Pthreads

**Weak point of user-level threads:** the kernel sees one process, so one blocking call stops all, and they cannot use several cores.

**Pthreads** is a **specification** (POSIX standard) of thread behaviour, not one fixed implementation. UNIX and Linux systems provide it; Windows has its own thread API.

```c
pthread_t t;
pthread_create(&t, NULL, work, NULL);   // start work() in a new thread
pthread_join(t, NULL);                  // wait for it
```

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q53; [June 2023](../../previous-papers/sessions/june-2023.md) Q20; [June 2025](../../previous-papers/sessions/june-2025.md) Q71.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q53: Disadvantage of user-level threads.

---

[Previous: Process management](../unit-05/03-process-management.md) · [Next: CPU scheduling](../unit-05/05-cpu-scheduling.md)
