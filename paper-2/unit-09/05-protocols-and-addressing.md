# Protocols and addressing

[Unit 9: Data Communication and Computer Networks](../09-data-communication-networks.md)

*The rules and addresses: IPv4, IPv6, subnetting, TCP, UDP, DNS, HTTP, email*

**Exam weight:** 59 questions in 18 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

**IPv4 address:** 32 bits, written as four numbers, such as 192.168.1.10. One part names the network, the rest names the device.

**Classes by first number:** **A** 1–126, **B** 128–191, **C** 192–223, **D** 224–239 (multicast), **E** 240–255 (reserved). 127 is for testing your own machine.

**CIDR** writes the network length after a slash. /24 means 24 network bits, leaving 8 for devices: 2⁸ − 2 = 254 usable. Two are kept: the network address and the broadcast address.

**Worked example.** 192.168.1.0/26: 6 device bits, 64 addresses, 62 usable. Blocks start at 0, 64, 128, 192. The address 192.168.1.100 is in block 64: network .64, broadcast .127.

**Private addresses:** 10.x.x.x, 172.16–31.x.x, 192.168.x.x. **NAT** lets many of them share one public address.

**IPv6:** 128 bits, written in hexadecimal. A simpler header, no broadcast.

**Transport:**

- **TCP:** careful. Connection first (**3-way handshake**: SYN, SYN-ACK, ACK), in order, resends lost data. For web, email, files.
- **UDP:** quick, no promise. For live video, games, DNS. Header 8 bytes; TCP's is at least 20.

**Helpers:** **ARP** (IP to MAC), **DHCP** (gives you an IP address), **ICMP** (error messages, ping), **DNS** (names to IP).

**Application:** HTTP 80, HTTPS 443, FTP 20 and 21, SSH 22, Telnet 23, SMTP 25 (send mail), DNS 53, POP3 110, IMAP 143.

**Exam tip.** SMTP pushes mail out. POP3 and IMAP bring it in; IMAP keeps it on the server.

**Quick check.** How many usable hosts are in a /28?

<details>
<summary>Show the answer</summary>

2⁴ − 2 = 14.

</details>

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q62; [December 2019](../../previous-papers/2019.md?id=december-2019) Q53; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q32; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q115.

### The IPv4 header

| Field | Bits | Use |
|---|---|---|
| Version | 4 | 4 |
| Header length | 4 | In units of 4 bytes; 5 to 15 |
| Service type | 8 | Priority |
| Total length | 16 | Up to 65,535 bytes |
| Identification, flags, offset | 16 + 3 + 13 | Fragments |
| Time to live | 8 | Falls by 1 at each router; at 0 the packet is dropped |
| Protocol | 8 | TCP 6, UDP 17, ICMP 1 |
| Header checksum | 16 | Checks the header only |
| Source, destination | 32 + 32 | Addresses |

The header has 20 to 60 bytes. The TTL stops packets from travelling for ever.

### Reading IPv4 header numbers, worked

Header begins 45 00 02 58 … 40 06 …

- 4 = IPv4. 5 = header of 5 × 4 = **20 bytes**.
- 0258 in hex = **600** bytes in all, so 580 bytes of data. Efficiency = 580/600 = 96.7%.
- 40 in hex = 64: it may pass at most **64** more routers.
- 06 = **TCP** (17 = UDP, 1 = ICMP, 2 = IGMP).

**MTU:** the largest packet a link carries. If the **DF** ("do not fragment") bit is 1 and the packet is too large, the router drops it and sends an ICMP message.

**What may change on the way?** TTL, checksum (because the TTL changed), fragment fields. The source and destination stay, without NAT.

**Special addresses:** 127.x.x.x is the **loopback**: your own machine. **IGMP** manages multicast groups. ICMP reports to the **sender**, not the receiver. IP itself is **unreliable** and connectionless.

**Class B with mask 255.255.240.0:** 12 host bits, so 4094 hosts.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q85; [June 2023](../../previous-papers/2023.md?id=june-2023) Q96, Q97, Q98, Q99, Q100; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q19; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q115; [June 2026](../../previous-papers/2026.md?id=june-2026) Q125.

### Fragmentation, worked

A packet of 4000 bytes (20 header + 3980 data) must cross a link that allows 1500.

| Piece | Data | Offset (÷ 8) | More pieces? |
|---|---|---|---|
| 1 | 1480 | 0 | Yes |
| 2 | 1480 | 185 | Yes |
| 3 | 1020 | 370 | No |

The data of each piece except the last must be a multiple of 8. In IPv4 only the final receiver joins them.

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q63; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q61; [June 2023](../../previous-papers/2023.md?id=june-2023) Q55.

### Binary addresses and largest sizes

**Worked example.** 11000000 10101000 00000101 00001010 = 192.168.5.10. Turn each group of 8 separately.

**MAC address:** 48 bits in every kind of Ethernet, Gigabit too.

An IP packet holds at most 65,535 bytes. Minus 20 (IP) and 20 (TCP) leaves **65,495** bytes of TCP data in one segment. The application itself may hand TCP any amount; TCP cuts it into segments.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q27; [November 2017](../../previous-papers/november-2017-paper-2.md) Q28; [July 2018](../../previous-papers/july-2018-paper-2.md) Q43.

### How much of IPv4 has each class?

| Class | First bits | Share of all addresses |
|---|---|---|
| A | 0 | 50% |
| B | 10 | 25% |
| C | 110 | 12.5% |
| D | 1110 | 6.25% |
| E | 1111 | 6.25% |

Each further fixed bit halves the share. Class A has few networks, but they are huge.

**Kinds of delivery:** **unicast** (one receiver), **multicast** (a group), **broadcast** (all in the network), **anycast** (the nearest of a group).

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q88.

### Subnetting, worked

**Worked example.** Divide 200.10.20.0/24 into 4 equal subnets. 4 = 2², so borrow 2 bits: /26. Mask 255.255.255.192. Each has 64 addresses and 62 usable.

| Subnet | Usable | Broadcast |
|---|---|---|
| .0 | .1 to .62 | .63 |
| .64 | .65 to .126 | .127 |
| .128 | .129 to .190 | .191 |
| .192 | .193 to .254 | .255 |

**Worked example.** Which network is 172.16.45.14/20 in? The mask is 255.255.240.0. 45 AND 240 = 32. Network **172.16.32.0**, broadcast 172.16.47.255.

**Supernetting** joins blocks: four /24 blocks starting at a multiple of 4 make one /22. Routers use the **longest matching prefix**.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q87; [November 2021](../../previous-papers/2021.md?id=november-2021) Q95; [September 2022](../../previous-papers/2022.md?id=september-2022) Q48; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q91, Q93, Q94, Q95.

### Longest prefix match

A router chooses the matching line with the **longest** mask.

**Worked example.** Lines: 10.1.0.0/16 → R1, 10.1.8.0/21 → R2, otherwise R3. Packet to 10.1.9.5: it fits /16, and also /21 (10.1.8.0 to 10.1.15.255). It goes to **R2**.

**Which subnet mask?** = Need 200 subnets from a class B: 8 bits (256): mask 255.255.255.0.

**Two hosts, each with its own mask,** may disagree about being in the same network. Test with **each** mask.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q87; [June 2019](../../previous-papers/2019.md?id=june-2019) Q84; [December 2019](../../previous-papers/2019.md?id=december-2019) Q53; [November 2021](../../previous-papers/2021.md?id=november-2021) Q95; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q62; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q92; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q58, Q69, Q80.

### IPv6

Its header has a fixed 40 bytes: version, traffic class, flow label, payload length, next header, hop limit and two 128-bit addresses.

| | IPv4 | IPv6 |
|---|---|---|
| Address | 32 bits | 128 bits |
| Header checksum | Yes | No |
| Routers may fragment | Yes | No, only the sender |
| Broadcast | Yes | No; multicast and anycast |

**Shortening:** drop leading zeros, and replace one run of zero groups with ::. Example: 2001:0db8:0000:0000:0000:0000:0000:0001 becomes 2001:db8::1.

**Moving over:** dual stack, tunnelling, translation.

### ARP, ICMP and delivery

**ARP** asks everyone on the LAN, "Who has 192.168.1.5?". The owner answers with its MAC address, which is stored for a while. The question is a broadcast and the answer goes to one.

```mermaid
flowchart TD
  A["I know the IP address"] -->|"ARP asks all"| B["Owner answers with its MAC address"]
  C["I know my MAC address"] -->|"DHCP"| D["Server gives an IP address"]
```

**Direct delivery:** the receiver is on my network, so send straight to it. **Indirect:** it is not, so send to the **router**: the router's MAC, but the final IP address.

**ICMP** reports problems: destination unreachable, time exceeded, echo (ping). **traceroute** uses growing TTLs to find each router.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q82; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q33; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q134.

### UDP and TCP segments

**UDP header (8 bytes):** source port, destination port, length, checksum.

**TCP header (20 to 60 bytes):** ports, sequence number, acknowledgement number, flags (SYN, ACK, FIN, RST, PSH, URG), window, checksum. Numbers count **bytes**, not segments.

```mermaid
sequenceDiagram
  Client->>Server: SYN, seq = 100
  Server->>Client: SYN + ACK, seq = 300, ack = 101
  Client->>Server: ACK, seq = 101, ack = 301
```

Closing takes four steps: FIN, ACK, FIN, ACK.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q46; [December 2023](../../previous-papers/2023.md?id=december-2023) Q34; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q68; [June 2026](../../previous-papers/2026.md?id=june-2026) Q130.

### TCP flow, error and congestion control

**Flow control:** the receiver tells how much room it has (**window**). **Error control:** checksum, acknowledgements, timers; three repeated ACKs mean a loss (**fast retransmit**).

```mermaid
flowchart TD
  N0["Slow start: window doubles"] --> N1
  N1["Threshold: grows by 1 each round"] --> N2
  N2["Loss seen"] --> N3
  N3["Cut the window"] --> N4
  N4["Grow again"]
```

**Congestion, worked.** Threshold 8, start 1:

| Round | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Window | 1 | 2 | 4 | 8 | 9 | 10 |

Doubling up to 8, then +1. **If a timer ends** at window 10: threshold = 5 and the window goes back to 1. **If three repeated ACKs come** (Reno): threshold = 5 and it continues from 5.

**Silly window syndrome:** sending tiny pieces. **Nagle** (sender) and **Clark** (receiver) cure it.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q88; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q62; [December 2023](../../previous-papers/2023.md?id=december-2023) Q61.

### When a TCP partner disappears

The server crashes and starts again. It knows nothing about the old connection.

- **The client sends something:** the server answers with **RST**, and the client learns that the connection is gone.
- **The client only waits:** nothing arrives, so it may wait for ever.

The **keepalive timer** solves the second case: after a long silence TCP sends a small test message. With no answer after several tries, the connection is closed.

**Asked in:** [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q90; [June 2023](../../previous-papers/2023.md?id=june-2023) Q8.

### SCTP

**Stream Control Transmission Protocol** takes good points of both: reliable like TCP, keeps message borders like UDP.

| | UDP | TCP | SCTP |
|---|---|---|---|
| Unit | Message | Bytes | Message (chunks) |
| Reliable | No | Yes | Yes |
| Streams in one connection | | One | Many |
| Several addresses (multihoming) | No | No | Yes |
| Start | None | 3 steps | 4 steps with a cookie, which resists SYN floods |

A loss in one stream does not hold up the others. It is used in telephone signalling.

### DHCP step by step, and booting

```mermaid
sequenceDiagram
  New PC->>Everyone: DISCOVER (from 0.0.0.0)
  DHCP server->>New PC: OFFER 192.168.1.20
  New PC->>Everyone: REQUEST that one
  DHCP server->>New PC: ACK, yours for 24 hours
```

Remember **DORA**. A computer with no address yet writes **0.0.0.0** ("this host"). **255.255.255.255** means everyone on this network. Older helpers: **RARP** (MAC to IP) and **BOOTP** (fixed list).

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q30.

### DNS

Names are a tree: root → .com → example → www.

```mermaid
sequenceDiagram
  You->>Local DNS: www.example.com?
  Local DNS->>Root: ask
  Root->>Local DNS: ask .com
  Local DNS->>.com server: ask
  .com server->>Local DNS: ask example.com
  Local DNS->>example.com server: ask
  example.com server->>Local DNS: 93.184.x.x
  Local DNS->>You: the address
```

**Recursive:** "find it for me". **Iterative:** "tell me whom to ask next". Records: **A** (name to IPv4), **AAAA** (IPv6), **MX** (mail), **CNAME** (other name), **PTR** (address to name). DNS mostly uses UDP port 53.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q56.

### WWW: URL and HTTP

**URL parts:** https://www.example.com:443/shop/item?id=5#price: protocol, host, port, path, query, fragment.

HTTP is **stateless**: it forgets you after each request, so cookies help. **Methods:** GET, POST, PUT, DELETE. **Codes:** 200 OK, 301 moved, 404 not found, 500 server error. **Persistent** connections (HTTP/1.1) reuse one TCP connection for many files.

**Worked example.** A page with 10 pictures and a round trip of 100 ms, ignoring sending time. Without reuse: 11 files × 2 round trips = 2.2 s. With one reused connection: 1 + 11 = 12 round trips = 1.2 s.

### E-mail, TELNET and FTP

```mermaid
flowchart LR
  A[Asha's app] -->|SMTP| B[Her mail server] -->|SMTP| C[Ravi's mail server] -->|POP3 or IMAP| D[Ravi's app]
```

**MIME** lets text-only mail carry pictures and Hindi.

| | POP3 | IMAP |
|---|---|---|
| Mail stays on the server | Usually not | Yes |
| Folders, many devices | No | Yes |

**TELNET** (port 23) logs in to a far computer but sends everything openly. Use **SSH** (22). **FTP** uses two connections: 21 for commands and 20 for data (active mode). It also sends passwords openly; SFTP is safe.

**Asked in:** [December 2024](../../previous-papers/2024.md?id=december-2024) Q23.

### SMTP reply codes, and a DNS question in order

```mermaid
flowchart TD
  N0["Browser cache"] --> N1
  N1["Local DNS server"] --> N2
  N2["Root server"] --> N3
  N3["TLD server: .com"] --> N4
  N4["Authoritative server"] --> N5
  N5["IP address"]
```

| First digit | Means | Example |
|---|---|---|
| 2 | Success | 220 ready, 250 done, 221 closing, 214 help |
| 3 | Go on | 354 send the text |
| 4 | Problem now, try later | 421 not available, 450 mailbox busy |
| 5 | Permanent failure | 550 no such mailbox, 554 transaction failed |

**DNS order:** your local server looks in its memory → root server → TLD server (.com) → the server that owns the name.

**If a TCP server crashes and restarts,** it has forgotten the connection. When old data arrives it answers with **RST** (reset).

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q89; [June 2025](../../previous-papers/2025.md?id=june-2025) Q55; [June 2026](../../previous-papers/2026.md?id=june-2026) Q124.

### DHCP, mail access, sockets and names

**DHCP, new address:** Discover → Offer → Request → Acknowledge (DORA). **Renewal:** at half of the lease time the client sends a Request; the server acknowledges.

**POP3** has a delete mode and a keep mode. **IMAP** leaves mail on the server with folders. **MIME** lets mail carry pictures and sound. **SMTP** pushes mail.

| Socket call | Does |
|---|---|
| SOCKET | Makes an end point |
| BIND | Gives it an address |
| LISTEN | Ready for callers, sets the queue length |
| ACCEPT | Waits until a caller arrives |
| CONNECT | Calls the server |

**ICANN:** Internet Corporation for Assigned Names and Numbers.

**MAC address:** if the first byte is odd, it is a **group** (multicast) address. Example: 4B:… : B = 1011, last bit 1: group. FF:FF:FF:FF:FF:FF is broadcast.

**UDP header in hex:** source port, destination port, length, checksum: 4 hex digits each. Example: 0035…: port 53.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q57; [November 2020](../../previous-papers/2020.md?id=november-2020) Q59; [November 2021](../../previous-papers/2021.md?id=november-2021) Q96; [September 2022](../../previous-papers/2022.md?id=september-2022) Q51, Q83; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q33; [December 2023](../../previous-papers/2023.md?id=december-2023) Q84; [December 2024](../../previous-papers/2024.md?id=december-2024) Q88; [June 2025](../../previous-papers/2025.md?id=june-2025) Q15.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### IPv4 addresses

**Start here.** An IP address is like a phone number with an area code. The first part names the *network*, the rest the *host*. The mask says where the cut is.

| Class | First byte | Default mask | Hosts per network |
|---|---|---|---|
| A | 0–127 (usable 1–126) | /8 | 2²⁴ − 2 |
| B | 128–191 | /16 | 65,534 |
| C | 192–223 | /24 | 254 |
| D | 224–239 | Multicast | – |
| E | 240–255 | Reserved | – |

**Special:** 127.x.x.x loopback; 0.0.0.0 "this host"; 255.255.255.255 local broadcast; 169.254.x.x automatic. **Private:** 10/8, 172.16/12, 192.168/16.

**Classless (CIDR)** allows any cut. /n leaves 2^(32 − n) addresses, 2 of them not for hosts.

**Worked example: 192.168.10.75/27**

1. Block size 2⁵ = 32. The blocks start at 0, 32, **64**, 96.
2. Network **192.168.10.64**, broadcast **.95**, hosts **.65 to .94** (30).
3. Mask 255.255.255.**224**.

**Subnetting.** 200.1.1.0/24 into 6 equal subnets: 3 bits, 8 subnets of /27, 30 hosts each.

**Supernetting.** 200.1.4.0/24 to 200.1.7.0/24 join to **200.1.4.0/22**. The number of blocks must be a power of 2, and the first must be divisible by it.

**Longest prefix match.** If a router has 10.0.0.0/8 and 10.1.0.0/16, then 10.1.2.3 follows the **/16**.

**NAT** lets many private hosts share one public address, using port numbers.

### IPv4 datagram

| Field | Bits | Note |
|---|---|---|
| Version, HLEN | 4, 4 | HLEN in 4-byte words: 5 to 15, so 20 to 60 bytes |
| Service type | 8 | Priority |
| Total length | 16 | At most 65,535 bytes |
| Identification, flags, offset | 16, 3, 13 | Fragmentation |
| **TTL** | 8 | Minus 1 at each router; 0 = dropped |
| Protocol | 8 | 1 ICMP, **6 TCP**, **17 UDP** |
| Header checksum | 16 | Header **only**; new at each router |
| Source, destination | 32, 32 | – |

#### Fragmentation

**Worked example.** 4,000-byte datagram (20 header + 3,980 data), MTU 1,500. Data per fragment ≤ 1,480, which is divisible by 8.

| Fragment | Data | Offset (÷ 8) | MF | Total length |
|---|---|---|---|---|
| 1 | 0–1479 | 0 | 1 | 1,500 |
| 2 | 1480–2959 | 185 | 1 | 1,500 |
| 3 | 2960–3979 | 370 | **0** | **1,040** |

Only the **destination** puts them together. The DF flag forbids fragmentation.

### IPv6

| | IPv4 | IPv6 |
|---|---|---|
| Address | 32 bits | **128 bits** |
| Header | 20 to 60 bytes | **40 fixed**, plus extension headers |
| Checksum | Yes | **No** |
| Fragments made by | Routers and source | **Source only** |
| Broadcast | Yes | No: multicast, anycast |
| Set-up | DHCP or by hand | Can configure itself |

2001:0db8:0000:0000:0000:0000:0000:0001 = **2001:db8::1**. `::` may appear only once. Moving over: dual stack, tunnelling, translation.

### Helpers and delivery

| Protocol | Job |
|---|---|
| **ARP** | IP → MAC. Request is **broadcast**, reply is unicast |
| RARP, BOOTP | MAC → IP (old) |
| **DHCP** | Gives IP, mask, router, DNS: Discover, Offer, Request, Acknowledge |
| ICMP | Error reports; ping, traceroute |
| IGMP | Multicast groups |

**Direct delivery:** the destination is on the same network, so ask ARP for *its* MAC. **Indirect:** ask for the *router's* MAC.

### UDP and TCP

| | UDP | TCP | SCTP |
|---|---|---|---|
| Connection | No | Yes | Yes (*association*) |
| Reliable, ordered | No | Yes | Yes, ordered inside each stream |
| Unit | Message | **Byte stream** | Message |
| Header | **8 bytes** | 20 to 60 | 12 + chunks |
| Special | Fast | Flow and congestion control | **Multistreaming, multihoming** |
| Used by | DNS, video calls, DHCP | Web, mail, files | Phone signalling |

#### TCP connection

```mermaid
sequenceDiagram
  participant C as Client
  participant S as Server
  C->>S: SYN, seq = 100
  S->>C: SYN + ACK, seq = 300, ack = 101
  C->>S: ACK, ack = 301
  Note over C,S: data
  C->>S: FIN
  S->>C: ACK
  S->>C: FIN
  C->>S: ACK, then TIME-WAIT of 2 MSL
```

SYN and FIN each use one sequence number. SCTP uses **four** messages with a *cookie*, which stops SYN flooding.

The **acknowledgement number** is the *next* byte expected. A segment with seq 1001 and 500 bytes brings ack **1501**.

**Flow control:** the receiver advertises its free buffer, *rwnd*. The sender may have at most **min(rwnd, cwnd)** bytes on the way. *Silly window syndrome:* tiny segments; cured by Nagle at the sender and Clark at the receiver.

**Error control:** checksum, acknowledgement, timer. **Three duplicate acknowledgements** cause a *fast retransmit*.

#### Congestion control

**Start here.** Flow control protects the *receiver*. Congestion control protects the *network*.

| Phase | cwnd |
|---|---|
| Slow start | Doubles each round trip until *ssthresh* |
| Congestion avoidance | + 1 MSS each round trip |
| Timeout | ssthresh = cwnd/2, cwnd = 1, slow start |
| 3 duplicate ACKs (Reno) | ssthresh = cwnd/2, cwnd = ssthresh, avoidance |

**Worked example.** ssthresh = 8: cwnd is 1, 2, 4, 8, 9, 10, 11, 12. A timeout at 12 sets ssthresh = **6**. Next: 1, 2, 4, 6, 7, 8.

**Tahoe** goes to 1 in both cases.

**Traffic shaping.** *Leaky bucket:* constant output. *Token bucket:* saves tokens, so it allows bursts. Longest burst S = C/(M − r), with bucket C, highest rate M and token rate r. For C = 1 MB, M = 25 MB/s and r = 5 MB/s: 1/20 s = **50 ms**.

**Timer (Jacobson):** RTO = smoothed RTT + 4 × deviation. **Karn:** ignore the RTT of repeated segments.

### URL and HTTP

`https://www.example.com:443/docs/page?id=5#top`

| Part | Example |
|---|---|
| Scheme | https |
| Host | www.example.com |
| Port | 443 |
| Path, query, fragment | /docs/page, id=5, top |

The fragment stays in the browser; it is not sent to the server.

**HTTP** is stateless; cookies add memory.

| Codes | Meaning |
|---|---|
| 2xx | Success (200) |
| 3xx | Redirect (301 permanent, 304 not modified) |
| 4xx | Client error (401 not authenticated, 403 forbidden, 404 not found) |
| 5xx | Server error (500) |

**Non-persistent:** 2 round trips per object. **Persistent** (HTTP/1.1 default): one connection for many objects. HTTP/2 multiplexes on one TCP connection; HTTP/3 runs on QUIC over UDP.

### DNS

**Start here.** You remember names; machines use numbers. DNS is the phone book, split over many servers.

```mermaid
sequenceDiagram
  participant H as Your computer
  participant L as Local server
  participant R as Root
  participant T as .com server
  participant A as example.com server
  H->>L: www.example.com?
  L->>R: ?
  R->>L: ask .com
  L->>T: ?
  T->>L: ask example.com
  L->>A: ?
  A->>L: 93.0.0.1 (sample)
  L->>H: 93.0.0.1
```

Your request to the local server is **recursive** ("give me the final answer"). The local server's requests are **iterative**. Answers are kept in a cache for their TTL.

| Record | Gives |
|---|---|
| A, AAAA | IPv4, IPv6 address |
| CNAME | Alias |
| **MX** | Mail server |
| NS | Name server |
| PTR | Name for an address |

DNS uses UDP port 53, and TCP for zone transfers and long answers.

### E-mail

```mermaid
flowchart LR
  U1[Sender's program] -->|SMTP| M1[Sender's mail server]
  M1 -->|SMTP| M2[Receiver's mail server]
  M2 -->|POP3 or IMAP| U2[Receiver's program]
```

**SMTP pushes; POP3 and IMAP pull.** UA is the user agent, MTA the transfer agent.

| | POP3 | IMAP |
|---|---|---|
| Mail stays | Usually downloaded and deleted | On the server |
| Folders, several devices | No | Yes |
| Port | 110 (995 secure) | 143 (993 secure) |

**MIME** lets text-only mail carry pictures and other scripts. *Base64* turns 3 bytes into 4 characters, so files grow by a third.

### TELNET, FTP and ports

- **TELNET** (23): remote login in plain text. **SSH** (22) replaces it.
- **FTP** uses **two** connections: control on **21** (stays open), data on **20** in active mode (one for each file). In *passive* mode the client opens the data connection too, which helps with firewalls. TFTP (UDP 69) is a tiny version.

| Port | Service | Port | Service |
|---|---|---|---|
| 20, 21 | FTP | 80 | HTTP |
| 22 | SSH | 110 | POP3 |
| 23 | TELNET | 143 | IMAP |
| 25 | SMTP | 161 | SNMP |
| 53 | DNS | 443 | HTTPS |
| 67, 68 | DHCP | 3306 | MySQL |

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. How many usable hosts has a /29?
2. HLEN = 8 and total length = 1,000. How many data bytes are there?
3. A fragment has offset 100, HLEN 5 and total length 420. What is the number of its last byte?
4. cwnd = 20 when a timeout comes. What is the new ssthresh?
5. Which protocol moves mail between two mail servers?

<details>
<summary>Show answers</summary>

1. **6**.
2. **968**. 1000 − 32.
3. **1199**. It starts at 800 and has 400 bytes.
4. **10**.
5. **SMTP**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Subnet mask.* A class B network must be cut into at least 50 subnets, each as large as possible. Which mask fits?

- (A) 255.255.254.0
- (B) 255.255.248.0
- (C) 255.255.240.0
- (D) 255.255.252.0

<details><summary>Show answer</summary>

**(D)** 255.255.252.0

50 subnets need 6 bits, because 2⁵ = 32 is too few and 2⁶ = 64 is enough. 16 + 6 = 22 one-bits, and the third byte is 11111100 = 252.

</details>

**Q2.** *Hosts in a block.* How many usable host addresses are in 172.20.96.0/21?

- (A) 4094
- (B) 2048
- (C) 2046
- (D) 1022

<details><summary>Show answer</summary>

**(C)** 2046

32 − 21 = 11 host bits. 2¹¹ = 2048, minus the network and broadcast addresses.

</details>

**Q3.** *Longest prefix.* A router has the lines 192.168.0.0/16 → P, 192.168.32.0/19 → Q, 192.168.48.0/20 → R and default → S. Where does a packet for 192.168.50.7 go?

- (A) Q
- (B) P
- (C) S
- (D) R

<details><summary>Show answer</summary>

**(D)** R

P, Q and R all match. The router takes the longest mask, /20, which covers 192.168.48.0 to 192.168.63.255.

</details>

**Q4.** *Protocol and transport.* Match each protocol with its usual transport and port.

| | List I | | List II |
|---|---|---|---|
| **A** | DNS query | **I** | TCP 25 |
| **B** | HTTPS | **II** | UDP 53 |
| **C** | SMTP | **III** | UDP 69 |
| **D** | TFTP | **IV** | TCP 443 |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-II, B-IV, C-I, D-III
- (C) A-IV, B-III, C-I, D-II
- (D) A-IV, B-I, C-II, D-III

<details><summary>Show answer</summary>

**(B)** A-II, B-IV, C-I, D-III

Short questions such as DNS queries go over UDP. Mail and web need a reliable stream, so they use TCP.

</details>

**Q5.** *Fields that change.* Which IPv4 header fields can change at an ordinary router (no address translation)?

- **A.** Time to live
- **B.** Header checksum
- **C.** Destination address
- **D.** Fragment offset

Options:

- (A) B and D only
- (B) All of them
- (C) A, B and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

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

- **A.** Client sends ACK
- **B.** Data is sent
- **C.** Server sends SYN + ACK
- **D.** Client sends SYN

Options:

- (A) D, C, A, B
- (B) C, D, A, B
- (C) C, A, D, B
- (D) A, D, C, B

<details><summary>Show answer</summary>

**(A)** D, C, A, B

Three messages set up the connection. Only then does normal data flow.

</details>

**Q8.** *Fragment offset.* A datagram carries 3000 bytes of data. The next link has an MTU of 1020 bytes and headers are 20 bytes. What is the offset field of the third fragment?

- (A) 250
- (B) 2000
- (C) 375
- (D) 125

<details><summary>Show answer</summary>

**(A)** 250

Each fragment can carry 1000 bytes, which divides by 8. The third one starts at byte 2000, and the field counts in units of 8: 2000/8 = 250.

</details>

**Q9.** *SCTP.* SCTP resists SYN-flood style attacks mainly through

- (A) A four-way handshake with a cookie
- (B) Checksums on every chunk
- (C) Several streams in one association
- (D) A three-way handshake with a longer time-out

<details><summary>Show answer</summary>

**(A)** The server keeps no state until the client returns the cookie. Several streams solve a different problem, head-of-line blocking.

</details>

**Q10.** *Reverse DNS.* Which DNS record maps an IP address to a name?

- (A) PTR
- (B) CNAME
- (C) A
- (D) MX

<details><summary>Show answer</summary>

**(A)** A maps a name to an IPv4 address, MX gives the mail server and CNAME gives an alias.

</details>

**Q11.** *Direct and indirect delivery.* Host H sends a packet through router R to host K on another network, without NAT. In the frame leaving H, the destination addresses are

- (A) MAC of R and IP of R
- (B) MAC of R and IP of K
- (C) MAC of K and IP of R
- (D) MAC of K and IP of K

<details><summary>Show answer</summary>

**(B)** In indirect delivery the frame goes to the next hop, while the IP packet stays addressed to the final host.

</details>

## Past papers

55 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 124, 125, 130 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 115, 134 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 15, 55 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 23, 88 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 19, 32, 56, 58, 68, 69, 80 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 34, 61, 84 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 8, 55, 96, 97, 98, 99, 100 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 33, 61, 62, 90, 91, 92, 93, 94, 95 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 33, 62, 63 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 46, 48, 51, 83 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 95, 96 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 59 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 53, 57 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 82, 84, 85, 88 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 62, 87, 88, 89 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q27: Largest data the application can pass to TCP.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q28: Address size in Gigabit Ethernet.
- Q30: Address used by a host while booting.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q43: Binary IPv4 address to dotted decimal.
