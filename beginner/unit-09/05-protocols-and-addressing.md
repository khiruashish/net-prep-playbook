# Protocols and addressing

[Back to Unit 9 lessons](../unit-09.md) · [Detailed notes for this unit](../../paper-2/09-data-communication-networks.md)

*The rules and addresses: IPv4, IPv6, subnetting, TCP, UDP, DNS, HTTP, email*

**In this lesson:** the basics; The IPv4 header; Subnetting, worked; Fragmentation, worked; IPv6; ARP, ICMP and delivery; UDP and TCP segments; TCP flow, error and congestion control; SCTP; WWW: URL and HTTP; DNS; E-mail, TELNET and FTP.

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

## Fragmentation, worked

A packet of 4000 bytes (20 header + 3980 data) must cross a link that allows 1500.

| Piece | Data | Offset (÷ 8) | More pieces? |
|---|---|---|---|
| 1 | 1480 | 0 | Yes |
| 2 | 1480 | 185 | Yes |
| 3 | 1020 | 370 | No |

The data of each piece except the last must be a multiple of 8. In IPv4 only the final receiver joins them.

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

## TCP flow, error and congestion control

**Flow control:** the receiver tells how much room it has (**window**). **Error control:** checksum, acknowledgements, timers; three repeated ACKs mean a loss (**fast retransmit**).

**Congestion, worked.** Threshold 8, start 1:

| Round | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Window | 1 | 2 | 4 | 8 | 9 | 10 |

Doubling up to 8, then +1. **If a timer ends** at window 10: threshold = 5 and the window goes back to 1. **If three repeated ACKs come** (Reno): threshold = 5 and it continues from 5.

**Silly window syndrome:** sending tiny pieces. **Nagle** (sender) and **Clark** (receiver) cure it.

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

---

[Previous: Functions of the layers](../unit-09/04-functions-of-the-layers.md) · [Next: Network security](../unit-09/06-network-security.md)
