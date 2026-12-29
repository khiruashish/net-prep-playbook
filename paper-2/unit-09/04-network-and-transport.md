# Network and transport layers

[Back to Unit 9](../09-data-communication-networks.md)

**Syllabus covered:** IPv4 structure and addresses; classful and classless addressing; datagram, fragmentation and checksum; IPv6; ARP; direct and indirect delivery; routing algorithms; TCP, UDP and SCTP; flow, error and congestion control.

## IPv4 addresses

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

## IPv4 datagram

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

### Fragmentation

**Worked example.** 4,000-byte datagram (20 header + 3,980 data), MTU 1,500. Data per fragment ≤ 1,480, which is divisible by 8.

| Fragment | Data | Offset (÷ 8) | MF | Total length |
|---|---|---|---|---|
| 1 | 0–1479 | 0 | 1 | 1,500 |
| 2 | 1480–2959 | 185 | 1 | 1,500 |
| 3 | 2960–3979 | 370 | **0** | **1,040** |

Only the **destination** puts them together. The DF flag forbids fragmentation.

## IPv6

| | IPv4 | IPv6 |
|---|---|---|
| Address | 32 bits | **128 bits** |
| Header | 20 to 60 bytes | **40 fixed**, plus extension headers |
| Checksum | Yes | **No** |
| Fragments made by | Routers and source | **Source only** |
| Broadcast | Yes | No: multicast, anycast |
| Set-up | DHCP or by hand | Can configure itself |

2001:0db8:0000:0000:0000:0000:0000:0001 = **2001:db8::1**. `::` may appear only once. Moving over: dual stack, tunnelling, translation.

## Helpers and delivery

| Protocol | Job |
|---|---|
| **ARP** | IP → MAC. Request is **broadcast**, reply is unicast |
| RARP, BOOTP | MAC → IP (old) |
| **DHCP** | Gives IP, mask, router, DNS: Discover, Offer, Request, Acknowledge |
| ICMP | Error reports; ping, traceroute |
| IGMP | Multicast groups |

**Direct delivery:** the destination is on the same network, so ask ARP for *its* MAC. **Indirect:** ask for the *router's* MAC.

## Routing

| | Distance vector | Link state |
|---|---|---|
| Tells | Its **neighbours** its whole table | **Everyone** about its own links |
| Algorithm | Bellman-Ford | Dijkstra |
| Problem | **Count to infinity**, slow | More memory and work |
| Protocol | RIP (hops, 15 at most; 16 = infinity) | OSPF |

**Distance vector step.** X's neighbours: B at cost 2 and C at cost 5. To D, B says 6 and C says 2. X chooses min(2 + 6, 5 + 2) = **7 through C**.

**Cures for count to infinity:** split horizon, poison reverse, triggered updates, hold-down.

**Path vector:** BGP between *autonomous systems*; it carries the list of systems, so loops are seen. Inside a system: RIP, OSPF.

## UDP and TCP

| | UDP | TCP | SCTP |
|---|---|---|---|
| Connection | No | Yes | Yes (*association*) |
| Reliable, ordered | No | Yes | Yes, ordered inside each stream |
| Unit | Message | **Byte stream** | Message |
| Header | **8 bytes** | 20 to 60 | 12 + chunks |
| Special | Fast | Flow and congestion control | **Multistreaming, multihoming** |
| Used by | DNS, video calls, DHCP | Web, mail, files | Phone signalling |

### TCP connection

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

### Congestion control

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

## Check yourself

1. How many usable hosts has a /29?
2. HLEN = 8 and total length = 1,000. How many data bytes are there?
3. A fragment has offset 100, HLEN 5 and total length 420. What is the number of its last byte?
4. cwnd = 20 when a timeout comes. What is the new ssthresh?

<details>
<summary>Show answers</summary>

1. **6**.
2. **968**. 1000 − 32.
3. **1199**. It starts at 800 and has 400 bytes.
4. **10**.

</details>
