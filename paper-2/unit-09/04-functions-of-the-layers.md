# Functions of the layers

[Unit 9: Data Communication and Computer Networks](../09-data-communication-networks.md)

*Framing, error control, flow control, medium access, routing, congestion control*

**Exam weight:** 42 questions in 17 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

**Data link layer**

- **Framing:** marks where a message starts and ends. **Bit stuffing** adds a 0 after five 1s.
- **Error detection:** parity, **checksum**, **CRC** (divide and send the remainder). **Hamming code** can also correct one bit.

**Worked example.** CRC: data 1101, divisor 101. Add two 0s: 110100. Divide using XOR; the remainder is 10. Send 110110.

- **Flow control:** do not send faster than the receiver can read. **Stop-and-wait:** one at a time. **Go-back-N:** on an error, resend everything from there. **Selective repeat:** resend only the lost one.

**Worked example.** Stop-and-wait: sending takes 1 ms, travelling 4.5 ms each way. Efficiency = 1 / (1 + 9) = 10%.

**Window sizes** with n-bit numbers: Go-back-N sender 2ⁿ − 1, receiver 1. Selective repeat 2ⁿ⁻¹ each.

**Medium access:** who speaks on a shared line? **Pure ALOHA** (best 18.4%), **slotted ALOHA** (36.8%), **CSMA** (listen first), CSMA/CD, CSMA/CA, token passing.

**Network layer: routing** finds the way.

- **Distance vector (RIP):** share your table with neighbours. Can suffer **count to infinity**.
- **Link state (OSPF):** everyone learns the full map and runs Dijkstra.
- **Path vector (BGP):** between large networks.

**Transport layer: congestion control** slows down when the network is crowded. TCP uses **slow start** (double each round), then **congestion avoidance** (add 1 each round). **Leaky bucket** gives a steady flow; **token bucket** allows short bursts.

**Worked example.** Slow start from 1: windows 1, 2, 4, 8, … until the threshold.

**Exam tip.** Smallest Ethernet frame: 64 bytes, so that a clash is noticed while still sending.

**Quick check.** 3-bit sequence numbers. Largest Go-back-N window?

<details>
<summary>Show the answer</summary>

2³ − 1 = 7.

</details>

### Framing

**Character count:** the first number gives the length. One mistake spoils everything after it. **Flag bytes with byte stuffing:** add an escape before special bytes in the data. **Bit stuffing:** the flag is 01111110; after five 1s in the data add a 0.

**Worked example.** Data 0111111011111 becomes 011111**0**1011111**0**: an extra 0 after each run of five 1s.

**Asked in:** [December 2023](../../previous-papers/2023.md?id=december-2023) Q35.

### Error detection: parity, checksum and CRC

**Two-dimensional parity:** parity for each row and column. It finds and corrects any single error.

**Checksum (Internet):** add the 16-bit words, add the carry back, flip all the bits. The receiver adds everything and must get all 1s.

**Worked example.** With 4-bit words 0111, 1011: the sum is 1 0010; add the carry: 0011; flip: **1100**.

**CRC, worked:** data 1101, generator 1011 (x³ + x + 1). Add three 0s: 1101000. Divide with XOR. The remainder is **001**, so send 1101001.

CRC with a good generator of degree r finds all bursts of length up to r.

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q34; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q36.

### Flow and error control: three ARQ methods

| | Stop-and-wait | Go-back-N | Selective repeat |
|---|---|---|---|
| Sender window | 1 | N | N |
| Receiver window | 1 | 1 | N |
| On a loss | Resend it | Resend it and all after | Resend only it |
| Numbers needed | 2 | N + 1 | 2N |

Let a = propagation ÷ transmission. Efficiency = N/(1 + 2a), at most 1.

**Worked example.** a = 10, N = 7: 7/21 = 33%. To reach 100% you need N ≥ 21, so at least 5 bits for Go-back-N.

**Piggybacking:** put the acknowledgement inside data going the other way.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q33.

### Sliding window, with a picture

```mermaid
sequenceDiagram
  Sender->>Receiver: 0
  Sender->>Receiver: 1 (lost)
  Sender->>Receiver: 2
  Receiver->>Sender: ACK 1 (I still want 1)
  Note over Sender: Timer ends
  Sender->>Receiver: 1
  Sender->>Receiver: 2
```

This is Go-back-N: packet 2 is sent again too.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q83; [September 2022](../../previous-papers/2022.md?id=september-2022) Q36, Q37, Q38, Q39, Q40, Q47; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q35; [December 2024](../../previous-papers/2024.md?id=december-2024) Q32; [June 2026](../../previous-papers/2026.md?id=june-2026) Q129.

### HDLC

**High-level Data Link Control** is a bit-based protocol. The frame: flag, address, control, data, FCS (CRC), flag.

- **I-frames** carry data. **S-frames** control flow and errors: RR (ready), RNR (not ready), REJ (go back), SREJ (resend one). **U-frames** set up and close the link.

**Modes:** NRM (a main station asks others to speak) and ABM (two equal stations; the usual one). **PPP** is a related byte-based protocol, used by home internet lines.

### Random access: ALOHA and CSMA

```mermaid
flowchart TD
  A["Station has a frame"] --> B{"Is the line free?"}
  B -->|No| W["Wait"]
  W --> B
  B -->|Yes| S["Send and listen"]
  S --> C{"Collision?"}
  C -->|No| D["Done"]
  C -->|Yes| J["Jam, wait a random time"]
  J --> B
```

| Method | Rule | Best use |
|---|---|---|
| Pure ALOHA | Send at any time | 18.4% at G = 0.5 |
| Slotted ALOHA | Send only at the start of a slot | 36.8% at G = 1 |
| CSMA 1-persistent | Listen; send as soon as free | Better |
| CSMA non-persistent | If busy, wait a random time | |
| CSMA p-persistent | If free, send with chance p | |
| CSMA/CD | Also listen while sending; stop on a clash | Wired Ethernet |
| CSMA/CA | Avoid clashes with waits and RTS/CTS | Wi-Fi |

**CSMA/CD condition:** sending time ≥ 2 × propagation time.

**Worked example.** 1 km cable, 2 × 10⁸ m/s, 100 Mbps: round trip 10 µs, so the smallest frame is **1000 bits**.

**Binary exponential backoff:** after the n-th clash, wait a random 0 to 2ⁿ − 1 slots (n counted up to 10). After 3 clashes: 0 to 7.

**Asked in:** [December 2023](../../previous-papers/2023.md?id=december-2023) Q59; [December 2024](../../previous-papers/2024.md?id=december-2024) Q29; [June 2026](../../previous-papers/2026.md?id=june-2026) Q132.

### Controlled access and channelisation

**Reservation:** book a slot first. **Polling:** a main station asks each in turn. **Token passing:** whoever holds the token may send. There are no clashes, but the token must not be lost.

**FDMA:** own frequency. **TDMA:** own time. **CDMA:** own code. Codes are **orthogonal**: multiply and add gives 0.

**Worked example.** Codes A = (+1, +1), B = (+1, −1). A sends +1 and B sends −1: line = (1 − 1, 1 + 1) = (0, 2). To hear A: (0 × 1 + 2 × 1)/2 = **+1**. To hear B: (0 − 2)/2 = **−1**. Both are read correctly.

### Routing algorithms, worked

**Distance vector (Bellman-Ford):** my distance = cost to a neighbour + its distance; take the smallest.

```mermaid
flowchart LR
  R["Routing"] --> N0["Distance vector: tell neighbours all, RIP"]
  R --> N1["Link state: tell all about neighbours, OSPF"]
  R --> N2["Path vector: between networks, BGP"]
```

**Worked example.** A's neighbours: B at cost 2 and C at cost 5. B says D is 4 away; C says D is 1 away. Through B: 6. Through C: 6. A tie, so either.

**Count to infinity:** bad news travels slowly. Cures: **split horizon** (do not tell a neighbour what you learned from it), **poison reverse**, and a limit (16 means unreachable in RIP).

| | Distance vector | Link state |
|---|---|---|
| Tells | Neighbours | Everyone |
| Sends | Its whole table | State of its own links |
| Method | Bellman-Ford | Dijkstra |
| Example | RIP | OSPF |

**Others:** flooding, broadcast, multicast, hierarchical routing.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q54; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q61; [December 2023](../../previous-papers/2023.md?id=december-2023) Q62.

### Congestion control

**Open loop** prevents it; **closed loop** reacts. **Leaky bucket:** water drips out at a steady rate whatever comes in. **Token bucket:** saved tokens allow a burst.

```mermaid
flowchart LR
  R["Congestion control"] --> N0["Before: open loop, good rules"]
  R --> N1["After: closed loop, choke packets"]
  R --> N2["Leaky bucket: steady output"]
  R --> N3["Token bucket: allows short bursts"]
```

**Worked example.** Token bucket: capacity C = 1 Mb, token rate r = 2 Mbps, output M = 10 Mbps. Longest burst = C/(M − r) = 1/8 = **0.125 s**.

**Asked in:** [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q34.

### How many stations succeed? ALOHA, worked

If each of n stations sends with chance p in a slot, exactly **one** sends with chance **n p (1 − p)ⁿ⁻¹**. It is best when p = 1/n, and tends to 1/e ≈ 0.368 for many stations.

**Worked example.** n = 3, p = 1/3: 3 × 1/3 × (2/3)² = 4/9 ≈ 0.444.

**Throughput:** slotted S = G e^(−G), pure S = G e^(−2G), where G = average frames tried in one frame time.

**Worked example.** Slotted ALOHA, 100-bit frames, 100 kbps: a frame takes 1 ms. If all stations together make 500 frames a second, G = 0.5. S = 0.5 × e^(−0.5) = **0.303**, so about 152 frames a second succeed.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q25; [July 2018](../../previous-papers/july-2018-paper-2.md) Q41.

### What a CRC can catch

- **All single-bit errors**, if the generator has more than one term.
- **All odd numbers of errors**, if **(x + 1)** is a factor of the generator.
- **All double errors**, if the generator does not divide xᵏ + 1 for the lengths used.
- **All bursts** of length up to r (the degree).

**Worked example.** Window needed: 100-byte packets, 64 kbps, 100 ms round trip. Pipe = 64,000 × 0.1 = 6400 bits = 800 bytes = 8 packets. With the sending time of the packet itself, 9.

**Routing words:** **static (non-adaptive)** ignores present traffic; **adaptive** reacts. **Distance vector** tables are exchanged with neighbours; **link state** routers know the whole map and run Dijkstra.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q26, Q27, Q30; [December 2016](../../previous-papers/december-2016-paper-2.md) Q29, Q30; [November 2017](../../previous-papers/november-2017-paper-2.md) Q27.

### CDMA with Walsh codes

**Walsh codes** come from a small pattern repeated:

```text
W1 = [+1]
W2 = [+1 +1]        W4 = [+1 +1 +1 +1]
     [+1 -1]             [+1 -1 +1 -1]
                         [+1 +1 -1 -1]
                         [+1 -1 -1 +1]
```

Any two rows multiply and add up to 0: they are **orthogonal**. So 4 stations can talk together, each with one row. The size is always a power of 2.

**Worked example.** 13 stations need codes of length 16.

**Asked in:** December 2024 Q16 (from an unofficial copy).

### Wi-Fi waiting times and hidden nodes

Wi-Fi gives priority by **how long you wait** after the channel is free. A shorter wait goes first.

| Gap | Length | Used for |
|---|---|---|
| **SIFS** | Shortest | ACK, CTS |
| **PIFS** | SIFS + 1 slot | The access point |
| **DIFS** | SIFS + 2 slots | Ordinary data |
| **EIFS** | Longest | After a damaged frame |

**1-persistent CSMA** sends at once when free: small delay under light load, many clashes under heavy load.

**Link state:** every router makes a packet about its own links, **floods** it, holds the same map and runs **Dijkstra**. Count to infinity is a problem of **distance vector**.

**Frame size from cable:** = 2 km, 2 × 10⁸ m/s, 10 Mbps: round trip 20 µs → 200 bits.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q17; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q111, Q114, Q117.

### Choke packets, code distance and CRC facts

**Choke packet:** a crowded router sends a message **back to the source**: slow down. **Backpressure:** each router slows the one before it. **Explicit signal:** a bit set in ordinary packets.

**Distance:** to **detect** s errors you need distance s + 1; to **correct** t errors, 2t + 1.

**Worked example.** Allowed words 000000, 000111, 111000, 111111: distance 3. If 000110 arrives, the nearest is **000111**.

**CRC:** if x + 1 divides the generator, every odd number of wrong bits is found.

**Controlled access:** reservation, polling, token passing. **Channelisation:** FDMA, TDMA, CDMA. **Random:** ALOHA, CSMA.

CDMA uses **Walsh codes**.

**Bandwidth-delay product** = bits that fit in the pipe. Example: 2 Mbps × 20 ms = 40,000 bits.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q31; [November 2021](../../previous-papers/2021.md?id=november-2021) Q100; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q36; [December 2024](../../previous-papers/2024.md?id=december-2024) Q3, Q17; [June 2025](../../previous-papers/2025.md?id=june-2025) Q24, Q38, Q39; [June 2026](../../previous-papers/2026.md?id=june-2026) Q123.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Framing

**Start here.** Bits arrive as one long stream. Where does a message begin and end?

| Method | How | If the mark appears in the data |
|---|---|---|
| Character count | Length first | One wrong count ruins the rest |
| Byte stuffing | FLAG byte | Put ESC before it |
| **Bit stuffing** | 01111110 | After **five 1s**, insert a 0 |

*Example.* 0111111101 is sent as 01111101101. The sender adds the 0 after five 1s, and the receiver removes it.

### Flow and error control

*Flow control* keeps a fast sender from flooding a slow receiver. *Error control* repeats lost frames.

Let a = propagation time ÷ transmission time.

#### Stop and wait

Send one frame; wait for its acknowledgement.

> Efficiency = 1/(1 + 2a)

**Worked example.** 1 Mbps, 1,000-bit frame, 10 ms one way. Transmission 1 ms, so a = 10 and efficiency = 1/21 = **4.8%**. A long pipe stays nearly empty.

#### Sliding window

**Start here.** Send several frames without waiting, as a kitchen sends several plates while the first is still on the way.

> Efficiency = N/(1 + 2a), at most 1, where N is the sender's window

```mermaid
sequenceDiagram
  participant S as Sender
  participant R as Receiver
  S->>R: 0
  S->>R: 1 (lost)
  S->>R: 2
  R->>S: ACK 1 (send 1 next)
  Note over R: Go-back-N drops 2. Selective repeat keeps it
  S->>R: 1 again
  Note over S: Go-back-N also sends 2 again
```

| | Stop and wait | Go-back-N | Selective repeat |
|---|---|---|---|
| Sender window | 1 | 2ᵐ − 1 | 2ᵐ⁻¹ |
| Receiver window | 1 | 1 | 2ᵐ⁻¹ |
| After a loss | Repeat one | Repeat it **and all after** | Repeat only it |
| Out-of-order frames | – | Dropped | Kept |

m = bits of the sequence number. **Rule:** sender window + receiver window ≤ 2ᵐ.

**Worked example.** a = 10 and full use wanted: N ≥ 21. Go-back-N needs 2ᵐ − 1 ≥ 21, so **5 bits**. Selective repeat needs 2ᵐ⁻¹ ≥ 21, so **6 bits**.

**Piggybacking:** the acknowledgement rides on a data frame going back.

### HDLC and PPP

| HDLC frame | Use |
|---|---|
| I (information) | Data |
| S (supervisory) | RR, RNR, REJ, SREJ |
| U (unnumbered) | Set-up and control |

Frame: flag, address, control, data, FCS, flag. HDLC is bit-oriented; PPP is byte-oriented and has LCP, NCP and authentication by PAP or CHAP.

### Sharing one medium

```mermaid
flowchart TD
  M[Multiple access] --> R[Random]
  M --> C[Controlled]
  M --> H[Channelisation]
  R --> R1["ALOHA, CSMA, CSMA/CD, CSMA/CA"]
  C --> C1["Reservation, polling, token passing"]
  H --> H1["FDMA, TDMA, CDMA"]
```

#### Random access

| Protocol | Rule | Best throughput |
|---|---|---|
| Pure ALOHA | Send at any time | S = Ge^(−2G): **18.4%** at G = ½ |
| Slotted ALOHA | Send only at a slot start | S = Ge^(−G): **36.8%** at G = 1 |
| CSMA | Listen first | Better |
| CSMA/CD | Also listen *while* sending; stop at a collision | Classic Ethernet |
| CSMA/CA | *Avoid* collisions | Wi-Fi |

**CSMA kinds:** 1-persistent (sends as soon as free), non-persistent (waits a random time), p-persistent (sends with probability p).

**Smallest frame in CSMA/CD.** The sender must still be sending when news of a collision returns:

> Transmission time ≥ 2 × propagation time

*Example.* 10 Mbps and a 51.2 µs round trip: 512 bits = **64 bytes**.

**Binary exponential backoff:** after collision n, wait K × 51.2 µs with K random from 0 to 2^min(n, 10) − 1. Give up after 16 tries. After the first collision, two stations collide again with probability **1/2**.

**CSMA/CD efficiency** ≈ 1/(1 + 6.44a).

**Why does Wi-Fi not detect collisions?** Its own signal drowns the others, and there is the **hidden station**: A and C both reach B but do not hear each other. CSMA/CA uses gaps (IFS), a random window, acknowledgements, and optional **RTS/CTS**.

#### Controlled access

| Method | Rule |
|---|---|
| Reservation | A slot in a first frame for each station |
| Polling | A primary asks each one: *poll* and *select* |
| Token passing | Only the holder of the token may send |

#### Channelisation

FDMA gives each a frequency band, TDMA a time slot, **CDMA** a code: all talk at once, as in a party where each pair speaks another language.

*CDMA example.* Codes A = (+1, +1), B = (+1, −1). A sends 1 (+1), B sends 0 (−1). On the air: (+1, +1) + (−1, +1) = (0, +2). To read B: (0 × 1 + 2 × −1)/2 = **−1**, which is 0. It works because the codes are *orthogonal* (Walsh codes).

### Ethernet and Wi-Fi

**Ethernet frame:** preamble 7, SFD 1, destination 6, source 6, type/length 2, data 46 to 1,500, FCS 4. Size without the preamble: **64 to 1,518** bytes. Switched full-duplex Ethernet has **no collisions**, so CSMA/CD is not used.

| Wi-Fi | Band | Name |
|---|---|---|
| 802.11b, g | 2.4 GHz | – |
| 802.11a, ac | 5 GHz | ac: Wi-Fi 5 |
| 802.11n | Both | Wi-Fi 4 |
| 802.11ax | Both, and 6 GHz | Wi-Fi 6, 6E |

Other numbers: 802.3 Ethernet, 802.5 token ring, 802.15.1 Bluetooth, 802.15.4 (Zigbee), 802.16 WiMAX.

**BSS:** one access point and its stations. **ESS:** several, joined by a distribution system. **Ad hoc:** no access point.

### Routing

| | Distance vector | Link state |
|---|---|---|
| Tells | Its **neighbours** its whole table | **Everyone** about its own links |
| Algorithm | Bellman-Ford | Dijkstra |
| Problem | **Count to infinity**, slow | More memory and work |
| Protocol | RIP (hops, 15 at most; 16 = infinity) | OSPF |

**Distance vector step.** X's neighbours: B at cost 2 and C at cost 5. To D, B says 6 and C says 2. X chooses min(2 + 6, 5 + 2) = **7 through C**.

**Cures for count to infinity:** split horizon, poison reverse, triggered updates, hold-down.

**Path vector:** BGP between *autonomous systems*; it carries the list of systems, so loops are seen. Inside a system: RIP, OSPF.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. Bit-stuff 11111111.
2. Transmission 2 ms, propagation 4 ms. Find the stop-and-wait efficiency.
3. With 4-bit sequence numbers, what are the largest sender windows of go-back-N and selective repeat?
4. Slotted ALOHA with G = 1. What part of the slots is empty?

<details>
<summary>Show answers</summary>

1. **111110111**.
2. **20%**. a = 2.
3. **15 and 8**.
4. **36.8%**. e⁻¹.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Utilisation.* A frame takes 2 ms to send and the one-way delay is 9 ms. ACK time is ignored. What is the efficiency of stop-and-wait?

- (A) 22%
- (B) 20%
- (C) 18%
- (D) 10%

<details><summary>Show answer</summary>

**(D)** 10%

One round lasts 2 + 2 × 9 = 20 ms and only 2 ms of it are used: 2/20 = 10%.

</details>

**Q2.** *Selective repeat window.* Sequence numbers have 4 bits. What is the largest sender window in selective repeat?

- (A) 16
- (B) 15
- (C) 8
- (D) 7

<details><summary>Show answer</summary>

**(C)** 8

Selective repeat allows half of the numbers: 2⁴/2 = 8. Go-back-N would allow 15.

</details>

**Q3.** *CSMA/CD frame.* The speed is 100 Mbps and the largest one-way delay is 4 µs. What is the smallest frame?

- (A) 1600 bits
- (B) 400 bits
- (C) 200 bits
- (D) 800 bits

<details><summary>Show answer</summary>

**(D)** 800 bits

The sender must still be sending when a clash comes back: 2 × 4 µs × 100 Mbps = 800 bits.

</details>

**Q4.** *CRC.* Data 1011, generator 1001. Which word is sent?

- (A) 1011001
- (B) 1011010
- (C) 1011011
- (D) 1011100

<details><summary>Show answer</summary>

**(B)** 1011010

Add 3 zeros: 1011000. Dividing by 1001 with XOR leaves 010, which replaces the zeros.

</details>

**Q5.** *Hamming distance.* A code has smallest distance 7. How many wrong bits can it always correct?

- (A) 3
- (B) 6
- (C) 7
- (D) 4

<details><summary>Show answer</summary>

**(A)** 3

Correcting t errors needs distance 2t + 1. 2 × 3 + 1 = 7.

</details>

**Q6.** *CSMA/CD.* Put the actions of a station in order when a clash happens.

- **A.** Listen until the cable is free
- **B.** Start to send
- **C.** Wait a random time and try again
- **D.** Notice the clash and send a jam signal

Options:

- (A) A, B, D, C
- (B) A, D, C, B
- (C) B, D, A, C
- (D) B, C, D, A

<details><summary>Show answer</summary>

**(A)** A, B, D, C

The random wait makes a second clash of the same two stations less likely.

</details>

**Q7.** *Multiple access.* Match each method with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Pure ALOHA | **I** | Try to avoid clashes, used in Wi-Fi |
| **B** | Token passing | **II** | All send together with different codes |
| **C** | CSMA/CA | **III** | Send at any moment |
| **D** | CDMA | **IV** | Send only while holding the token |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-III, B-IV, C-I, D-II
- (C) A-III, B-I, C-IV, D-II
- (D) A-I, B-IV, C-III, D-II

<details><summary>Show answer</summary>

**(B)** A-III, B-IV, C-I, D-II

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

**Q9.** *CDMA.* Chip codes are A (1, 1, 1, 1), B (1, −1, 1, −1) and C (1, 1, −1, −1). The channel carries (1, 3, −1, 1). A 0 bit is sent as −1. Station B sent

- (A) 1
- (B) Nothing
- (C) 0
- (D) It cannot be decided

<details><summary>Show answer</summary>

**(C)** Multiply by B's code: 1 − 3 − 1 − 1 = −4, and −4/4 = −1, which is a 0 bit.

</details>

## Past papers

34 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 123, 129, 132 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 111, 114, 117 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 24, 38, 39 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 3, 17, 29, 32 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 17 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 35, 59, 62 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 34, 36 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 34, 35, 36, 61 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 36, 37, 38, 39, 40, 47 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 100 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 31, 33 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 54 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 83 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q29: How are distance vector tables updated?
- Q30: How does link state routing find routes?

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q25: Exactly one of n stations transmits.
- Q26: Window size: 32-byte packets, 40 ms, 64 kbps.
- Q27: CRC condition for an odd number of errors.
- Q30: Token bucket: 16 Mb, fill 2 Mbps, output 10 Mbps.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q27: Which routing ignores current traffic?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q41: Slotted ALOHA: 200-bit frames, 200 kbps, 250 frames per second in total.
