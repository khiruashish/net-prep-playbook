# Network models

[Back to Unit 9 lessons](../unit-09.md) · [Detailed notes for this unit](../../paper-2/09-data-communication-networks.md)

*Layers that share the job: OSI’s 7 layers and TCP/IP*

**In this lesson:** the basics; Protocols, interfaces and services; What each OSI layer does; OSI and TCP/IP compared; Four kinds of addresses; Switching techniques, worked; Connecting devices by layer.

## The basics

Sending a letter needs many people: writer, postman, sorting office, driver. Networks also split the job into **layers**. Each layer serves the one above.

**OSI model, 7 layers** from top to bottom:

- **7 Application:** what the user's program uses (HTTP, email).
- **6 Presentation:** format, encryption, compression.
- **5 Session:** starts, keeps and ends a conversation.
- **4 Transport:** delivery from program to program (TCP, UDP). Unit: **segment**.
- **3 Network:** finds the route using IP addresses. Unit: **packet**.
- **2 Data link:** safe delivery to the next device using MAC addresses. Unit: **frame**.
- **1 Physical:** the actual signals. Unit: **bit**.

Memory line from top to bottom: "All People Seem To Need Data Processing".

**TCP/IP model** is what the internet uses: **application** (OSI 5, 6, 7), **transport**, **internet**, and **network access** (OSI 1, 2).

**Encapsulation:** each layer adds its own **header**, like putting a letter in an envelope, then in a bag, then in a truck. The receiver opens them in reverse.

**Worked example.** A 1000-byte message with a 20-byte TCP header, 20-byte IP header and 18 bytes for Ethernet: 1058 bytes are sent. Efficiency = 1000/1058 ≈ 94.5%.

**Three addresses:** **port** (which program, layer 4), **IP** (which computer, layer 3), **MAC** (which network card, layer 2, 48 bits).

**Exam tip.** Data link delivers hop to hop, network delivers host to host, transport delivers process to process.

**Quick check.** Which layer does encryption and compression in OSI?

<details>
<summary>Show the answer</summary>

Presentation.

</details>

## Protocols, interfaces and services

A **protocol** is the agreement between the same layers of two computers. An **interface** is the agreement between neighbouring layers of one computer. Three parts of a protocol: **syntax** (format), **semantics** (meaning), **timing**.

**Connection-oriented** service is like a phone call: set up, use, close. **Connectionless** is like posting letters: each goes alone.

## What each OSI layer does

| Layer | Main jobs | Unit | Examples |
|---|---|---|---|
| 7 Application | Services for the user | Data | HTTP, SMTP, FTP |
| 6 Presentation | Format, encrypt, compress | Data | JPEG, TLS (often placed here) |
| 5 Session | Dialogue, checkpoints | Data | RPC, NetBIOS |
| 4 Transport | Process to process, reliability | Segment | TCP, UDP |
| 3 Network | Route, logical address | Packet | IP, ICMP |
| 2 Data link | Framing, errors, access | Frame | Ethernet, PPP, HDLC |
| 1 Physical | Bits on the medium | Bit | Cables, hubs |

## OSI and TCP/IP compared

| | OSI | TCP/IP |
|---|---|---|
| Layers | 7 | 4 (some books draw 5) |
| Came | Model first, then protocols | Protocols first |
| Network layer | Both kinds of service | Connectionless only |
| Transport layer | Connection-oriented | Both |

## Four kinds of addresses

| Address | Layer | Size | Example |
|---|---|---|---|
| Physical (MAC) | Data link | 48 bits | 00:1A:2B:3C:4D:5E |
| Logical (IP) | Network | 32 or 128 bits | 192.168.1.5 |
| Port | Transport | 16 bits | 80 |
| Specific | Application | Varies | asha@example.com |

On the way, the **MAC address changes at every hop**, but the source and destination IP addresses stay the same (without NAT).

## Switching techniques, worked

| | Circuit | Datagram packet | Virtual circuit |
|---|---|---|---|
| Set-up | Yes | No | Yes |
| Path | Fixed, reserved | May differ | Fixed, shared |
| Order kept | Yes | Not surely | Yes |
| Example | Old phone | Internet | ATM, Frame Relay |

**Worked example.** Send 8000 bits through 3 links of 1 Mbps, ignoring travel time. **Message switching:** 3 × 8 = 24 ms. **Packets of 1000 bits:** 8 packets: (3 + 8 − 1) × 1 = **10 ms**. Pieces overlap, as in a pipeline.

## Connecting devices by layer

| Device | Layer | Decides by |
|---|---|---|
| Hub, repeater | 1 | Nothing; repeats to all |
| Bridge, switch | 2 | MAC address |
| Router, layer-3 switch | 3 | IP address |
| Gateway | Up to 7 | Changes between protocols |

---

[Previous: Networks and topologies](../unit-09/02-networks-and-topologies.md) · [Next: Functions of the layers](../unit-09/04-functions-of-the-layers.md)
