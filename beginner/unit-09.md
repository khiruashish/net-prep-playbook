# Unit 9 from zero: Data Communication and Computer Networks

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/09-data-communication-networks.md)

## Data communication

*Sending bits: signals, bandwidth, Nyquist and Shannon, modulation, multiplexing, media, errors*

**Data communication** sends bits from one device to another. It needs a sender, receiver, message, **medium** (wire, glass or air) and **protocol** (agreed rules).

**Analog** signals change smoothly, like a voice. **Digital** signals have fixed levels. **Direction:** **simplex** (one way, TV), **half duplex** (one at a time, walkie-talkie), **full duplex** (both together, phone).

**Bandwidth** is the range of frequencies a channel can carry. More bandwidth means more data.

- **Nyquist (no noise):** rate = 2 × B × log₂ L, with L signal levels.
- **Shannon (with noise):** capacity = B × log₂(1 + S/N).

**Worked example.** B = 3000 Hz, 4 levels: 2 × 3000 × 2 = 12,000 bps.

**Worked example.** B = 3000 Hz, S/N = 1023: 3000 × log₂ 1024 = 30,000 bps.

**Delays:** **transmission** = size ÷ bandwidth (pushing the bits out). **Propagation** = distance ÷ speed (travelling).

**Modulation** puts data on a wave: **ASK** (height), **FSK** (frequency), **PSK** (phase), **QAM** (height and phase). **PCM** turns voice into bits: sample, round, encode. Sample at least twice the highest frequency.

**Multiplexing** shares one line: **FDM** (different frequencies, like radio stations), **TDM** (turns), **WDM** (colours of light).

**Media:** twisted pair, coaxial, **optical fibre** (light, very fast, not disturbed by electricity), radio, microwave, satellite.

**Switching:** **circuit** (a reserved path, old phone calls), **packet** (small pieces, the internet), **message**.

**Exam tip.** Decibels: SNR in dB = 10 × log₁₀(S/N). 30 dB means S/N = 1000.

**Quick check.** A modem uses 16 signal levels. Bits per signal?

<details>
<summary>Show the answer</summary>

4.

</details>

## Networks and topologies

*How computers are joined: LAN, MAN, WAN, star, ring, bus, mesh, wireless*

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

## Network models

*Layers that share the job: OSI’s 7 layers and TCP/IP*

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

## Functions of the layers

*Framing, error control, flow control, medium access, routing, congestion control*

**Data link layer**

- **Framing:** marks where a message starts and ends. **Bit stuffing** adds a 0 after five 1s.
- **Error detection:** parity, **checksum**, **CRC** (divide and send the remainder). **Hamming code** can also correct one bit.

**Worked example.** CRC: data 1101, divisor 101. Add two 0s: 110100. Divide using XOR; the remainder is 10. Send 110110.

- **Flow control:** do not send faster than the receiver can read. **Stop-and-wait:** one at a time. **Go-back-N:** on an error, resend everything from there. **Selective repeat:** resend only the lost one.

**Worked example.** Stop-and-wait: sending takes 1 ms, travelling 4.5 ms each way. Efficiency = 1 / (1 + 9) = 10%.

**Window sizes** with n-bit numbers: Go-back-N sender 2ⁿ − 1, receiver 1. Selective repeat 2ⁿ⁻¹ each.

**Medium access:** who speaks on a shared line? **Pure ALOHA** (best 18.4%), **slotted ALOHA** (36.8%), **CSMA** (listen first), CSMA/CD, CSMA/CA, token passing.

**Network layer: routing** finds the way.

- **Distance vector (RIP):** share your table with neighbours. Can suffer **count to infinity**.
- **Link state (OSPF):** everyone learns the full map and runs Dijkstra.
- **Path vector (BGP):** between large networks.

**Transport layer: congestion control** slows down when the network is crowded. TCP uses **slow start** (double each round), then **congestion avoidance** (add 1 each round). **Leaky bucket** gives a steady flow; **token bucket** allows short bursts.

**Worked example.** Slow start from 1: windows 1, 2, 4, 8, … until the threshold.

**Exam tip.** Smallest Ethernet frame: 64 bytes, so that a clash is noticed while still sending.

**Quick check.** 3-bit sequence numbers. Largest Go-back-N window?

<details>
<summary>Show the answer</summary>

2³ − 1 = 7.

</details>

## Protocols and addressing

*The rules and addresses: IPv4, IPv6, subnetting, TCP, UDP, DNS, HTTP, email*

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

## Network security

*Keeping messages private: attacks, encryption, RSA, digital signatures, firewalls*

**Goals:** confidentiality, integrity, authentication, **non-repudiation** (the sender cannot deny it).

**Attacks:** **passive** (only listening) and **active** (changing, pretending, replaying, flooding).

**Encryption** turns **plaintext** into **ciphertext** using a **key**.

- **Symmetric (one shared key):** fast. **DES** (56-bit key, 64-bit block, 16 rounds, now unsafe), **AES** (128-bit block; 128, 192 or 256-bit key; 10, 12 or 14 rounds). The problem is sharing the key safely.
- **Asymmetric (two keys):** a **public** key anyone may know and a **private** key you keep. Slower. **RSA**, **ECC**. **Diffie-Hellman** lets two people agree on a key in public.

**Worked example.** Caesar cipher, shift 3: CAT becomes FDW.

**Worked example.** Small RSA: p = 3, q = 11, n = 33, φ = 2 × 10 = 20. Choose e = 3; d = 7 because 3 × 7 = 21 = 1 (mod 20). Encrypt 4: 4³ = 64 mod 33 = 31. Decrypt: 31⁷ mod 33 = 4.

**Which key?** For secrecy, lock with the **receiver's public** key. For a **digital signature**, sign with the **sender's private** key, and anyone checks with the sender's public key.

**Hash function:** makes a short fixed fingerprint of a message. It cannot be reversed. SHA-256; MD5 is no longer safe.

**Certificate:** a trusted authority confirms whose public key it is. **TLS** protects HTTPS, **IPsec** protects the IP layer, and a **VPN** makes a private path over the internet.

**Firewall:** allows or blocks traffic by rules. **Packet filter**, **stateful**, **application proxy**.

**Exam tip.** A signature gives authentication, integrity and non-repudiation, but not secrecy.

**Quick check.** A sends a secret to B. Whose key encrypts it?

<details>
<summary>Show the answer</summary>

B's public key.

</details>

## Mobile technology

*GSM, CDMA, handoff, mobile IP, SMS, wireless ad hoc networks*

Mobile networks divide an area into **cells**, each with a tower. Far cells can use the same frequencies again. This is **frequency reuse**.

**Handoff** passes your call from one tower to the next as you travel. **Hard:** leave, then join. **Soft:** join the new one before leaving the old (CDMA).

**Worked example.** Cluster size N = i² + ij + j². For i = 2, j = 1: 4 + 2 + 1 = 7 cells. With 490 channels in total, each cell gets 70.

**GSM parts:** **mobile station** (phone + **SIM**), **BTS** (tower), **BSC** (controls towers), **MSC** (the switch), **HLR** (your home record), **VLR** (visitors in this area), **AuC** (checks identity), **EIR** (phone list).

**Sharing the air:** **FDMA** (different frequencies), **TDMA** (turns), **CDMA** (everyone together, with different codes), **OFDMA** (many thin frequencies; 4G and 5G).

**Worked example.** CDMA idea: people in one room speak different languages at the same time, and you follow only yours.

**Generations:** 1G analog voice, 2G digital voice and SMS, 3G mobile data, 4G (LTE) all-IP and fast, 5G very fast with short delay.

**SMS** is stored and passed on by an **SMSC**, so it works when the phone is off for a while. It carries 160 characters of 7 bits.

**Mobile IP** keeps your address while you move. The **home agent** receives your data and sends it through a **tunnel** to the **foreign agent** at your **care-of address**.

**Ad hoc network (MANET):** phones or laptops connect directly with no tower. Routing: **DSDV** (keeps tables ready), **AODV** and **DSR** (find a route when needed). **Sensor networks** use many small, low-power devices.

**Hidden terminal:** two senders cannot hear each other but clash at the receiver. **RTS/CTS** messages help.

**Exam tip.** GSM mixes FDMA and TDMA: 200 kHz channels with 8 time slots each.

**Quick check.** Which GSM database stores a subscriber's permanent record?

<details>
<summary>Show the answer</summary>

HLR.

</details>

## Cloud and Internet of Things

*Renting computers over the internet (SaaS, PaaS, IaaS), and everyday objects that send data*

**Cloud computing** means renting computers, storage and software over the internet, and paying for what you use, as with electricity.

**Service models:**

- **IaaS** (infrastructure): rent machines and storage. You manage the OS. Example: Amazon EC2.
- **PaaS** (platform): bring only your code. Example: Google App Engine.
- **SaaS** (software): just use it. Example: Gmail.

**Worked example.** Think of pizza. IaaS is renting a kitchen. PaaS is a ready base on which you add toppings. SaaS is eating at the restaurant.

**Deployment:** **public** (shared by all), **private** (one organisation), **hybrid** (both), **community** (a group with the same needs).

**Five features (NIST):** on-demand self-service, broad network access, resource pooling, rapid elasticity, measured service.

**Virtualization** makes it possible: one real server acts as many. **Service oriented architecture (SOA)** builds systems from separate services that talk over a network. An **SLA** is the written promise, such as 99.9% uptime.

**Worked example.** 99.9% uptime in a 30-day month: 0.1% of 43,200 minutes = about 43 minutes down.

**Internet of Things (IoT):** everyday objects with sensors that send data: a smart bulb, a watch, a farm moisture meter.

- **Layers:** perception (sensors) → network → application.
- **Protocols:** **MQTT** (light, publish and subscribe through a broker), **CoAP** (light, over UDP), Zigbee, Bluetooth LE, LoRa (long range, low power).
- **Fog / edge computing:** do the work near the device, for quick answers.

**Concerns:** privacy, weak passwords, battery and different standards.

**Exam tip.** Scaling **up** (vertical) means a bigger machine. Scaling **out** (horizontal) means more machines.

**Quick check.** You upload only your code and the provider handles the servers. Which model?

<details>
<summary>Show the answer</summary>

PaaS.

</details>

[Previous unit](unit-08.md) · [Next unit](unit-10.md)
