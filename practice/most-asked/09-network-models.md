# Practice: Network models

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-09/03-network-models.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Layer and unit.* Match each layer with the name of its unit.

| | List I | | List II |
|---|---|---|---|
| **A** | Transport | **I** | Bit |
| **B** | Network | **II** | Packet |
| **C** | Data link | **III** | Frame |
| **D** | Physical | **IV** | Segment |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-IV, B-II, C-III, D-I
- (C) A-I, B-IV, C-III, D-II
- (D) A-IV, B-I, C-III, D-II

<details><summary>Show answer</summary>

**(B)** A-IV, B-II, C-III, D-I

On the way down each layer packs the unit of the layer above.

</details>

**Q2.** *Layer and device.* Match each device with the highest layer it normally uses.

| | List I | | List II |
|---|---|---|---|
| **A** | Repeater | **I** | Data link |
| **B** | Switch | **II** | Application |
| **C** | Router | **III** | Network |
| **D** | Application gateway | **IV** | Physical |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-IV, B-II, C-I, D-III
- (C) A-I, B-II, C-III, D-IV
- (D) A-I, B-IV, C-III, D-II

<details><summary>Show answer</summary>

**(A)** A-IV, B-I, C-III, D-II

A switch reads MAC addresses, a router reads IP addresses.

</details>

**Q3.** *Layer and job.* Match.

| | List I | | List II |
|---|---|---|---|
| **A** | Session | **I** | Encryption and data format |
| **B** | Presentation | **II** | Process-to-process delivery |
| **C** | Transport | **III** | Dialogue control and sync points |
| **D** | Network | **IV** | Finding a route |

Options:

- (A) A-III, B-I, C-IV, D-II
- (B) A-IV, B-I, C-III, D-II
- (C) A-III, B-I, C-II, D-IV
- (D) A-III, B-II, C-I, D-IV

<details><summary>Show answer</summary>

**(C)** A-III, B-I, C-II, D-IV

Session and presentation do not exist as separate layers in TCP/IP.

</details>

**Q4.** *From the user to the cable.* Order the OSI layers from top to bottom.

- **A.** Session
- **B.** Network
- **C.** Application
- **D.** Physical

Options:

- (A) D, A, B, C
- (B) C, A, B, D
- (C) A, B, C, D
- (D) B, C, A, D

<details><summary>Show answer</summary>

**(B)** C, A, B, D

The full list is application, presentation, session, transport, network, data link, physical.

</details>

**Q5.** *Overhead.* Each of 4 layers adds a 25-byte header to a 900-byte message. What share of the sent bytes is header?

- (A) 9%
- (B) 25%
- (C) 11%
- (D) 10%

<details><summary>Show answer</summary>

**(D)** 10%

100 bytes of header, 1000 bytes in all: 10%.

</details>

**Q6.** *Which address.* Which address decides which **program** on a computer gets the data?

- (A) MAC address
- (B) Subnet mask
- (C) IP address
- (D) Port number

<details><summary>Show answer</summary>

**(D)** Port number

The IP address finds the computer, the port finds the program.

</details>

**Q7.** *Switching.* Which statements are true?

- **A.** Circuit switching reserves the path before data is sent
- **B.** Packets of a datagram network may arrive in a different order
- **C.** A virtual circuit network chooses a new route for every packet
- **D.** Packet switching shares the line better when traffic comes in bursts

Options:

- (A) B, C and D only
- (B) A, B and D only
- (C) B only
- (D) A and B only

<details><summary>Show answer</summary>

**(B)** A, B and D only

In a virtual circuit all packets follow the path that was set up at the start.

</details>

**Q8.** *Layers.* Read the assertion and the reason, then choose.

- **Assertion A:** A new kind of cable can be used without changing web browsers.
- **Reason R:** Every layer must know the inner details of all the layers below it.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

Each layer uses only the **service** of the layer below. That is the main gain of building networks in layers.

</details>

---

[Next set: Artificial neural networks](10-artificial-neural-networks.md)
