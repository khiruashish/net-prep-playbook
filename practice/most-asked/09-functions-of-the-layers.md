# Practice: Functions of the layers

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-09/04-functions-of-the-layers.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Utilisation.* A frame takes 2 ms to send and the one-way delay is 9 ms. ACK time is ignored. What is the efficiency of stop-and-wait?

- (A) 10%
- (B) 22%
- (C) 20%
- (D) 18%

<details><summary>Show answer</summary>

**(A)** 10%

One round lasts 2 + 2 × 9 = 20 ms and only 2 ms of it are used: 2/20 = 10%.

</details>

**Q2.** *Selective repeat window.* Sequence numbers have 4 bits. What is the largest sender window in selective repeat?

- (A) 15
- (B) 7
- (C) 16
- (D) 8

<details><summary>Show answer</summary>

**(D)** 8

Selective repeat allows half of the numbers: 2⁴/2 = 8. Go-back-N would allow 15.

</details>

**Q3.** *CSMA/CD frame.* The speed is 100 Mbps and the largest one-way delay is 4 µs. What is the smallest frame?

- (A) 800 bits
- (B) 400 bits
- (C) 1600 bits
- (D) 200 bits

<details><summary>Show answer</summary>

**(A)** 800 bits

The sender must still be sending when a clash comes back: 2 × 4 µs × 100 Mbps = 800 bits.

</details>

**Q4.** *CRC.* Data 1011, generator 1001. Which word is sent?

- (A) 1011001
- (B) 1011011
- (C) 1011010
- (D) 1011100

<details><summary>Show answer</summary>

**(C)** 1011010

Add 3 zeros: 1011000. Dividing by 1001 with XOR leaves 010, which replaces the zeros.

</details>

**Q5.** *Hamming distance.* A code has smallest distance 7. How many wrong bits can it always correct?

- (A) 4
- (B) 3
- (C) 7
- (D) 6

<details><summary>Show answer</summary>

**(B)** 3

Correcting t errors needs distance 2t + 1. 2 × 3 + 1 = 7.

</details>

**Q6.** *CSMA/CD.* Put the actions of a station in order when a clash happens.

- **A.** Listen until the cable is free
- **B.** Notice the clash and send a jam signal
- **C.** Wait a random time and try again
- **D.** Start to send

Options:

- (A) A, D, C, B
- (B) D, A, B, C
- (C) C, D, B, A
- (D) A, D, B, C

<details><summary>Show answer</summary>

**(D)** A, D, B, C

The random wait makes a second clash of the same two stations less likely.

</details>

**Q7.** *Multiple access.* Match each method with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Pure ALOHA | **I** | Try to avoid clashes, used in Wi-Fi |
| **B** | Token passing | **II** | Send only while holding the token |
| **C** | CSMA/CA | **III** | Send at any moment |
| **D** | CDMA | **IV** | All send together with different codes |

Options:

- (A) A-II, B-III, C-I, D-IV
- (B) A-III, B-II, C-I, D-IV
- (C) A-IV, B-II, C-I, D-III
- (D) A-III, B-I, C-IV, D-II

<details><summary>Show answer</summary>

**(B)** A-III, B-II, C-I, D-IV

Wi-Fi cannot easily notice a clash while sending, so it avoids clashes instead.

</details>

**Q8.** *Bit stuffing.* Read the assertion and the reason, then choose.

- **Assertion A:** In HDLC the sender adds a 0 after five 1s in the data.
- **Reason R:** HDLC works on the data link layer.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The reason for the added 0 is different: the flag 01111110 must never appear inside the data.

</details>

---

[Next set: Context-free languages](08-context-free-languages.md)
