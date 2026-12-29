# Data link layer and LANs

[Back to Unit 9](../09-data-communication-networks.md)

**Syllabus covered:** framing; flow and error control; sliding window protocols; HDLC; multiple access (CSMA/CD, CSMA/CA, reservation, polling, token passing, FDMA, CDMA, TDMA); wired and wireless LANs.

Error detection codes are in [Data communication](01-data-communication.md).

## Framing

**Start here.** Bits arrive as one long stream. Where does a message begin and end?

| Method | How | If the mark appears in the data |
|---|---|---|
| Character count | Length first | One wrong count ruins the rest |
| Byte stuffing | FLAG byte | Put ESC before it |
| **Bit stuffing** | 01111110 | After **five 1s**, insert a 0 |

*Example.* 0111111101 is sent as 01111101101. The sender adds the 0 after five 1s, and the receiver removes it.

## Flow and error control

*Flow control* keeps a fast sender from flooding a slow receiver. *Error control* repeats lost frames.

Let a = propagation time ÷ transmission time.

### Stop and wait

Send one frame; wait for its acknowledgement.

> Efficiency = 1/(1 + 2a)

**Worked example.** 1 Mbps, 1,000-bit frame, 10 ms one way. Transmission 1 ms, so a = 10 and efficiency = 1/21 = **4.8%**. A long pipe stays nearly empty.

### Sliding window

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

## HDLC and PPP

| HDLC frame | Use |
|---|---|
| I (information) | Data |
| S (supervisory) | RR, RNR, REJ, SREJ |
| U (unnumbered) | Set-up and control |

Frame: flag, address, control, data, FCS, flag. HDLC is bit-oriented; PPP is byte-oriented and has LCP, NCP and authentication by PAP or CHAP.

## Sharing one medium

```mermaid
flowchart TD
  M[Multiple access] --> R[Random]
  M --> C[Controlled]
  M --> H[Channelisation]
  R --> R1["ALOHA, CSMA, CSMA/CD, CSMA/CA"]
  C --> C1["Reservation, polling, token passing"]
  H --> H1["FDMA, TDMA, CDMA"]
```

### Random access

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

### Controlled access

| Method | Rule |
|---|---|
| Reservation | A slot in a first frame for each station |
| Polling | A primary asks each one: *poll* and *select* |
| Token passing | Only the holder of the token may send |

### Channelisation

FDMA gives each a frequency band, TDMA a time slot, **CDMA** a code: all talk at once, as in a party where each pair speaks another language.

*CDMA example.* Codes A = (+1, +1), B = (+1, −1). A sends 1 (+1), B sends 0 (−1). On the air: (+1, +1) + (−1, +1) = (0, +2). To read B: (0 × 1 + 2 × −1)/2 = **−1**, which is 0. It works because the codes are *orthogonal* (Walsh codes).

## Ethernet and Wi-Fi

**Ethernet frame:** preamble 7, SFD 1, destination 6, source 6, type/length 2, data 46 to 1,500, FCS 4. Size without the preamble: **64 to 1,518** bytes. Switched full-duplex Ethernet has **no collisions**, so CSMA/CD is not used.

| Wi-Fi | Band | Name |
|---|---|---|
| 802.11b, g | 2.4 GHz | – |
| 802.11a, ac | 5 GHz | ac: Wi-Fi 5 |
| 802.11n | Both | Wi-Fi 4 |
| 802.11ax | Both, and 6 GHz | Wi-Fi 6, 6E |

Other numbers: 802.3 Ethernet, 802.5 token ring, 802.15.1 Bluetooth, 802.15.4 (Zigbee), 802.16 WiMAX.

**BSS:** one access point and its stations. **ESS:** several, joined by a distribution system. **Ad hoc:** no access point.

## Check yourself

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
