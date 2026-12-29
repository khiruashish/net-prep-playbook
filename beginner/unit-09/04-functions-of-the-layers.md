# Functions of the layers

[Back to Unit 9 lessons](../unit-09.md) · [Detailed notes for this unit](../../paper-2/09-data-communication-networks.md)

*Framing, error control, flow control, medium access, routing, congestion control*

**In this lesson:** the basics; Framing; Error detection: parity, checksum and CRC; Flow and error control: three ARQ methods; Sliding window, with a picture; HDLC; Random access: ALOHA and CSMA; Controlled access and channelisation; Routing algorithms, worked; Congestion control.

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

## Error detection: parity, checksum and CRC

**Two-dimensional parity:** parity for each row and column. It finds and corrects any single error.

**Checksum (Internet):** add the 16-bit words, add the carry back, flip all the bits. The receiver adds everything and must get all 1s.

**Worked example.** With 4-bit words 0111, 1011: the sum is 1 0010; add the carry: 0011; flip: **1100**.

**CRC, worked:** data 1101, generator 1011 (x³ + x + 1). Add three 0s: 1101000. Divide with XOR. The remainder is **001**, so send 1101001.

CRC with a good generator of degree r finds all bursts of length up to r.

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

## Congestion control

**Open loop** prevents it; **closed loop** reacts. **Leaky bucket:** water drips out at a steady rate whatever comes in. **Token bucket:** saved tokens allow a burst.

**Worked example.** Token bucket: capacity C = 1 Mb, token rate r = 2 Mbps, output M = 10 Mbps. Longest burst = C/(M − r) = 1/8 = **0.125 s**.

---

[Previous: Network models](../unit-09/03-network-models.md) · [Next: Protocols and addressing](../unit-09/05-protocols-and-addressing.md)
