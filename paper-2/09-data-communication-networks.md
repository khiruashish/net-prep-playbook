# Unit 9: Data Communication and Computer Networks

[Paper 2](README.md)

## Topics

| Topic | Practice questions | Asked in past papers |
|---|---|---|
| [1. Data communication](unit-09/01-data-communication.md) | 4 | 18 |
| [2. Networks and topologies](unit-09/02-networks-and-topologies.md) | 5 | 6 |
| [3. Network models](unit-09/03-network-models.md) | 8 | 28 |
| [4. Functions of the layers](unit-09/04-functions-of-the-layers.md) | 9 | 42 |
| [5. Protocols and addressing](unit-09/05-protocols-and-addressing.md) | 11 | 59 |
| [6. Network security](unit-09/06-network-security.md) | 9 | 28 |
| [7. Mobile technology](unit-09/07-mobile-technology.md) | 6 | 10 |
| [8. Cloud and Internet of Things](unit-09/08-cloud-and-internet-of-things.md) | 6 | 7 |

The last column counts questions in 19 papers, December 2016 to June 2026.

## Revision notes

The whole unit in short form. Use it after 1 day, 7 days and 30 days.

### Syllabus checklist

- [ ] Data communication: components, analog and digital signals, bandwidth, noise, bit rate, baud, multiplexing, switching, media, encoding
- [ ] Computer networks: topologies, LAN, MAN, WAN, wireless, internet
- [ ] Network models: OSI and TCP/IP
- [ ] Layer functions: framing, error detection, flow control, medium access, IPv4 and IPv6, routing, TCP, UDP, SCTP, congestion control, QoS
- [ ] World Wide Web: URL, DNS, e-mail, FTP, HTTP, search engines
- [ ] Network security: malware, cryptography, digital signature, VPN, firewall
- [ ] Mobile technology: GSM, CDMA, GPRS, WAP, SMS, mobile IP, ad hoc networks
- [ ] Cloud computing and IoT: service models, virtualisation, IoT architecture
- [ ] Further topics named in the official syllabus (section 2.11)

Compared with the official UGC NET syllabus PDF (code 87) on 26 December 2026.

### Concept notes

#### Signals and capacity

**Components:** message, sender, receiver, medium, protocol. **Modes:** simplex (one way), half duplex (one at a time), full duplex (both).

**Bit rate** = bits per second. **Baud rate** = signal changes per second. Bit rate = baud × log₂(levels).

**Impairments:** attenuation (loss of strength; amplifier), distortion (change of shape), noise (thermal, crosstalk, impulse).

| Conversion | Methods |
|---|---|
| Digital data, digital signal | NRZ, Manchester, differential Manchester, AMI |
| Analog data, digital signal | PCM (sample, quantise, encode), delta modulation |
| Digital data, analog signal | ASK, FSK, PSK, QAM |
| Analog data, analog signal | AM, FM, PM |

**Manchester:** a transition in the middle of each bit gives self-clocking; the baud rate is twice the bit rate. Used in classic 10 Mbps Ethernet.

**Multiplexing:** FDM (analog, guard bands), WDM (light), TDM (synchronous or statistical), CDM (codes).

**Switching**

| Circuit | Datagram packet | Virtual circuit |
|---|---|---|
| Dedicated path | Each packet independent | Path set first, shared |
| Fixed bandwidth, no reordering | May arrive out of order | In order |
| Telephone | IP | ATM, Frame Relay, MPLS |

**Media:** twisted pair (RJ-45), coaxial, optical fibre (total internal reflection; single-mode for long distance, multimode for short), radio, microwave, infrared.

#### Topologies and devices

Mesh of n nodes: **n(n − 1)/2** links and n − 1 ports each. Star: n links. Bus, ring, tree, hybrid.

| Device | Layer | Separates collision domains? | Broadcast domains? |
|---|---|---|---|
| Hub, repeater | 1 | No | No |
| Bridge, switch | 2 | Yes | No |
| Router | 3 | Yes | Yes |
| Gateway | up to 7 | Converts protocols | |

#### Models

| OSI layer | Unit | Main job | Example |
|---|---|---|---|
| 7 Application | Data | Services to the user | HTTP, SMTP, DNS |
| 6 Presentation | Data | Format, encryption, compression | JPEG, TLS (often placed here) |
| 5 Session | Data | Dialogue, synchronisation | RPC, NetBIOS |
| 4 Transport | Segment | **Process to process**, reliability | TCP, UDP |
| 3 Network | Packet | **Host to host**, routing, logical address | IP, ICMP |
| 2 Data link | Frame | **Hop to hop**, physical address, error control | Ethernet, PPP |
| 1 Physical | Bit | Signals, media | RS-232 |

TCP/IP: application, transport, internet, network access (sometimes shown as five layers).

**Addresses:** physical (MAC, 48 bits), logical (IP), port (16 bits), application-specific (e-mail).

#### Data link layer

**Framing:** byte stuffing, **bit stuffing** (HDLC flag 01111110: add 0 after five 1s).

**Error detection:** parity, checksum, **CRC** (append r zeros, divide by the generator of degree r with XOR, send the remainder). CRC detects all burst errors of length ≤ r.

**Flow control (sliding window, sequence number of k bits)**

| Protocol | Sender window | Receiver window | Efficiency |
|---|---|---|---|
| Stop-and-wait | 1 | 1 | 1/(1 + 2a) |
| Go-back-N | 2ᵏ − 1 | 1 | min(1, N/(1 + 2a)) |
| Selective repeat | 2ᵏ⁻¹ | 2ᵏ⁻¹ | min(1, N/(1 + 2a)) |

a = propagation time/transmission time.

**Medium access**

| Protocol | Maximum throughput |
|---|---|
| Pure ALOHA, S = Ge^(−2G) | 18.4% at G = ½ |
| Slotted ALOHA, S = Ge^(−G) | 36.8% at G = 1 |
| CSMA/CD | Ethernet: frame time must be ≥ 2 × propagation time |
| CSMA/CA | Wi-Fi: avoids collisions; RTS/CTS |

**Ethernet (802.3):** minimum frame 64 bytes, maximum payload 1500. **802.11** Wi-Fi, **802.15.1** Bluetooth, **802.16** WiMAX, **802.5** token ring.

**Binary exponential backoff:** after collision n choose from 0 to 2ⁿ − 1 (n capped at 10); give up after 16.

#### Network layer

**IPv4 classes**

| Class | First octet | Default mask |
|---|---|---|
| A | 1-126 | /8 |
| B | 128-191 | /16 |
| C | 192-223 | /24 |
| D | 224-239 | Multicast |
| E | 240-255 | Reserved |

127 is loopback. **Private:** 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16.

**CIDR /n:** 2^(32−n) addresses, normally 2^(32−n) − 2 usable hosts. Routers use the **longest prefix match**.

| | IPv4 | IPv6 |
|---|---|---|
| Address | 32 bits | 128 bits |
| Header | 20-60 bytes | Fixed 40 bytes |
| Checksum in header | Yes | No |
| Fragmentation | Routers and sender | Sender only |
| Broadcast | Yes | No (multicast, anycast) |

**Fragmentation:** offset is in units of **8 bytes**. MF = 1 except in the last fragment. Reassembled only at the destination.

**Helpers:** ARP (IP to MAC), DHCP (gives an IP), ICMP (errors, ping), NAT (private to public), IGMP (groups).

**Routing**

| Distance vector | Link state |
|---|---|
| Bellman-Ford | Dijkstra |
| Shares its table with neighbours | Floods link states to all |
| Slow convergence, **count to infinity** (split horizon, poison reverse) | Fast, more memory |
| RIP (max 15 hops) | OSPF |

**BGP** is a path-vector protocol between autonomous systems.

**Traffic shaping:** *leaky bucket* gives constant output; *token bucket* permits bursts. QoS: IntServ (RSVP), DiffServ.

#### Transport layer

| TCP | UDP |
|---|---|
| Connection-oriented, reliable, ordered byte stream | Connectionless, no guarantee |
| Header 20-60 bytes | Header 8 bytes |
| Flow and congestion control | None |
| Web, mail, file transfer | DNS queries, VoIP, streaming |

**Three-way handshake:** SYN, SYN + ACK, ACK. Closing normally uses four segments. **SCTP:** multi-streaming, multi-homing.

**TCP congestion control**

- **Slow start:** the window doubles every RTT until ssthresh.
- **Congestion avoidance:** +1 MSS every RTT.
- **Timeout:** ssthresh = window/2, window = 1.
- **3 duplicate ACKs:** Reno: ssthresh = window/2, window = ssthresh (fast recovery). Tahoe goes to 1.

The sender's limit is min(congestion window, receiver window). **Silly window:** Nagle (sender), Clark (receiver).

**Ports:** FTP 20/21, SSH 22, Telnet 23, SMTP 25, DNS 53, DHCP 67/68, TFTP 69, HTTP 80, POP3 110, IMAP 143, SNMP 161, HTTPS 443.

#### Application layer

- **DNS:** recursive or iterative; records A, AAAA, MX, CNAME, NS. Mainly UDP 53; TCP for large answers and zone transfers.
- **HTTP** is stateless. 1.1 has persistent connections; 2 multiplexes on TCP; 3 runs on QUIC (UDP). Codes: 200 OK, 301 moved, 404 not found, 500 server error.
- **FTP** uses two connections: control (21) and data (20 in active mode).

#### Security

**CIA:** confidentiality, integrity, availability. **Passive attack:** eavesdropping, traffic analysis. **Active:** masquerade, replay, modification, denial of service.

| Symmetric | Asymmetric |
|---|---|
| Same key | Public and private keys |
| Fast; key distribution problem | Slow; easier distribution |
| DES (56-bit key, 64-bit block), 3DES, AES (128-bit block; 128/192/256 key), RC4 | RSA, ECC, ElGamal; Diffie-Hellman for key exchange |

n users need **n(n − 1)/2** symmetric keys but only 2n asymmetric keys.

**AES rounds:** 10, 12, 14. **DES:** 16 Feistel rounds.

**RSA:** n = pq; φ = (p − 1)(q − 1); choose e coprime to φ; d = e⁻¹ mod φ; C = Mᵉ mod n; M = Cᵈ mod n.

- **For secrecy:** encrypt with the *receiver's public* key.
- **Digital signature:** sign the hash with the *sender's private* key; gives authentication, integrity, non-repudiation.
- **Hash:** MD5 128 bits and SHA-1 160 bits (both broken for collisions), SHA-256.
- **MAC/HMAC:** integrity and authentication with a shared key; no non-repudiation.
- Diffie-Hellman alone is open to **man-in-the-middle**.
- **Kerberos** gives tickets using symmetric keys. **X.509** certificates.
- **Firewall:** packet filter, stateful, proxy. **IPSec:** AH (authentication), ESP (also encryption); transport and tunnel modes. **VPN:** private tunnel over a public network. **PGP:** e-mail security.

#### Mobile technology

| Generation | Feature |
|---|---|
| 1G | Analog voice |
| 2G (GSM) | Digital voice, SMS. 2.5G GPRS, 2.75G EDGE |
| 3G | UMTS/CDMA, mobile data |
| 4G | LTE, all-IP, OFDMA |
| 5G | High speed, very low latency, millimetre wave |

**GSM:** MS (with SIM), BSS (BTS + BSC), NSS (MSC, HLR, VLR, AuC, EIR). Uses FDMA + TDMA, 8 slots. HLR is the permanent database; VLR is for visitors.

**Cells:** frequency reuse; cluster N = i² + ij + j². **Handoff:** *soft* (make before break, CDMA), *hard* (break before make).

**Mobile IP:** home agent, foreign agent, care-of address, tunnelling; *triangular routing*. **MANET:** no fixed infrastructure. Routing: proactive (DSDV), reactive (AODV, DSR). **Hidden terminal** is eased by RTS/CTS.

#### Cloud and IoT

**NIST characteristics:** on-demand self-service, broad network access, resource pooling, rapid elasticity, measured service.

| Service | You manage | Example |
|---|---|---|
| IaaS | OS, runtime, applications | Amazon EC2 |
| PaaS | Applications, data | Google App Engine |
| SaaS | Only use and settings | Gmail |

**Deployment:** public, private, community, hybrid. Also serverless/FaaS, edge and fog computing.

**IoT layers:** perception (sensors), network, application (sometimes middleware). **Protocols:** MQTT (publish-subscribe, on TCP), CoAP (REST-like, on UDP), ZigBee (802.15.4), LoRaWAN, BLE, RFID, 6LoWPAN.

#### Further topics named in the official syllabus

**Performance words:** *bandwidth* is capacity, *throughput* is what is actually delivered, *latency* = transmission + propagation + queuing + processing time, *jitter* is variation in delay.

*Example.* A 2,500-byte message on 1 Gbps over 12,000 km at 2.4 × 10⁸ m/s: propagation 50 ms, transmission 0.02 ms. Propagation dominates for short messages.

**Baseband** sends the digital signal directly and uses the whole channel. **Broadband** modulates it on carriers, so several signals share the medium.

**Line coding rates:** a constellation of L points carries log₂L bits, so 64-QAM carries **6** bits per symbol.

**Error handling:** *ARQ* (detect and resend) or *forward error correction* (Hamming, Reed-Solomon, convolutional). Single-bit and burst errors.

**HDLC:** bit-oriented. Frames: **I** (information), **S** (supervisory: RR, RNR, REJ, SREJ), **U** (unnumbered: set-up). Modes: normal response, asynchronous balanced. PPP is byte-oriented.

**Access methods**

| Group | Methods |
|---|---|
| Random | ALOHA, CSMA, CSMA/CD, CSMA/CA |
| Controlled | **Reservation** (book a slot), **polling** (primary asks each station), **token passing** (hold the token to send) |
| Channelisation | FDMA (frequency), TDMA (time), CDMA (code) |

**CDMA:** stations use *orthogonal* chip codes; the receiver multiplies by the sender's code, adds and divides by the length. *Example:* codes A (1,1,1,1), B (1,−1,1,−1). A sends 1, B sends 0 (−1): channel (0, 2, 0, 2). Decode B: (0 − 2 + 0 − 2)/4 = **−1**, that is 0.

**Backbone:** a bus or star backbone joins LANs. **VLAN (802.1Q):** groups stations logically; each VLAN is a separate **broadcast domain**; a router or layer-3 switch joins VLANs. The tag has a 12-bit ID.

**Spanning tree protocol** (802.1D) removes loops among switches.

**Delivery:** *direct* when source and destination are on the same network (ARP for the destination itself); *indirect* when a router is needed (ARP for the router). The IP addresses stay the same along the path (without NAT), while MAC addresses change at every hop.

**IPv4 checksum** covers the *header only* and is recomputed by each router, because TTL changes. **IPv6 header fields:** version, traffic class, flow label, payload length, next header, hop limit, addresses. Transition: dual stack, tunnelling, translation.

**SCTP:** message-oriented, four-way handshake with a *cookie* (resists SYN flooding), several streams (no head-of-line blocking between streams), multi-homing.

**DNS reverse look-up:** address to name through a PTR record in `in-addr.arpa`. **E-mail:** user agent, transfer agent (SMTP), access agent (POP3, IMAP). **TELNET** gives remote login in *plain text*; use SSH.

**Steganography** hides the *existence* of a message (for example in the low bits of an image); cryptography hides its *meaning*.

**Mobile computing**

- **Middleware** hides differences of devices and networks; a **gateway** links unlike networks (WAP gateway: WAP to HTTP).
- **GSM channel structure:** 200 kHz carriers, 8 time slots. Interfaces: Um (phone to BTS), Abis (BTS to BSC), A (BSC to MSC). **SMS** goes through the SMSC and is limited to 160 seven-bit characters. **GPRS** adds SGSN and GGSN for packets.
- **Satellites:** GEO about 35,786 km, appears fixed, high delay (about 250 ms for one trip up and down), 3 can cover most of the Earth; MEO (GPS, about 20,200 km); LEO (about 500 to 2,000 km), low delay, needs many satellites and handoffs.
- **Geolocation:** GPS (needs 4 satellites for position and clock), cell ID, time of arrival, time difference, angle of arrival, Wi-Fi fingerprint.
- **WLAN:** BSS (one access point), ESS (several), ad hoc (IBSS). **Topologies:** infrastructure, ad hoc, mesh.

**Cluster size example.** i = 2, j = 1: N = 4 + 2 + 1 = **7**. With 490 channels, each cell has **70**.

**Cloud terms:** *virtual server* (a VM), **storage** types: object (S3), block (disk of a VM), file; *database as a service*. **SLA:** agreed uptime, support and penalties. *Example:* 99.9% a month (30 days) allows about 43,200 × 0.001 = **43.2 minutes** of downtime. *Resource management:* scheduling, load balancing, auto-scaling (vertical = bigger machine, horizontal = more machines).

### Comparison to remember

| Flow control | Congestion control |
|---|---|
| Protects the receiver | Protects the network |
| Receiver window | Congestion window |

### Formulas

| Quantity | Formula |
|---|---|
| Nyquist (noiseless) | 2B log₂ L |
| Shannon (noisy) | B log₂(1 + SNR) |
| SNR in dB | 10 log₁₀ SNR |
| Transmission time | frame bits/bandwidth |
| Propagation time | distance/speed |
| Bandwidth-delay product | bandwidth × delay |
| CSMA/CD minimum frame | 2 × propagation time × bandwidth |
| PCM bit rate | 2 f_max × bits per sample |

### Solved examples

**1. Nyquist.** B = 3 kHz, 4 levels: 2 × 3000 × 2 = **12 kbps**.

**2. Shannon.** B = 3000 Hz, SNR 30 dB = 1000: 3000 × log₂1001 ≈ **29.9 kbps**.

**3. Subnet.** 192.168.10.77/27. Block size 32: network **192.168.10.64**, broadcast **.95**, 30 hosts (.65 to .94).

**4. Stop-and-wait.** 1000-bit frame, 1 Mbps, propagation 2 ms. Tt = 1 ms, a = 2, efficiency 1/5 = **20%**.

**5. CRC.** Data 1101011111, generator 10011: append 0000, remainder **0010**. Send 11010111110010.

**6. Fragmentation.** Datagram 4000 bytes (20 header), MTU 1500. Data 3980: 1480, 1480, 1020. Offsets **0, 185, 370**. MF 1, 1, 0.

**7. RSA.** p = 3, q = 11, e = 7: n = 33, φ = 20, d = 3 (21 mod 20 = 1). M = 2: C = 128 mod 33 = **29**. Check: 29³ mod 33 = (−4)³ = −64 mod 33 = 2.

**8. CSMA/CD.** 10 Mbps, one-way delay 25.6 µs: 2 × 25.6 µs × 10⁷ = **512 bits** = 64 bytes.

**9. Diffie-Hellman.** p = 23, g = 5, a = 6, b = 15: A = 5⁶ mod 23 = 8; B = 5¹⁵ mod 23 = 19; key 19⁶ mod 23 = **2**.

**10. Slow start.** Window 1, ssthresh 8: after RTTs 1, 2, 4, 8, 9, 10. The sixth value is **10**.

### Common traps

- 1 Kbps in networks is 1000 bps; 1 KB in memory is usually 1024 bytes.
- Convert dB to a ratio before Shannon.
- Collision domain vs broadcast domain.
- Signing uses the *sender's private* key; secrecy uses the *receiver's public* key.
- HTTP runs on TCP in versions 1 and 2 but on QUIC/UDP in 3.
- Fragment offset is in 8-byte units.

### Memory aids

- OSI down: **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing.
- GBN: 2ᵏ − 1; SR: half of 2ᵏ.

### Quick revision

- Mesh: n(n − 1)/2 links.
- Slotted ALOHA doubles pure ALOHA.
- OSPF: Dijkstra; RIP: Bellman-Ford; BGP: path vector.
- UDP header 8 bytes; TCP 20 or more; IPv6 40.
- AES block 128 bits; DES key 56 bits.
- Timeout: window to 1. Three duplicate ACKs (Reno): to half.
- IaaS, PaaS, SaaS: user manages less and less.

## Unit test

25 original questions on the whole unit. Give yourself 30 minutes. They are not previous-year questions.

**Q1.** A noiseless channel of bandwidth 4 kHz uses 8 signal levels. The maximum bit rate is

- (A) 12 kbps
- (B) 32 kbps
- (C) 64 kbps
- (D) 24 kbps

**Q2.** Which device separates broadcast domains?

- (A) Repeater
- (B) Hub
- (C) Router
- (D) Layer-2 switch

**Q3.** The network address of host 172.16.85.200/20 is

- (A) 172.16.80.0
- (B) 172.16.85.0
- (C) 172.16.64.0
- (D) 172.16.0.0

**Q4.** How many usable host addresses are in a /26 subnet?

- (A) 64
- (B) 62
- (C) 30
- (D) 126

**Q5.** A 2000-bit frame is sent at 1 Mbps over a link with propagation delay 4 ms. The stop-and-wait efficiency is

- (A) 50%
- (B) 33.3%
- (C) 20%
- (D) 25%

**Q6.** With 4-bit sequence numbers, the maximum sender windows for Go-back-N and selective repeat are

- (A) 15 and 15
- (B) 16 and 8
- (C) 15 and 8
- (D) 8 and 15

**Q7.** The maximum throughput of slotted ALOHA is about

- (A) 50%
- (B) 18.4%
- (C) 100%
- (D) 36.8%

**Q8.** Match the protocol with its function.<br>
I. ARP, II. DHCP, III. ICMP, IV. DNS<br>
a. Error and control messages, b. Name to IP address, c. IP to MAC address, d. Automatic IP configuration

- (A) I-c, II-d, III-b, IV-a
- (B) I-d, II-c, III-a, IV-b
- (C) I-b, II-d, III-a, IV-c
- (D) I-c, II-d, III-a, IV-b

**Q9.** Count-to-infinity is a problem of

- (A) Distance vector routing
- (B) Link state routing
- (C) Static routing
- (D) Token bucket shaping

**Q10.** **Assertion (A):** UDP is often preferred for live voice traffic.<br>
**Reason (R):** Retransmission of late voice packets is usually less useful than continuing with low delay.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

**Q11.** **Assertion (A):** Encrypting a message with the receiver's public key proves who sent it.<br>
**Reason (R):** The receiver's public key is available to everyone.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

**Q12.** In RSA with p = 5, q = 11 and e = 3, the private exponent d is

- (A) 37
- (B) 7
- (C) 27
- (D) 13

**Q13.** To make a digital signature, the hash of a message is encrypted with

- (A) The sender's private key
- (B) The sender's public key
- (C) The receiver's private key
- (D) The receiver's public key

**Q14.** A 3000-byte IP datagram with a 20-byte header is sent over a link with MTU 1500. The offset field of the second fragment is

- (A) 1480
- (B) 185
- (C) 1500
- (D) 187

**Q15.** After a timeout, TCP Reno sets its congestion window to

- (A) Zero
- (B) 1 MSS
- (C) The receiver window
- (D) Half of its old value

**Q16.** Arrange OSI layers from bottom to top.<br>
A. Session, B. Network, C. Data link, D. Transport, E. Presentation

- (A) C, B, D, E, A
- (B) B, C, D, A, E
- (C) C, D, B, A, E
- (D) C, B, D, A, E

**Q17.** The size of the block in AES is

- (A) 64 bits
- (B) 56 bits
- (C) 256 bits
- (D) 128 bits

**Q18.** Which is a feature of IPv6 but not of IPv4?

- (A) No checksum in the header
- (B) Unicast addresses
- (C) Use of routers
- (D) A TTL-like field

**Q19.** The number of links in a fully connected mesh of 10 nodes is

- (A) 45
- (B) 100
- (C) 10
- (D) 90

**Q20.** A developer uploads an application and does not manage the operating system or servers. This cloud service is

- (A) PaaS
- (B) On-premises
- (C) IaaS
- (D) SaaS

**Q21.** Which IoT protocol uses a publish-subscribe model through a broker?

- (A) FTP
- (B) HTTP
- (C) CoAP
- (D) MQTT

**Q22.** The GSM database that permanently stores subscriber details is the

- (A) VLR
- (B) HLR
- (C) BTS
- (D) EIR

**Q23.** A bit-stuffed stream (HDLC) for the data 0111111011111 is

- (A) 011111100111110
- (B) 0111111011111
- (C) 011111010111110
- (D) 01111101011111

**Q24.** Which statements are correct?<br>
I. A leaky bucket gives output at a constant rate.<br>
II. A token bucket allows bursts.<br>
III. TCP flow control protects routers from overload.

- (A) I and III only
- (B) I and II only
- (C) II and III only
- (D) I, II and III

**Q25.** A slow start begins with a window of 1 MSS and ssthresh 16. How many RTTs are needed for the window to reach 16?

- (A) 4
- (B) 5
- (C) 15
- (D) 16

### Answer key

<details>
<summary>Show answers</summary>

1. **(D)** 2×4000×3 = 24000. Using 8 instead of log₂8 gives 64 kbps.
2. **(C)** A switch separates only collision domains, and hubs and repeaters separate neither.
3. **(A)** The third octet block size is 16; 85 lies in 80-95. /24 would give 85.0.
4. **(B)** 2⁶-2 = 62; the network and broadcast addresses are excluded.
5. **(C)** Tt = 2 ms, a = 2, 1/(1+4) = 0.2. Ignoring the return trip gives 33.3%.
6. **(C)** 2⁴-1 and 2³. A window of 16 in Go-back-N would confuse old and new frames.
7. **(D)** It is 1/e at G = 1. Pure ALOHA reaches 1/(2e) = 18.4%.
8. **(D)** ARP finds the hardware address, DHCP leases an IP address, ICMP reports errors and DNS resolves names.
9. **(A)** Routers trust neighbours' outdated distances. Link-state routers know the complete topology.
10. **(A)** Low delay matters more than recovery, which explains the choice of UDP.
11. **(D)** Anybody could have used the public key, so it gives secrecy but not sender authentication. R is true.
12. **(C)** φ = 40 and 3×27 = 81 = 1 mod 40. The value 37 is wrong because 111 mod 40 = 31.
13. **(A)** Only the sender has this key, and anyone can verify with the sender's public key.
14. **(B)** The first fragment carries 1480 data bytes; 1480/8 = 185.
15. **(B)** Half is used after three duplicate ACKs. The threshold is halved in both cases.
16. **(D)** Data link 2, network 3, transport 4, session 5, presentation 6.
17. **(D)** The key may be 128, 192 or 256, but the block is always 128. DES has a 64-bit block.
18. **(A)** IPv6 drops the header checksum. Hop limit plays the role of TTL.
19. **(A)** 10×9/2 = 45. The value 90 is the number of ports.
20. **(A)** In IaaS the user manages the OS. In SaaS the user does not deploy an application.
21. **(D)** CoAP is mainly request-response over UDP.
22. **(B)** VLR is temporary for visitors, BTS is the radio station and EIR stores equipment identity.
23. **(C)** A 0 is inserted after each run of five 1s: 011111 0 10 11111 0.
24. **(B)** Flow control protects the receiver; congestion control protects the network.
25. **(A)** 1, 2, 4, 8, 16: four doublings.

</details>
