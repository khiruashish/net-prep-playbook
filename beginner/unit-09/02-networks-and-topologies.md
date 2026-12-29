# Networks and topologies

[Back to Unit 9 lessons](../unit-09.md) · [Detailed notes for this unit](../../paper-2/09-data-communication-networks.md)

*How computers are joined: LAN, MAN, WAN, star, ring, bus, mesh, wireless*

**In this lesson:** the basics; Topologies, with pictures; LAN, MAN, WAN and the Internet; Ethernet and its frame; Wireless LANs; Backbone networks and virtual LANs; Bridges, switches and loops; Token ring and bit length; X.25, frame relay and ATM.

**Exam weight:** 4 questions in 4 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

A **network** is computers joined to share data.

**By size:** **PAN** (around you, Bluetooth), **LAN** (a building), **MAN** (a city), **WAN** (countries; the internet is the largest).

**Topology** is the shape:

- **Bus:** one main cable. Cheap, but a break stops all.
- **Star:** all joined to a central device. Easy to fix, but the centre is critical. The usual choice today.
- **Ring:** each joined to the next. A token can control turns.
- **Mesh:** everyone joined to everyone. Very safe, very costly.
- **Tree** and **hybrid** mix these.

**Worked example.** Full mesh with 6 devices: links = n(n − 1)/2 = 15. Each device needs 5 ports. A star with 6 devices needs only 6 links.

**Devices:**

- **Repeater / hub** (layer 1): repeats the signal to everyone.
- **Bridge / switch** (layer 2): sends to the right device using **MAC addresses**.
- **Router** (layer 3): joins networks using **IP addresses**.
- **Gateway:** joins different kinds of networks.

**Client-server:** one serves, others ask. **Peer-to-peer:** all are equal.

**Wireless:** **Wi-Fi (IEEE 802.11)** and **Bluetooth (802.15.1)**. Ethernet is **802.3**. Wi-Fi uses **CSMA/CA** (try to avoid clashes); wired shared Ethernet uses **CSMA/CD** (detect clashes and stop).

**Collision domain:** devices whose signals can clash. **Broadcast domain:** devices that hear a broadcast. Each switch port is its own collision domain. A router separates broadcast domains.

**Exam tip.** Hub: one collision domain, one broadcast domain. Switch with n ports: n collision domains, one broadcast domain.

**Quick check.** 5 devices in a full mesh. How many links?

<details>
<summary>Show the answer</summary>

10.

</details>

## Topologies, with pictures

```mermaid
flowchart TD
  subgraph Star
    H[Switch] --- A1[PC]
    H --- A2[PC]
    H --- A3[PC]
  end
  subgraph Ring
    R1[PC] --- R2[PC] --- R3[PC] --- R1
  end
```

| Topology | Links for n | One break causes |
|---|---|---|
| Bus | 1 main cable | All stop |
| Star | n | Only that PC is cut off |
| Ring | n | May stop all (a dual ring helps) |
| Mesh | n(n − 1)/2 | Nothing |

## LAN, MAN, WAN and the Internet

| | LAN | MAN | WAN |
|---|---|---|---|
| Area | Building | City | Country, world |
| Speed | Very high | High | Lower |
| Owner | One | One or few | Many |
| Example | Office Ethernet | City cable | Internet |

An **intranet** is a private internet for one organisation. An **extranet** opens part of it to partners. The Internet is a network of networks, joined through **ISPs** and exchange points.

## Ethernet and its frame

| Part | Bytes |
|---|---|
| Preamble and start | 8 |
| Destination address | 6 |
| Source address | 6 |
| Type or length | 2 |
| Data | 46 to 1500 |
| CRC | 4 |

Without the preamble the frame has 64 to 1518 bytes. **10Base-T:** 10 Mbps, baseband, twisted pair. **Fast Ethernet:** 100 Mbps. **Gigabit:** 1000 Mbps.

**Worked example.** Why at least 64 bytes? The sender must still be sending when a clash returns. At 10 Mbps, 512 bits take 51.2 µs, the longest round trip allowed.

## Wireless LANs

**IEEE 802.11 (Wi-Fi):** with an **access point** (infrastructure) or directly between devices (ad hoc). **Bluetooth:** a **piconet** has 1 master and up to 7 active slaves. Several piconets joined make a **scatternet**.

Wireless cannot detect clashes well while sending, so it avoids them: wait, listen, **RTS/CTS**, send, get an acknowledgement.

## Backbone networks and virtual LANs

A **backbone** joins several LANs. **Bus backbone:** LANs hang on one line through bridges. **Star backbone:** one central switch, the usual form today.

A **VLAN** groups computers by software, not by cable. Accounts staff on three floors can be one LAN. Only a router lets one VLAN talk to another. The **802.1Q** tag marks which VLAN a frame belongs to. Benefits: security, less broadcast traffic, easy moves.

## Bridges, switches and loops

A switch **learns**: it notes which address came from which port. If it does not know the destination, it sends to all ports (**flooding**). Two switches joined twice would send frames round for ever, so the **spanning tree protocol** switches off extra links.

## Token ring and bit length

**1-bit delay in metres** = speed ÷ bit rate. Example: 2 × 10⁸ m/s and 4 Mbps: 50 m. So one bit covers 50 m of cable.

**Propagation delay:** distance ÷ speed. Example: 6000 km at 2 × 10⁸ m/s: 30 ms.

**Star** needs a central device. **Mesh** needs the most cable.

**CSMA/CD order:** listen → send if free → notice a clash → wait a random time → try again.

**Asked in:** [August 2024](https://ntaexampapers.com/ugc-net-computer-science-and-applications-question-paper/) Q66; [June 2026](https://ntaexampapers.com/ugc-net-computer-science-and-applications-question-paper/) Q128, Q132, Q133; June 2023 Q68 (from an unofficial copy).

## X.25, frame relay and ATM

| | X.25 | Frame relay | ATM |
|---|---|---|---|
| Type | Virtual circuits | Virtual circuits | Virtual circuits |
| Unit | Packet | Frame of changing size | Cell of 53 bytes |
| Errors | Repairs at every step | Only **detects** and drops | Little checking |

**Datagram network:** each packet finds its own way; routers keep no facts about connections. **Virtual circuit:** the path is set first and each router keeps a line for it; packets stay in order.

**Asked in:** [November 2021](../../previous-papers/questions-by-lesson.md) Q99; [December 2023](../../previous-papers/questions-by-lesson.md) Q90; [December 2024](../../previous-papers/questions-by-lesson.md) Q70; [June 2025](../../previous-papers/questions-by-lesson.md) Q61.

---

[Previous: Data communication](../unit-09/01-data-communication.md) · [Next: Network models](../unit-09/03-network-models.md)
