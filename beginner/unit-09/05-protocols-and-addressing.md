# Protocols and addressing

[Back to Unit 9 lessons](../unit-09.md) · [Detailed notes for this unit](../../paper-2/09-data-communication-networks.md)

*The rules and addresses: IPv4, IPv6, subnetting, TCP, UDP, DNS, HTTP, email*

**In this lesson:** the basics; The IPv4 header; Subnetting, worked; Fragmentation, worked; IPv6; ARP, ICMP and delivery; UDP and TCP segments; TCP flow, error and congestion control; SCTP; WWW: URL and HTTP; DNS; E-mail, TELNET and FTP; DHCP step by step, and booting; Binary addresses and largest sizes; Reading IPv4 header numbers, worked; SMTP reply codes, and a DNS question in order; Longest prefix match; DHCP, mail access, sockets and names; How much of IPv4 has each class?; When a TCP partner disappears.

**Exam weight:** 59 questions in 18 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q62; [December 2019](../../previous-papers/sessions/december-2019.md) Q53; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q32; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q115.

## The IPv4 header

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

## Subnetting, worked

**Worked example.** Divide 200.10.20.0/24 into 4 equal subnets. 4 = 2², so borrow 2 bits: /26. Mask 255.255.255.192. Each has 64 addresses and 62 usable.

| Subnet | Usable | Broadcast |
|---|---|---|
| .0 | .1 to .62 | .63 |
| .64 | .65 to .126 | .127 |
| .128 | .129 to .190 | .191 |
| .192 | .193 to .254 | .255 |

**Worked example.** Which network is 172.16.45.14/20 in? The mask is 255.255.240.0. 45 AND 240 = 32. Network **172.16.32.0**, broadcast 172.16.47.255.

**Supernetting** joins blocks: four /24 blocks starting at a multiple of 4 make one /22. Routers use the **longest matching prefix**.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q87; [November 2021](../../previous-papers/sessions/november-2021.md) Q95; [September 2022](../../previous-papers/sessions/september-2022.md) Q48; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q91, Q93, Q94, Q95.

## Fragmentation, worked

A packet of 4000 bytes (20 header + 3980 data) must cross a link that allows 1500.

| Piece | Data | Offset (÷ 8) | More pieces? |
|---|---|---|---|
| 1 | 1480 | 0 | Yes |
| 2 | 1480 | 185 | Yes |
| 3 | 1020 | 370 | No |

The data of each piece except the last must be a multiple of 8. In IPv4 only the final receiver joins them.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q63; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q61; [June 2023](../../previous-papers/sessions/june-2023.md) Q55.

## IPv6

Its header has a fixed 40 bytes: version, traffic class, flow label, payload length, next header, hop limit and two 128-bit addresses.

| | IPv4 | IPv6 |
|---|---|---|
| Address | 32 bits | 128 bits |
| Header checksum | Yes | No |
| Routers may fragment | Yes | No, only the sender |
| Broadcast | Yes | No; multicast and anycast |

**Shortening:** drop leading zeros, and replace one run of zero groups with ::. Example: 2001:0db8:0000:0000:0000:0000:0000:0001 becomes 2001:db8::1.

**Moving over:** dual stack, tunnelling, translation.

## ARP, ICMP and delivery

**ARP** asks everyone on the LAN, "Who has 192.168.1.5?". The owner answers with its MAC address, which is stored for a while. The question is a broadcast and the answer goes to one.

**Direct delivery:** the receiver is on my network, so send straight to it. **Indirect:** it is not, so send to the **router**: the router's MAC, but the final IP address.

**ICMP** reports problems: destination unreachable, time exceeded, echo (ping). **traceroute** uses growing TTLs to find each router.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q82; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q33; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q134.

## UDP and TCP segments

**UDP header (8 bytes):** source port, destination port, length, checksum.

**TCP header (20 to 60 bytes):** ports, sequence number, acknowledgement number, flags (SYN, ACK, FIN, RST, PSH, URG), window, checksum. Numbers count **bytes**, not segments.

```mermaid
sequenceDiagram
  Client->>Server: SYN, seq = 100
  Server->>Client: SYN + ACK, seq = 300, ack = 101
  Client->>Server: ACK, seq = 101, ack = 301
```

Closing takes four steps: FIN, ACK, FIN, ACK.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q46; [December 2023](../../previous-papers/sessions/december-2023.md) Q34; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q68; [June 2026](../../previous-papers/sessions/june-2026.md) Q130.

## TCP flow, error and congestion control

**Flow control:** the receiver tells how much room it has (**window**). **Error control:** checksum, acknowledgements, timers; three repeated ACKs mean a loss (**fast retransmit**).

**Congestion, worked.** Threshold 8, start 1:

| Round | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Window | 1 | 2 | 4 | 8 | 9 | 10 |

Doubling up to 8, then +1. **If a timer ends** at window 10: threshold = 5 and the window goes back to 1. **If three repeated ACKs come** (Reno): threshold = 5 and it continues from 5.

**Silly window syndrome:** sending tiny pieces. **Nagle** (sender) and **Clark** (receiver) cure it.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q88; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q62; [December 2023](../../previous-papers/sessions/december-2023.md) Q61.

## SCTP

**Stream Control Transmission Protocol** takes good points of both: reliable like TCP, keeps message borders like UDP.

| | UDP | TCP | SCTP |
|---|---|---|---|
| Unit | Message | Bytes | Message (chunks) |
| Reliable | No | Yes | Yes |
| Streams in one connection | | One | Many |
| Several addresses (multihoming) | No | No | Yes |
| Start | None | 3 steps | 4 steps with a cookie, which resists SYN floods |

A loss in one stream does not hold up the others. It is used in telephone signalling.

## WWW: URL and HTTP

**URL parts:** https://www.example.com:443/shop/item?id=5#price: protocol, host, port, path, query, fragment.

HTTP is **stateless**: it forgets you after each request, so cookies help. **Methods:** GET, POST, PUT, DELETE. **Codes:** 200 OK, 301 moved, 404 not found, 500 server error. **Persistent** connections (HTTP/1.1) reuse one TCP connection for many files.

**Worked example.** A page with 10 pictures and a round trip of 100 ms, ignoring sending time. Without reuse: 11 files × 2 round trips = 2.2 s. With one reused connection: 1 + 11 = 12 round trips = 1.2 s.

## DNS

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

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q56.

## E-mail, TELNET and FTP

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

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q23.

## DHCP step by step, and booting

```mermaid
sequenceDiagram
  New PC->>Everyone: DISCOVER (from 0.0.0.0)
  DHCP server->>New PC: OFFER 192.168.1.20
  New PC->>Everyone: REQUEST that one
  DHCP server->>New PC: ACK, yours for 24 hours
```

Remember **DORA**. A computer with no address yet writes **0.0.0.0** ("this host"). **255.255.255.255** means everyone on this network. Older helpers: **RARP** (MAC to IP) and **BOOTP** (fixed list).

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q30.

## Binary addresses and largest sizes

**Worked example.** 11000000 10101000 00000101 00001010 = 192.168.5.10. Turn each group of 8 separately.

**MAC address:** 48 bits in every kind of Ethernet, Gigabit too.

An IP packet holds at most 65,535 bytes. Minus 20 (IP) and 20 (TCP) leaves **65,495** bytes of TCP data in one segment. The application itself may hand TCP any amount; TCP cuts it into segments.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q27; [November 2017](../../previous-papers/november-2017-paper-2.md) Q28; [July 2018](../../previous-papers/july-2018-paper-2.md) Q43.

## Reading IPv4 header numbers, worked

Header begins 45 00 02 58 … 40 06 …

- 4 = IPv4. 5 = header of 5 × 4 = **20 bytes**.
- 0258 in hex = **600** bytes in all, so 580 bytes of data. Efficiency = 580/600 = 96.7%.
- 40 in hex = 64: it may pass at most **64** more routers.
- 06 = **TCP** (17 = UDP, 1 = ICMP, 2 = IGMP).

**MTU:** the largest packet a link carries. If the **DF** ("do not fragment") bit is 1 and the packet is too large, the router drops it and sends an ICMP message.

**What may change on the way?** TTL, checksum (because the TTL changed), fragment fields. The source and destination stay, without NAT.

**Special addresses:** 127.x.x.x is the **loopback**: your own machine. **IGMP** manages multicast groups. ICMP reports to the **sender**, not the receiver. IP itself is **unreliable** and connectionless.

**Class B with mask 255.255.240.0:** 12 host bits, so 4094 hosts.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q85; [June 2023](../../previous-papers/sessions/june-2023.md) Q96, Q97, Q98, Q99, Q100; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q19; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q115; [June 2026](../../previous-papers/sessions/june-2026.md) Q125.

## SMTP reply codes, and a DNS question in order

| First digit | Means | Example |
|---|---|---|
| 2 | Success | 220 ready, 250 done, 221 closing, 214 help |
| 3 | Go on | 354 send the text |
| 4 | Problem now, try later | 421 not available, 450 mailbox busy |
| 5 | Permanent failure | 550 no such mailbox, 554 transaction failed |

**DNS order:** your local server looks in its memory → root server → TLD server (.com) → the server that owns the name.

**If a TCP server crashes and restarts,** it has forgotten the connection. When old data arrives it answers with **RST** (reset).

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q89; [June 2025](../../previous-papers/sessions/june-2025.md) Q55; [June 2026](../../previous-papers/sessions/june-2026.md) Q124.

## Longest prefix match

A router chooses the matching line with the **longest** mask.

**Worked example.** Lines: 10.1.0.0/16 → R1, 10.1.8.0/21 → R2, otherwise R3. Packet to 10.1.9.5: it fits /16, and also /21 (10.1.8.0 to 10.1.15.255). It goes to **R2**.

**Which subnet mask?** = Need 200 subnets from a class B: 8 bits (256): mask 255.255.255.0.

**Two hosts, each with its own mask,** may disagree about being in the same network. Test with **each** mask.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q87; [June 2019](../../previous-papers/sessions/june-2019.md) Q84; [December 2019](../../previous-papers/sessions/december-2019.md) Q53; [November 2021](../../previous-papers/sessions/november-2021.md) Q95; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q62; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q92; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q58, Q69, Q80.

## DHCP, mail access, sockets and names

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

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q57; [November 2020](../../previous-papers/sessions/november-2020.md) Q59; [November 2021](../../previous-papers/sessions/november-2021.md) Q96; [September 2022](../../previous-papers/sessions/september-2022.md) Q51, Q83; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q33; [December 2023](../../previous-papers/sessions/december-2023.md) Q84; [December 2024](../../previous-papers/sessions/december-2024.md) Q88; [June 2025](../../previous-papers/sessions/june-2025.md) Q15.

## How much of IPv4 has each class?

| Class | First bits | Share of all addresses |
|---|---|---|
| A | 0 | 50% |
| B | 10 | 25% |
| C | 110 | 12.5% |
| D | 1110 | 6.25% |
| E | 1111 | 6.25% |

Each further fixed bit halves the share. Class A has few networks, but they are huge.

**Kinds of delivery:** **unicast** (one receiver), **multicast** (a group), **broadcast** (all in the network), **anycast** (the nearest of a group).

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q88.

## When a TCP partner disappears

The server crashes and starts again. It knows nothing about the old connection.

- **The client sends something:** the server answers with **RST**, and the client learns that the connection is gone.
- **The client only waits:** nothing arrives, so it may wait for ever.

The **keepalive timer** solves the second case: after a long silence TCP sends a small test message. With no answer after several tries, the connection is closed.

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q90; [June 2023](../../previous-papers/sessions/june-2023.md) Q8.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q27: Largest data the application can pass to TCP.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q28: Address size in Gigabit Ethernet.
- Q30: Address used by a host while booting.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q43: Binary IPv4 address to dotted decimal.

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/09-protocols-and-addressing.md), in the style of the exam.

---

[Previous: Functions of the layers](../unit-09/04-functions-of-the-layers.md) · [Next: Network security](../unit-09/06-network-security.md)
