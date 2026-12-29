# Practice: Process management

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-05/03-process-management.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Counting semaphore.* A semaphore starts at 6. Then 14 wait and 11 signal operations are done. What is its value?

- (A) 1
- (B) 31
- (C) 3
- (D) 5

<details><summary>Show answer</summary>

**(C)** 3

6 − 14 + 11 = 3.

</details>

**Q2.** *Waiting processes.* A semaphore has the value −4. What does this mean, if negative values are allowed?

- (A) An error has happened
- (B) 4 processes are inside
- (C) 4 processes are waiting
- (D) 4 places are free

<details><summary>Show answer</summary>

**(C)** 4 processes are waiting

The size of a negative value is the number of processes in the queue.

</details>

**Q3.** *Child processes.* What does this program print?

```c
#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>
int main(void) {
    int x = 5;
    if (fork() == 0) { x = x + 3; return 0; }
    wait(0);
    printf("%d", x);
    return 0;
}
```

- (A) 58
- (B) 8
- (C) 13
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

The child has its own copy of x. Its change does not reach the parent.

</details>

**Q4.** *Life of a process.* Put the states in the order of a process that waits once for the disk.

- **A.** Ready
- **B.** Waiting
- **C.** Running
- **D.** New

Options:

- (A) B, A, D, C
- (B) D, A, C, B
- (C) C, A, B, D
- (D) D, B, A, C

<details><summary>Show answer</summary>

**(B)** D, A, C, B

After waiting it goes back to ready, not directly to running.

</details>

**Q5.** *Schedulers.* Match each scheduler with its job.

| | List I | | List II |
|---|---|---|---|
| **A** | Long-term | **I** | Swaps processes out and in again |
| **B** | Medium-term | **II** | Does the actual switch |
| **C** | Short-term | **III** | Lets jobs into memory |
| **D** | Dispatcher | **IV** | Gives the CPU to a ready process |

Options:

- (A) A-III, B-I, C-IV, D-II
- (B) A-II, B-I, C-III, D-IV
- (C) A-IV, B-I, C-III, D-II
- (D) A-IV, B-I, C-II, D-III

<details><summary>Show answer</summary>

**(A)** A-III, B-I, C-IV, D-II

The short-term scheduler works most often, so it must be quick.

</details>

**Q6.** *Ways to talk.* Match each way of communication with its fact.

| | List I | | List II |
|---|---|---|---|
| **A** | Shared memory | **I** | A short notice, such as "stop" |
| **B** | Pipe | **II** | Messages wait until they are read |
| **C** | Message queue | **III** | One-way stream between related processes |
| **D** | Signal | **IV** | Quickest, but needs synchronisation |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-IV, B-III, C-II, D-I
- (C) A-I, B-III, C-IV, D-II
- (D) A-IV, B-II, C-III, D-I

<details><summary>Show answer</summary>

**(B)** A-IV, B-III, C-II, D-I

Shared memory is quick because the kernel helps only at the start.

</details>

**Q7.** *Busy waiting.* Which statements are true?

- **A.** A spinlock keeps testing in a loop
- **B.** A spinlock is useful when the wait is very short
- **C.** A spinlock is a good choice on a machine with one CPU
- **D.** A blocked process uses no CPU time

Options:

- (A) B and D only
- (B) B only
- (C) A, B and D only
- (D) A and B only

<details><summary>Show answer</summary>

**(C)** A, B and D only

With one CPU the waiting loop only keeps the owner of the lock from running.

</details>

**Q8.** *Context switch.* Read the assertion and the reason, then choose.

- **Assertion A:** Very frequent context switches make a system slower.
- **Reason R:** The PCB stores the program counter of a process.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The reason for A is that no user work is done during a switch, and the caches have to be filled again.

</details>

---

[Next set: Network security](09-network-security.md)
