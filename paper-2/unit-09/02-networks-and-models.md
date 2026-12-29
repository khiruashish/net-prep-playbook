# Networks, models and switching

[Back to Unit 9](../09-data-communication-networks.md)

**Syllabus covered:** topologies; LAN, MAN, WAN; wireless networks; the Internet; layered architecture; OSI model; TCP/IP; addresses; switching techniques; network devices; backbone networks; virtual LANs.

## Topologies

| | Links for n devices | Good | Bad |
|---|---|---|---|
| Mesh | **n(n − 1)/2** | Private, very robust | Costly |
| Star | n | Easy to manage | Centre fails, all fail |
| Bus | 1 backbone + n drops | Cheap | A break stops all |
| Ring | n | Fair, simple | A break stops it (a double ring helps) |
| Tree, hybrid | – | Scales | – |

A mesh of 8 has **28** links, and each device has 7 ports.

| | LAN | MAN | WAN |
|---|---|---|---|
| Area | Building | City | Country, world |
| Speed | High | Medium | Varies |
| Owner | One organisation | Often a provider | Many |

**Internet** (capital I) is the world network of networks. An *intranet* is private; an *extranet* lets partners in.

## Layers

**Start here.** Two managers in different countries write letters. Each gives the letter to a translator, who gives it to a secretary, who posts it. Each level talks to its equal on the other side, but really passes the work down.

```mermaid
flowchart LR
  subgraph S[Sender]
    A1[Application: data] --> T1[Transport: + port] --> N1[Network: + IP] --> D1[Data link: + MAC, trailer] --> P1[Physical: bits]
  end
  P1 --> P2
  subgraph R[Receiver]
    P2[Physical] --> D2[Data link] --> N2[Network] --> T2[Transport] --> A2[Application]
  end
```

Adding a header at each level is **encapsulation**.

| OSI layer | Work | Unit | Examples |
|---|---|---|---|
| 7 Application | Services for the user | Data | HTTP, SMTP, DNS |
| 6 Presentation | Translation, encryption, compression | Data | TLS (partly), JPEG |
| 5 Session | Dialogue, checkpoints | Data | RPC |
| 4 Transport | **Process to process** | Segment | TCP, UDP |
| 3 Network | **Source to destination**, routing | Packet | IP, ICMP |
| 2 Data link | **Hop to hop**, framing | Frame | Ethernet, PPP |
| 1 Physical | Bits on the medium | Bit | Cable, voltage |

**Memory aid (7 to 1):** All People Seem To Need Data Processing.

**TCP/IP** has four layers: application (OSI 5 to 7), transport, internet, network access. Many books draw five. OSI came as a *model*; TCP/IP came from working *protocols*.

## Four addresses

| Address | Layer | Size | Changes on the way? |
|---|---|---|---|
| Physical (MAC) | 2 | 48 bits | **At every hop** |
| Logical (IP) | 3 | 32 or 128 bits | No (except with NAT) |
| Port | 4 | 16 bits | No (except with NAT) |
| Specific | 7 | Text | No: an e-mail address or URL |

Ports: 0 to 1023 well known, 1024 to 49151 registered, the rest dynamic.

## Switching

| | Circuit | Datagram packet | Virtual circuit |
|---|---|---|---|
| Set-up | Yes | No | Yes |
| Path | Fixed, reserved | Each packet alone | Fixed, not always reserved |
| Order kept | Yes | No | Yes |
| Address in each packet | No | Full | Short number |
| Example | Old telephone | **Internet** | ATM, MPLS |

**Message switching** stores the whole message at each node.

**Store and forward.** A message of M bits over k links of rate R needs k × M/R. Cut into packets of P bits, it needs (M/P + k − 1) × P/R. For 10,000 bits, 3 links, 10 kbps: as one message **3 s**; as 1,000-bit packets 12 × 0.1 = **1.2 s** (without headers and propagation).

## Devices

| Device | Layer | Uses | Collision domains | Broadcast domains |
|---|---|---|---|---|
| Repeater, hub | 1 | Bits | One for all | One |
| Bridge, **switch** | 2 | MAC | **One per port** | One |
| **Router** | 3 | IP | One per port | **One per port** |
| Gateway | Up to 7 | Translates protocols | – | – |

**A switch learns.** It notes the *source* address and port of each frame. If the destination is unknown, it floods. **Spanning tree protocol** switches off extra links so that frames do not circle for ever.

**Backbone:** *bus* backbone, *star* (collapsed) backbone, or remote bridges joined by point-to-point links.

## Virtual LANs

**Start here.** Sales and Accounts sit mixed on three floors, on the same switches. A VLAN groups them by *software*, not by cable.

- Each VLAN is its own **broadcast domain**. Traffic between VLANs needs a router (or a layer 3 switch).
- Membership by port, MAC address, IP address or a mix.
- **IEEE 802.1Q** adds a 4-byte tag with a 12-bit VLAN number: up to **4,094** usable.
- Benefits: less broadcast traffic, more security, moves without new cable.

## Check yourself

1. How many links has a full mesh of 10 devices?
2. Which layer does a frame belong to?
3. A router with 3 ports joins three switches of 8 PCs. How many broadcast domains are there?
4. Which address changes at each router?

<details>
<summary>Show answers</summary>

1. **45**.
2. **Data link**.
3. **3**.
4. **MAC**.

</details>
