# Practice: Storage and files

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-05/08-storage-and-files.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *FCFS.* The head is at track 40. Requests in order: 60, 20, 90. How far does the head move with FCFS?

- (A) 90
- (B) 110
- (C) 130
- (D) 120

<details><summary>Show answer</summary>

**(C)** 130

20 + 40 + 70 = 130.

</details>

**Q2.** *SSTF.* The head is at 40. Requests: 60, 25, 90, 10. How far does the head move with SSTF?

- (A) 145
- (B) 110
- (C) 80
- (D) 130

<details><summary>Show answer</summary>

**(B)** 110

Nearest first: 25 (15), 10 (15), then 60 (50), 90 (30). Total 110.

</details>

**Q3.** *Rotation.* A disk turns 6000 times a minute. What is the average rotational delay?

- (A) 10 ms
- (B) 2.5 ms
- (C) 6 ms
- (D) 5 ms

<details><summary>Show answer</summary>

**(D)** 5 ms

100 turns a second: 10 ms for one turn. On average, half a turn: 5 ms.

</details>

**Q4.** *RAID 5 space.* Five disks of 2 TB form RAID 5. How much data can be stored?

- (A) 6 TB
- (B) 10 TB
- (C) 5 TB
- (D) 8 TB

<details><summary>Show answer</summary>

**(D)** 8 TB

One disk's worth of space goes to parity: 4 × 2 = 8 TB.

</details>

**Q5.** *Bitmap.* A disk of 64 GB has blocks of 4 KB. How large is the free-space bitmap?

- (A) 4 MB
- (B) 2 MB
- (C) 16 MB
- (D) 512 KB

<details><summary>Show answer</summary>

**(B)** 2 MB

2³⁶/2¹² = 2²⁴ blocks, one bit each. 2²⁴/8 = 2²¹ bytes = 2 MB.

</details>

**Q6.** *File allocation.* Match each method with its main property.

| | List I | | List II |
|---|---|---|---|
| **A** | Contiguous | **I** | No external gaps, but slow jumps |
| **B** | Linked | **II** | Quick jumps, but needs an index block |
| **C** | Indexed | **III** | Very quick, but external gaps appear |
| **D** | FAT | **IV** | Linked list kept in one table |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-IV, B-III, C-II, D-I
- (C) A-III, B-I, C-II, D-IV
- (D) A-IV, B-I, C-III, D-II

<details><summary>Show answer</summary>

**(C)** A-III, B-I, C-II, D-IV

FAT makes the jumps of the linked method faster, because the links are together.

</details>

**Q7.** *Disk scheduling.* Which statements are true?

- **A.** SSTF can make a far request wait very long
- **B.** C-SCAN serves requests in one direction only
- **C.** LOOK always goes to the last track of the disk
- **D.** FCFS never starves a request

Options:

- (A) A, B and D only
- (B) B only
- (C) All of them
- (D) A and B only

<details><summary>Show answer</summary>

**(A)** A, B and D only

LOOK turns round at the last **request**. SCAN goes to the end of the disk.

</details>

**Q8.** *Tape.* Read the assertion and the reason, then choose.

- **Assertion A:** A tape is a poor place for data that must be reached in random order.
- **Reason R:** Tapes are a cheap way to keep large backups.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The real reason for A is that a tape has to be wound past all the data in between.

</details>

---

[Next set: Artificial neural networks](10-artificial-neural-networks.md)
