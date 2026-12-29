# Practice: Protocols and addressing

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-09/05-protocols-and-addressing.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Subnet mask.* A class B network must be cut into at least 50 subnets, each as large as possible. Which mask fits?

- (A) 255.255.254.0
- (B) 255.255.240.0
- (C) 255.255.252.0
- (D) 255.255.248.0

<details><summary>Show answer</summary>

**(C)** 255.255.252.0

50 subnets need 6 bits, because 2⁵ = 32 is too few and 2⁶ = 64 is enough. 16 + 6 = 22 one-bits, and the third byte is 11111100 = 252.

</details>

**Q2.** *Hosts in a block.* How many usable host addresses are in 172.20.96.0/21?

- (A) 2046
- (B) 1022
- (C) 2048
- (D) 4094

<details><summary>Show answer</summary>

**(A)** 2046

32 − 21 = 11 host bits. 2¹¹ = 2048, minus the network and broadcast addresses.

</details>

**Q3.** *Longest prefix.* A router has the lines 192.168.0.0/16 → P, 192.168.32.0/19 → Q, 192.168.48.0/20 → R and default → S. Where does a packet for 192.168.50.7 go?

- (A) S
- (B) R
- (C) P
- (D) Q

<details><summary>Show answer</summary>

**(B)** R

P, Q and R all match. The router takes the longest mask, /20, which covers 192.168.48.0 to 192.168.63.255.

</details>

**Q4.** *Protocol and transport.* Match each protocol with its usual transport and port.

| | List I | | List II |
|---|---|---|---|
| **A** | DNS query | **I** | UDP 53 |
| **B** | HTTPS | **II** | UDP 69 |
| **C** | SMTP | **III** | TCP 25 |
| **D** | TFTP | **IV** | TCP 443 |

Options:

- (A) A-III, B-IV, C-I, D-II
- (B) A-III, B-IV, C-II, D-I
- (C) A-I, B-II, C-IV, D-III
- (D) A-I, B-IV, C-III, D-II

<details><summary>Show answer</summary>

**(D)** A-I, B-IV, C-III, D-II

Short questions such as DNS queries go over UDP. Mail and web need a reliable stream, so they use TCP.

</details>

**Q5.** *Fields that change.* Which IPv4 header fields can change at an ordinary router (no address translation)?

- **A.** Time to live
- **B.** Header checksum
- **C.** Destination address
- **D.** Fragment offset

Options:

- (A) A, B and D only
- (B) B and D only
- (C) A and D only
- (D) D only

<details><summary>Show answer</summary>

**(A)** A, B and D only

TTL falls by 1, so the checksum must be worked out again. If the router fragments the packet, the offset changes too. The destination stays the same.

</details>

**Q6.** *UDP.* Read the assertion and the reason, then choose.

- **Assertion A:** UDP is suitable for live voice calls.
- **Reason R:** A late packet is of no use in a live call, so waiting for a repeat brings no gain.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

UDP never waits for lost data. For live sound a small gap is better than a delay, so R explains A.

</details>

**Q7.** *Opening and closing TCP.* Put the first messages of a TCP connection and its use in order.

- **A.** Client sends SYN
- **B.** Client sends ACK
- **C.** Data is sent
- **D.** Server sends SYN + ACK

Options:

- (A) D, A, B, C
- (B) A, B, D, C
- (C) D, C, B, A
- (D) A, D, B, C

<details><summary>Show answer</summary>

**(D)** A, D, B, C

Three messages set up the connection. Only then does normal data flow.

</details>

**Q8.** *Fragment offset.* A datagram carries 3000 bytes of data. The next link has an MTU of 1020 bytes and headers are 20 bytes. What is the offset field of the third fragment?

- (A) 375
- (B) 2000
- (C) 250
- (D) 125

<details><summary>Show answer</summary>

**(C)** 250

Each fragment can carry 1000 bytes, which divides by 8. The third one starts at byte 2000, and the field counts in units of 8: 2000/8 = 250.

</details>

---

[Next set: Programming in C](03-programming-in-c.md)
