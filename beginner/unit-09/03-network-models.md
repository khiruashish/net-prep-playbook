# Network models

[Back to Unit 9 lessons](../unit-09.md) · [Detailed notes for this unit](../../paper-2/09-data-communication-networks.md)

*Layers that share the job: OSI’s 7 layers and TCP/IP*

**In this lesson:** the basics; Protocols, interfaces and services; What each OSI layer does; OSI and TCP/IP compared; Four kinds of addresses; Switching techniques, worked; Connecting devices by layer; Header overhead and which layer does what; Layer order questions.

**Exam weight:** 28 questions in 18 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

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

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q84.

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q86; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q14.

## Switching techniques, worked

| | Circuit | Datagram packet | Virtual circuit |
|---|---|---|---|
| Set-up | Yes | No | Yes |
| Path | Fixed, reserved | May differ | Fixed, shared |
| Order kept | Yes | Not surely | Yes |
| Example | Old phone | Internet | ATM, Frame Relay |

**Worked example.** Send 8000 bits through 3 links of 1 Mbps, ignoring travel time. **Message switching:** 3 × 8 = 24 ms. **Packets of 1000 bits:** 8 packets: (3 + 8 − 1) × 1 = **10 ms**. Pieces overlap, as in a pipeline.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q93; [December 2024](../../previous-papers/sessions/december-2024.md) Q70; [June 2025](../../previous-papers/sessions/june-2025.md) Q61.

## Connecting devices by layer

| Device | Layer | Decides by |
|---|---|---|
| Hub, repeater | 1 | Nothing; repeats to all |
| Bridge, switch | 2 | MAC address |
| Router, layer-3 switch | 3 | IP address |
| Gateway | Up to 7 | Changes between protocols |

## Header overhead and which layer does what

**Worked example.** Send a 60-byte message through 3 layers, each adding a 20-byte header: 120 bytes in all. Overhead 50%.

**Worked example.** A 100-byte message cut into 20 packets with 4-byte headers: 100 + 80 = 180 bytes.

| Job | Layer |
|---|---|
| Process to process (end to end) | Transport |
| Host to host, routing | Network |
| Hop to hop, frames | Data link |
| Dialogue control | Session |
| Encryption, compression | Presentation |

A packet for another network goes to the **default gateway** (a router). A **virtual circuit** keeps the order; a datagram network does not.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q28; [December 2016](../../previous-papers/december-2016-paper-2.md) Q26, Q28; [November 2017](../../previous-papers/november-2017-paper-2.md) Q26, Q29; [July 2018](../../previous-papers/july-2018-paper-2.md) Q46; [June 2019](../../previous-papers/sessions/june-2019.md) Q86.

## Layer order questions

**From the bottom:** physical, data link, network, transport, session, presentation, application.

| Phrase | Layer |
|---|---|
| Bits on the channel | Physical |
| Packets into frames | Data link |
| Controls the subnet, routing | Network |
| Connection-oriented or not, end to end | Transport |
| Dialogue control | Session |
| Encryption, format | Presentation |
| User's program | Application |

**Protocols:** PPP: data link. BGP: used for routing, so listed under network (it runs on top of TCP). TCP: transport. SMTP: application.

**Units:** segment (transport), datagram or packet (internet), frame (data link).

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q63; [June 2019](../../previous-papers/sessions/june-2019.md) Q87; [December 2019](../../previous-papers/sessions/december-2019.md) Q82; [November 2020](../../previous-papers/sessions/november-2020.md) Q72; [November 2021](../../previous-papers/sessions/november-2021.md) Q91; [September 2022](../../previous-papers/sessions/september-2022.md) Q49; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q74; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q84; [June 2023](../../previous-papers/sessions/june-2023.md) Q22; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q109, Q116; [June 2026](../../previous-papers/sessions/june-2026.md) Q122, Q126, Q127, Q134.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q26: Match layers and protocols.
- Q28: Where does a packet for another network go?

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q28: 48-byte message in 24 packets with 3-byte headers.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q26: Which device forwards by MAC address?
- Q29: Which is the end-to-end layer?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q46: Circuit, packet and message switching.

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/09-network-models.md), in the style of the exam.

---

[Previous: Networks and topologies](../unit-09/02-networks-and-topologies.md) · [Next: Functions of the layers](../unit-09/04-functions-of-the-layers.md)
