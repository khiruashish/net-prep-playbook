# Paper 2, Unit 9 questions: Data Communication and Computer Networks

[All question pages](README.md)

58 original practice questions, topic by topic in syllabus order. They are not previous-year questions. Then take the [25-question unit test](../paper-2/09-data-communication-networks.md?id=unit-test).

## 1. Data communication

[Read this topic](../paper-2/unit-09/01-data-communication.md) before you try questions 1 to 4.

**Q1.** *Nyquist.* A noiseless channel has 5 kHz bandwidth and uses 16 levels. What is its largest bit rate?

- (A) 20 kbps
- (B) 160 kbps
- (C) 40 kbps
- (D) 80 kbps

<details><summary>Show answer</summary>

**(C)** 40 kbps

2 × 5000 × log₂ 16 = 10,000 × 4.

</details>

**Q2.** *Changing the signal.* Match each word with its change.

| | List I | | List II |
|---|---|---|---|
| **A** | Line coding | **I** | Analogue data to analogue signal |
| **B** | PCM | **II** | Digital data to digital signal |
| **C** | FSK | **III** | Analogue data to digital signal |
| **D** | AM | **IV** | Digital data to analogue signal |

Options:

- (A) A-II, B-III, C-IV, D-I
- (B) A-I, B-III, C-II, D-IV
- (C) A-I, B-III, C-IV, D-II
- (D) A-III, B-IV, C-II, D-I

<details><summary>Show answer</summary>

**(A)** A-II, B-III, C-IV, D-I

A modem changes between digital and analogue.

</details>

**Q3.** *Decibel.* A signal goes from 10 mW to 0.1 mW. What is the loss?

- (A) 2 dB
- (B) 20 dB
- (C) 10 dB
- (D) 100 dB

<details><summary>Show answer</summary>

**(B)** 20 dB

10 × log₁₀(100) = 20.

</details>

**Q4.** *Transfer.* How long does it take to **send out** a file of 2 MB (16 million bits) at 8 Mbps?

- (A) 16 s
- (B) 0.25 s
- (C) 4 s
- (D) 2 s

<details><summary>Show answer</summary>

**(D)** 2 s

16/8 = 2. The travel time of the signal would be added.

</details>

## 2. Networks and topologies

[Read this topic](../paper-2/unit-09/02-networks-and-topologies.md) before you try questions 5 to 9.

**Q5.** *Topologies.* Match each topology with its fact.

| | List I | | List II |
|---|---|---|---|
| **A** | Star | **I** | One cable for all |
| **B** | Ring | **II** | Data pass from neighbour to neighbour |
| **C** | Bus | **III** | Every pair has its own line |
| **D** | Full mesh | **IV** | If the centre fails, all stop |

Options:

- (A) A-IV, B-II, C-I, D-III
- (B) A-IV, B-I, C-III, D-II
- (C) A-IV, B-I, C-II, D-III
- (D) A-I, B-IV, C-II, D-III

<details><summary>Show answer</summary>

**(A)** A-IV, B-II, C-I, D-III

A tree joins several stars.

</details>

**Q6.** *Mesh.* How many lines does a full mesh of 8 devices need?

- (A) 64
- (B) 8
- (C) 28
- (D) 56

<details><summary>Show answer</summary>

**(C)** 28

8 × 7/2 = 28.

</details>

**Q7.** *Virtual LANs.* Which are true?

- **A.** A VLAN groups devices by software
- **B.** Devices of one VLAN can sit in different rooms
- **C.** Broadcasts of one VLAN reach all other VLANs
- **D.** Two VLANs need a router to talk to each other

Options:

- (A) B and D only
- (B) A, B and D only
- (C) B, C and D only
- (D) A, B and C only

<details><summary>Show answer</summary>

**(B)** A, B and D only

Fewer broadcasts and more safety are the reasons for VLANs.

</details>

**Q8.** *Ethernet address.* How long is a MAC address?

- (A) 32 bits
- (B) 64 bits
- (C) 128 bits
- (D) 48 bits

<details><summary>Show answer</summary>

**(D)** 48 bits

IPv4 has 32 bits and IPv6 has 128 bits.

</details>

**Q9.** *Virtual LAN.* A single switch has 24 ports divided into 3 VLANs. How many broadcast domains are there?

- (A) 24
- (B) 1
- (C) 3
- (D) 8

<details><summary>Show answer</summary>

**(C)** Each VLAN is a separate broadcast domain. Each port is a separate collision domain.

</details>

## 3. Network models

[Read this topic](../paper-2/unit-09/03-network-models.md) before you try questions 10 to 17.

**Q10.** *Layer and unit.* Match each layer with the name of its unit.

| | List I | | List II |
|---|---|---|---|
| **A** | Transport | **I** | Frame |
| **B** | Network | **II** | Bit |
| **C** | Data link | **III** | Segment |
| **D** | Physical | **IV** | Packet |

Options:

- (A) A-III, B-IV, C-I, D-II
- (B) A-III, B-II, C-IV, D-I
- (C) A-II, B-IV, C-III, D-I
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(A)** A-III, B-IV, C-I, D-II

On the way down each layer packs the unit of the layer above.

</details>

**Q11.** *Layer and device.* Match each device with the highest layer it normally uses.

| | List I | | List II |
|---|---|---|---|
| **A** | Repeater | **I** | Physical |
| **B** | Switch | **II** | Data link |
| **C** | Router | **III** | Application |
| **D** | Application gateway | **IV** | Network |

Options:

- (A) A-III, B-II, C-IV, D-I
- (B) A-III, B-I, C-IV, D-II
- (C) A-I, B-II, C-IV, D-III
- (D) A-II, B-I, C-IV, D-III

<details><summary>Show answer</summary>

**(C)** A-I, B-II, C-IV, D-III

A switch reads MAC addresses, a router reads IP addresses.

</details>

**Q12.** *Layer and job.* Match.

| | List I | | List II |
|---|---|---|---|
| **A** | Session | **I** | Process-to-process delivery |
| **B** | Presentation | **II** | Dialogue control and sync points |
| **C** | Transport | **III** | Encryption and data format |
| **D** | Network | **IV** | Finding a route |

Options:

- (A) A-II, B-IV, C-III, D-I
- (B) A-IV, B-II, C-I, D-III
- (C) A-II, B-I, C-III, D-IV
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(D)** A-II, B-III, C-I, D-IV

Session and presentation do not exist as separate layers in TCP/IP.

</details>

**Q13.** *From the user to the cable.* Order the OSI layers from top to bottom.

- **A.** Session
- **B.** Physical
- **C.** Application
- **D.** Network

Options:

- (A) A, D, C, B
- (B) C, A, D, B
- (C) A, C, D, B
- (D) B, A, C, D

<details><summary>Show answer</summary>

**(B)** C, A, D, B

The full list is application, presentation, session, transport, network, data link, physical.

</details>

**Q14.** *Overhead.* Each of 4 layers adds a 25-byte header to a 900-byte message. What share of the sent bytes is header?

- (A) 11%
- (B) 10%
- (C) 9%
- (D) 25%

<details><summary>Show answer</summary>

**(B)** 10%

100 bytes of header, 1000 bytes in all: 10%.

</details>

**Q15.** *Which address.* Which address decides which **program** on a computer gets the data?

- (A) Port number
- (B) IP address
- (C) MAC address
- (D) Subnet mask

<details><summary>Show answer</summary>

**(A)** Port number

The IP address finds the computer, the port finds the program.

</details>

**Q16.** *Switching.* Which statements are true?

- **A.** Circuit switching reserves the path before data is sent
- **B.** Packets of a datagram network may arrive in a different order
- **C.** A virtual circuit network chooses a new route for every packet
- **D.** Packet switching shares the line better when traffic comes in bursts

Options:

- (A) A, B and C only
- (B) All of them
- (C) A, B and D only
- (D) D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

In a virtual circuit all packets follow the path that was set up at the start.

</details>

**Q17.** *Layers.* Read the assertion and the reason, then choose.

- **Assertion A:** A new kind of cable can be used without changing web browsers.
- **Reason R:** Every layer must know the inner details of all the layers below it.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

Each layer uses only the **service** of the layer below. That is the main gain of building networks in layers.

</details>

## 4. Functions of the layers

[Read this topic](../paper-2/unit-09/04-functions-of-the-layers.md) before you try questions 18 to 26.

**Q18.** *Utilisation.* A frame takes 2 ms to send and the one-way delay is 9 ms. ACK time is ignored. What is the efficiency of stop-and-wait?

- (A) 22%
- (B) 20%
- (C) 18%
- (D) 10%

<details><summary>Show answer</summary>

**(D)** 10%

One round lasts 2 + 2 × 9 = 20 ms and only 2 ms of it are used: 2/20 = 10%.

</details>

**Q19.** *Selective repeat window.* Sequence numbers have 4 bits. What is the largest sender window in selective repeat?

- (A) 16
- (B) 15
- (C) 8
- (D) 7

<details><summary>Show answer</summary>

**(C)** 8

Selective repeat allows half of the numbers: 2⁴/2 = 8. Go-back-N would allow 15.

</details>

**Q20.** *CSMA/CD frame.* The speed is 100 Mbps and the largest one-way delay is 4 µs. What is the smallest frame?

- (A) 1600 bits
- (B) 400 bits
- (C) 200 bits
- (D) 800 bits

<details><summary>Show answer</summary>

**(D)** 800 bits

The sender must still be sending when a clash comes back: 2 × 4 µs × 100 Mbps = 800 bits.

</details>

**Q21.** *CRC.* Data 1011, generator 1001. Which word is sent?

- (A) 1011001
- (B) 1011010
- (C) 1011011
- (D) 1011100

<details><summary>Show answer</summary>

**(B)** 1011010

Add 3 zeros: 1011000. Dividing by 1001 with XOR leaves 010, which replaces the zeros.

</details>

**Q22.** *Hamming distance.* A code has smallest distance 7. How many wrong bits can it always correct?

- (A) 3
- (B) 6
- (C) 7
- (D) 4

<details><summary>Show answer</summary>

**(A)** 3

Correcting t errors needs distance 2t + 1. 2 × 3 + 1 = 7.

</details>

**Q23.** *CSMA/CD.* Put the actions of a station in order when a clash happens.

- **A.** Listen until the cable is free
- **B.** Start to send
- **C.** Wait a random time and try again
- **D.** Notice the clash and send a jam signal

Options:

- (A) A, B, D, C
- (B) A, D, C, B
- (C) B, D, A, C
- (D) B, C, D, A

<details><summary>Show answer</summary>

**(A)** A, B, D, C

The random wait makes a second clash of the same two stations less likely.

</details>

**Q24.** *Multiple access.* Match each method with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Pure ALOHA | **I** | Try to avoid clashes, used in Wi-Fi |
| **B** | Token passing | **II** | All send together with different codes |
| **C** | CSMA/CA | **III** | Send at any moment |
| **D** | CDMA | **IV** | Send only while holding the token |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-III, B-IV, C-I, D-II
- (C) A-III, B-I, C-IV, D-II
- (D) A-I, B-IV, C-III, D-II

<details><summary>Show answer</summary>

**(B)** A-III, B-IV, C-I, D-II

Wi-Fi cannot easily notice a clash while sending, so it avoids clashes instead.

</details>

**Q25.** *Bit stuffing.* Read the assertion and the reason, then choose.

- **Assertion A:** In HDLC the sender adds a 0 after five 1s in the data.
- **Reason R:** HDLC works on the data link layer.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The reason for the added 0 is different: the flag 01111110 must never appear inside the data.

</details>

**Q26.** *CDMA.* Chip codes are A (1, 1, 1, 1), B (1, −1, 1, −1) and C (1, 1, −1, −1). The channel carries (1, 3, −1, 1). A 0 bit is sent as −1. Station B sent

- (A) 1
- (B) Nothing
- (C) 0
- (D) It cannot be decided

<details><summary>Show answer</summary>

**(C)** Multiply by B's code: 1 − 3 − 1 − 1 = −4, and −4/4 = −1, which is a 0 bit.

</details>

## 5. Protocols and addressing

[Read this topic](../paper-2/unit-09/05-protocols-and-addressing.md) before you try questions 27 to 37.

**Q27.** *Subnet mask.* A class B network must be cut into at least 50 subnets, each as large as possible. Which mask fits?

- (A) 255.255.254.0
- (B) 255.255.248.0
- (C) 255.255.240.0
- (D) 255.255.252.0

<details><summary>Show answer</summary>

**(D)** 255.255.252.0

50 subnets need 6 bits, because 2⁵ = 32 is too few and 2⁶ = 64 is enough. 16 + 6 = 22 one-bits, and the third byte is 11111100 = 252.

</details>

**Q28.** *Hosts in a block.* How many usable host addresses are in 172.20.96.0/21?

- (A) 4094
- (B) 2048
- (C) 2046
- (D) 1022

<details><summary>Show answer</summary>

**(C)** 2046

32 − 21 = 11 host bits. 2¹¹ = 2048, minus the network and broadcast addresses.

</details>

**Q29.** *Longest prefix.* A router has the lines 192.168.0.0/16 → P, 192.168.32.0/19 → Q, 192.168.48.0/20 → R and default → S. Where does a packet for 192.168.50.7 go?

- (A) Q
- (B) P
- (C) S
- (D) R

<details><summary>Show answer</summary>

**(D)** R

P, Q and R all match. The router takes the longest mask, /20, which covers 192.168.48.0 to 192.168.63.255.

</details>

**Q30.** *Protocol and transport.* Match each protocol with its usual transport and port.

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

**Q31.** *Fields that change.* Which IPv4 header fields can change at an ordinary router (no address translation)?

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

**Q32.** *UDP.* Read the assertion and the reason, then choose.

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

**Q33.** *Opening and closing TCP.* Put the first messages of a TCP connection and its use in order.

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

**Q34.** *Fragment offset.* A datagram carries 3000 bytes of data. The next link has an MTU of 1020 bytes and headers are 20 bytes. What is the offset field of the third fragment?

- (A) 250
- (B) 2000
- (C) 375
- (D) 125

<details><summary>Show answer</summary>

**(A)** 250

Each fragment can carry 1000 bytes, which divides by 8. The third one starts at byte 2000, and the field counts in units of 8: 2000/8 = 250.

</details>

**Q35.** *SCTP.* SCTP resists SYN-flood style attacks mainly through

- (A) A four-way handshake with a cookie
- (B) Checksums on every chunk
- (C) Several streams in one association
- (D) A three-way handshake with a longer time-out

<details><summary>Show answer</summary>

**(A)** The server keeps no state until the client returns the cookie. Several streams solve a different problem, head-of-line blocking.

</details>

**Q36.** *Reverse DNS.* Which DNS record maps an IP address to a name?

- (A) PTR
- (B) CNAME
- (C) A
- (D) MX

<details><summary>Show answer</summary>

**(A)** A maps a name to an IPv4 address, MX gives the mail server and CNAME gives an alias.

</details>

**Q37.** *Direct and indirect delivery.* Host H sends a packet through router R to host K on another network, without NAT. In the frame leaving H, the destination addresses are

- (A) MAC of R and IP of R
- (B) MAC of R and IP of K
- (C) MAC of K and IP of R
- (D) MAC of K and IP of K

<details><summary>Show answer</summary>

**(B)** In indirect delivery the frame goes to the next hop, while the IP packet stays addressed to the final host.

</details>

## 6. Network security

[Read this topic](../paper-2/unit-09/06-network-security.md) before you try questions 38 to 46.

**Q38.** *RSA keys.* p = 5, q = 11 and e = 3. What is the private exponent d?

- (A) 37
- (B) 7
- (C) 13
- (D) 27

<details><summary>Show answer</summary>

**(D)** 27

φ(n) = 4 × 10 = 40. 3 × 27 = 81 = 2 × 40 + 1, so 3 × 27 leaves the remainder 1.

</details>

**Q39.** *RSA coding.* With n = 55 and e = 3, the message 4 is coded as

- (A) 64
- (B) 12
- (C) 9
- (D) 14

<details><summary>Show answer</summary>

**(C)** 9

4³ = 64 and 64 mod 55 = 9.

</details>

**Q40.** *Number of keys.* 12 people want to talk secretly, each pair with its own secret key. How many keys are needed?

- (A) 132
- (B) 66
- (C) 24
- (D) 12

<details><summary>Show answer</summary>

**(B)** 66

12 × 11/2 = 66. With public-key methods 12 pairs of keys would be enough.

</details>

**Q41.** *Diffie-Hellman.* p = 13, g = 2. Asha's secret is 3 and Bala's secret is 5. What is their common key?

- (A) 2
- (B) 6
- (C) 8
- (D) 12

<details><summary>Show answer</summary>

**(C)** 8

Asha sends 2³ mod 13 = 8. Bala works out 8⁵ mod 13 = 8. The other way: 2⁵ mod 13 = 6 and 6³ mod 13 = 8.

</details>

**Q42.** *Goals of security.* Match each goal with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Confidentiality | **I** | Only the right people can read it |
| **B** | Integrity | **II** | The sender cannot deny it later |
| **C** | Authentication | **III** | Nobody has changed it on the way |
| **D** | Non-repudiation | **IV** | The sender is really who he says |

Options:

- (A) A-I, B-III, C-IV, D-II
- (B) A-IV, B-III, C-II, D-I
- (C) A-III, B-I, C-IV, D-II
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(A)** A-I, B-III, C-IV, D-II

A digital signature gives the last three, but it does not hide the message.

</details>

**Q43.** *Harmful programs.* Match each kind with its behaviour.

| | List I | | List II |
|---|---|---|---|
| **A** | Virus | **I** | Hides in another file and spreads when it is run |
| **B** | Worm | **II** | Looks useful but does harm |
| **C** | Trojan horse | **III** | Spreads by itself through the network |
| **D** | Ransomware | **IV** | Locks files and asks for money |

Options:

- (A) A-I, B-IV, C-III, D-II
- (B) A-III, B-I, C-II, D-IV
- (C) A-I, B-II, C-IV, D-III
- (D) A-I, B-III, C-II, D-IV

<details><summary>Show answer</summary>

**(D)** A-I, B-III, C-II, D-IV

A worm needs no host file and no click.

</details>

**Q44.** *Firewall.* By which of these can a packet-filtering firewall decide?

- **A.** Source address
- **B.** Destination port
- **C.** Protocol, such as TCP or UDP
- **D.** The meaning of an e-mail attachment

Options:

- (A) A only
- (B) A, B and C only
- (C) C only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(B)** A, B and C only

A packet filter looks only at headers. Looking at the content needs an application gateway.

</details>

**Q45.** *Two kinds of keys.* Read the assertion and the reason, then choose.

- **Assertion A:** Real systems use public-key methods only to agree on a secret key.
- **Reason R:** Public-key methods are much slower than secret-key methods.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

After the start, a quick secret-key method such as AES codes the data.

</details>

**Q46.** *Steganography.* Hiding a message in the least significant bits of an image so that nobody suspects it is

- (A) Steganography
- (B) A digital signature
- (C) Hashing
- (D) Symmetric encryption

<details><summary>Show answer</summary>

**(A)** Steganography hides that a message exists. Encryption hides only its meaning.

</details>

## 7. Mobile technology

[Read this topic](../paper-2/unit-09/07-mobile-technology.md) before you try questions 47 to 52.

**Q47.** *Frequency reuse.* A system has 490 channels and groups of 7 cells. How many channels has one cell?

- (A) 7
- (B) 70
- (C) 35
- (D) 490

<details><summary>Show answer</summary>

**(B)** 70

490/7 = 70. The next group uses the same channels again.

</details>

**Q48.** *Mobile IP.* Put the phases of mobile IP in order.

- **A.** The home agent sends packets through a tunnel
- **B.** The mobile finds an agent
- **C.** It registers its new address

Options:

- (A) B, C, A
- (B) A, B, C
- (C) A, C, B
- (D) C, B, A

<details><summary>Show answer</summary>

**(A)** B, C, A

The care-of address tells where the mobile is now.

</details>

**Q49.** *Handoff.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Hard handoff | **I** | Using the network of another company |
| **B** | Soft handoff | **II** | New link first, then break |
| **C** | Roaming | **III** | Break first, then make the new link |
| **D** | Cell | **IV** | Area of one base station |

Options:

- (A) A-I, B-III, C-II, D-IV
- (B) A-III, B-IV, C-I, D-II
- (C) A-III, B-II, C-I, D-IV
- (D) A-IV, B-III, C-I, D-II

<details><summary>Show answer</summary>

**(C)** A-III, B-II, C-I, D-IV

Soft handoff is typical of CDMA.

</details>

**Q50.** *Satellites.* Which are true?

- **A.** A geostationary satellite seems to stand still
- **B.** A low orbit gives a shorter delay
- **C.** One low satellite covers a country all day long
- **D.** GPS uses satellites in a medium orbit

Options:

- (A) A and D only
- (B) B and D only
- (C) A and B only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

Low satellites move quickly over the sky, so many are needed.

</details>

**Q51.** *Cellular topology.* A cellular system has 480 channels and uses a cluster with i = 2 and j = 2. The number of channels per cell is

- (A) 40
- (B) 120
- (C) 80
- (D) 60

<details><summary>Show answer</summary>

**(A)** N = i² + ij + j² = 4 + 4 + 4 = 12, and 480/12 = 40.

</details>

**Q52.** *GPRS.* Which nodes does GPRS add to a GSM network for packet data?

- (A) HLR and VLR
- (B) SGSN and GGSN
- (C) BTS and BSC
- (D) MSC and SMSC

<details><summary>Show answer</summary>

**(B)** SGSN serves the mobile stations of an area and GGSN connects to outside packet networks. The others are already part of a GSM network.

</details>

## 8. Cloud and Internet of Things

[Read this topic](../paper-2/unit-09/08-cloud-and-internet-of-things.md) before you try questions 53 to 58.

**Q53.** *Kinds of clouds.* Match each kind with its users.

| | List I | | List II |
|---|---|---|---|
| **A** | Public | **I** | One organisation |
| **B** | Private | **II** | Several organisations with the same needs |
| **C** | Community | **III** | Everyone who pays |
| **D** | Hybrid | **IV** | Mix of private and public |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-III, B-I, C-IV, D-II
- (C) A-III, B-IV, C-I, D-II
- (D) A-III, B-I, C-II, D-IV

<details><summary>Show answer</summary>

**(D)** A-III, B-I, C-II, D-IV

A bank may keep customer data in a private part.

</details>

**Q54.** *Who does what?.* Match each service with what the **customer** looks after.

| | List I | | List II |
|---|---|---|---|
| **A** | IaaS | **I** | Own programs and data |
| **B** | PaaS | **II** | Operating system, programs and data |
| **C** | SaaS | **III** | Everything, including the hardware |
| **D** | Own data centre | **IV** | Only settings and own data |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-I, B-IV, C-II, D-III
- (C) A-II, B-I, C-IV, D-III
- (D) A-II, B-I, C-III, D-IV

<details><summary>Show answer</summary>

**(C)** A-II, B-I, C-IV, D-III

The customer has less work, but also less control, further up.

</details>

**Q55.** *Internet of Things.* Which fit the Internet of Things?

- **A.** Sensors that send small messages
- **B.** MQTT with a broker
- **C.** Devices that always have strong processors
- **D.** Edge computing near the device

Options:

- (A) A, B and D only
- (B) A and D only
- (C) A only
- (D) B only

<details><summary>Show answer</summary>

**(A)** A, B and D only

Many devices are weak and run on a battery.

</details>

**Q56.** *Elasticity.* A shop needs 10 servers on most days and 80 on a festival day. Which cloud property helps most?

- (A) A fixed contract for 80 servers
- (B) Quick elasticity
- (C) Measured service only
- (D) Vendor lock-in

<details><summary>Show answer</summary>

**(B)** Quick elasticity

Resources grow and shrink with the need, and only the used time is paid.

</details>

**Q57.** *Service level agreement.* An SLA promises 99.95% uptime. The downtime allowed in a 30-day month is

- (A) 21.6 minutes
- (B) 4.32 minutes
- (C) 216 minutes
- (D) 43.2 minutes

<details><summary>Show answer</summary>

**(A)** 30 days = 43,200 minutes, and 0.05% of this is 21.6 minutes.

</details>

**Q58.** *Cloud scaling.* A web service adds more virtual servers of the same size when load rises. This is

- (A) Server consolidation
- (B) Vertical scaling
- (C) Horizontal scaling
- (D) Live migration

<details><summary>Show answer</summary>

**(C)** Vertical scaling would give one server more CPU or memory.

</details>
