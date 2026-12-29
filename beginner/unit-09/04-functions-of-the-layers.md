# Functions of the layers

[Back to Unit 9 lessons](../unit-09.md) · [Detailed notes for this unit](../../paper-2/09-data-communication-networks.md)

*Framing, error control, flow control, medium access, routing, congestion control*

**In this lesson:** the basics; Framing; Error detection: parity, checksum and CRC; Flow and error control: three ARQ methods; Sliding window, with a picture; HDLC; Random access: ALOHA and CSMA; Controlled access and channelisation; Routing algorithms, worked; Congestion control; How many stations succeed? ALOHA, worked; What a CRC can catch; CDMA with Walsh codes; Wi-Fi waiting times and hidden nodes; Choke packets, code distance and CRC facts.

**Exam weight:** 42 questions in 17 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## Framing

**Character count:** the first number gives the length. One mistake spoils everything after it. **Flag bytes with byte stuffing:** add an escape before special bytes in the data. **Bit stuffing:** the flag is 01111110; after five 1s in the data add a 0.

**Worked example.** Data 0111111011111 becomes 011111**0**1011111**0**: an extra 0 after each run of five 1s.

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q35.

## Error detection: parity, checksum and CRC

**Two-dimensional parity:** parity for each row and column. It finds and corrects any single error.

**Checksum (Internet):** add the 16-bit words, add the carry back, flip all the bits. The receiver adds everything and must get all 1s.

**Worked example.** With 4-bit words 0111, 1011: the sum is 1 0010; add the carry: 0011; flip: **1100**.

**CRC, worked:** data 1101, generator 1011 (x³ + x + 1). Add three 0s: 1101000. Divide with XOR. The remainder is **001**, so send 1101001.

CRC with a good generator of degree r finds all bursts of length up to r.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q34; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q36.

## Flow and error control: three ARQ methods

| | Stop-and-wait | Go-back-N | Selective repeat |
|---|---|---|---|
| Sender window | 1 | N | N |
| Receiver window | 1 | 1 | N |
| On a loss | Resend it | Resend it and all after | Resend only it |
| Numbers needed | 2 | N + 1 | 2N |

Let a = propagation ÷ transmission. Efficiency = N/(1 + 2a), at most 1.

**Worked example.** a = 10, N = 7: 7/21 = 33%. To reach 100% you need N ≥ 21, so at least 5 bits for Go-back-N.

**Piggybacking:** put the acknowledgement inside data going the other way.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q33.

## Sliding window, with a picture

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

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q83; [September 2022](../../previous-papers/sessions/september-2022.md) Q36, Q37, Q38, Q39, Q40, Q47; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q35; [December 2024](../../previous-papers/sessions/december-2024.md) Q32; [June 2026](../../previous-papers/sessions/june-2026.md) Q129.

## HDLC

**High-level Data Link Control** is a bit-based protocol. The frame: flag, address, control, data, FCS (CRC), flag.

- **I-frames** carry data. **S-frames** control flow and errors: RR (ready), RNR (not ready), REJ (go back), SREJ (resend one). **U-frames** set up and close the link.

**Modes:** NRM (a main station asks others to speak) and ABM (two equal stations; the usual one). **PPP** is a related byte-based protocol, used by home internet lines.

## Random access: ALOHA and CSMA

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

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q59; [December 2024](../../previous-papers/sessions/december-2024.md) Q29; [June 2026](../../previous-papers/sessions/june-2026.md) Q132.

## Controlled access and channelisation

**Reservation:** book a slot first. **Polling:** a main station asks each in turn. **Token passing:** whoever holds the token may send. There are no clashes, but the token must not be lost.

**FDMA:** own frequency. **TDMA:** own time. **CDMA:** own code. Codes are **orthogonal**: multiply and add gives 0.

**Worked example.** Codes A = (+1, +1), B = (+1, −1). A sends +1 and B sends −1: line = (1 − 1, 1 + 1) = (0, 2). To hear A: (0 × 1 + 2 × 1)/2 = **+1**. To hear B: (0 − 2)/2 = **−1**. Both are read correctly.

## Routing algorithms, worked

**Distance vector (Bellman-Ford):** my distance = cost to a neighbour + its distance; take the smallest.

**Worked example.** A's neighbours: B at cost 2 and C at cost 5. B says D is 4 away; C says D is 1 away. Through B: 6. Through C: 6. A tie, so either.

**Count to infinity:** bad news travels slowly. Cures: **split horizon** (do not tell a neighbour what you learned from it), **poison reverse**, and a limit (16 means unreachable in RIP).

| | Distance vector | Link state |
|---|---|---|
| Tells | Neighbours | Everyone |
| Sends | Its whole table | State of its own links |
| Method | Bellman-Ford | Dijkstra |
| Example | RIP | OSPF |

**Others:** flooding, broadcast, multicast, hierarchical routing.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q54; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q61; [December 2023](../../previous-papers/sessions/december-2023.md) Q62.

## Congestion control

**Open loop** prevents it; **closed loop** reacts. **Leaky bucket:** water drips out at a steady rate whatever comes in. **Token bucket:** saved tokens allow a burst.

**Worked example.** Token bucket: capacity C = 1 Mb, token rate r = 2 Mbps, output M = 10 Mbps. Longest burst = C/(M − r) = 1/8 = **0.125 s**.

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q34.

## How many stations succeed? ALOHA, worked

If each of n stations sends with chance p in a slot, exactly **one** sends with chance **n p (1 − p)ⁿ⁻¹**. It is best when p = 1/n, and tends to 1/e ≈ 0.368 for many stations.

**Worked example.** n = 3, p = 1/3: 3 × 1/3 × (2/3)² = 4/9 ≈ 0.444.

**Throughput:** slotted S = G e^(−G), pure S = G e^(−2G), where G = average frames tried in one frame time.

**Worked example.** Slotted ALOHA, 100-bit frames, 100 kbps: a frame takes 1 ms. If all stations together make 500 frames a second, G = 0.5. S = 0.5 × e^(−0.5) = **0.303**, so about 152 frames a second succeed.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q25; [July 2018](../../previous-papers/july-2018-paper-2.md) Q41.

## What a CRC can catch

- **All single-bit errors**, if the generator has more than one term.
- **All odd numbers of errors**, if **(x + 1)** is a factor of the generator.
- **All double errors**, if the generator does not divide xᵏ + 1 for the lengths used.
- **All bursts** of length up to r (the degree).

**Worked example.** Window needed: 100-byte packets, 64 kbps, 100 ms round trip. Pipe = 64,000 × 0.1 = 6400 bits = 800 bytes = 8 packets. With the sending time of the packet itself, 9.

**Routing words:** **static (non-adaptive)** ignores present traffic; **adaptive** reacts. **Distance vector** tables are exchanged with neighbours; **link state** routers know the whole map and run Dijkstra.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q26, Q27, Q30; [December 2016](../../previous-papers/december-2016-paper-2.md) Q29, Q30; [November 2017](../../previous-papers/november-2017-paper-2.md) Q27.

## CDMA with Walsh codes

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

## Wi-Fi waiting times and hidden nodes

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

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q17; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q111, Q114, Q117.

## Choke packets, code distance and CRC facts

**Choke packet:** a crowded router sends a message **back to the source**: slow down. **Backpressure:** each router slows the one before it. **Explicit signal:** a bit set in ordinary packets.

**Distance:** to **detect** s errors you need distance s + 1; to **correct** t errors, 2t + 1.

**Worked example.** Allowed words 000000, 000111, 111000, 111111: distance 3. If 000110 arrives, the nearest is **000111**.

**CRC:** if x + 1 divides the generator, every odd number of wrong bits is found.

**Controlled access:** reservation, polling, token passing. **Channelisation:** FDMA, TDMA, CDMA. **Random:** ALOHA, CSMA.

CDMA uses **Walsh codes**.

**Bandwidth-delay product** = bits that fit in the pipe. Example: 2 Mbps × 20 ms = 40,000 bits.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q31; [November 2021](../../previous-papers/sessions/november-2021.md) Q100; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q36; [December 2024](../../previous-papers/sessions/december-2024.md) Q3, Q17; [June 2025](../../previous-papers/sessions/june-2025.md) Q24, Q38, Q39; [June 2026](../../previous-papers/sessions/june-2026.md) Q123.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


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

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/09-functions-of-the-layers.md), in the style of the exam.

---

[Previous: Network models](../unit-09/03-network-models.md) · [Next: Protocols and addressing](../unit-09/05-protocols-and-addressing.md)
