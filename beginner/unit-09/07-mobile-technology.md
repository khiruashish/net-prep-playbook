# Mobile technology

[Back to Unit 9 lessons](../unit-09.md) · [Detailed notes for this unit](../../paper-2/09-data-communication-networks.md)

*GSM, CDMA, handoff, mobile IP, SMS, wireless ad hoc networks*

**In this lesson:** the basics; Cellular ideas, worked; GSM architecture; CDMA and soft handoff; GPRS and SMS; Mobile computing, middleware and gateways; Mobile IP, step by step; Communication satellites; Ad hoc networks and geolocation.

## The basics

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

## Cellular ideas, worked

**Worked example.** 1001 channels, cluster of 7: each cell gets 143.

**Co-channel distance:** D/R = √(3N). For N = 7 it is 4.58. A larger cluster means less interference but fewer channels in each cell. **Cell splitting** and **sectoring** (120° antennas) raise the capacity.

## GSM architecture

```mermaid
flowchart LR
  M[Phone + SIM] --> B[BTS: tower] --> C[BSC] --> S[MSC: switch] --> P[Other networks]
  S --- H[HLR]
  S --- V[VLR]
  S --- A[AuC]
  S --- E[EIR]
```

**Three subsystems:** radio (BTS, BSC), network and switching (MSC, HLR, VLR), operation support (AuC, EIR and management in some books).

**Services:** **bearer** (carry data), **tele** (voice, SMS), **supplementary** (call waiting, forwarding).

**IMSI** identifies the SIM. **IMEI** identifies the phone (dial \*#06# to see it).

**An incoming call:** the caller's network asks the HLR → the HLR asks the VLR → the MSC **pages** the phone in its area → it rings.

## CDMA and soft handoff

All users share one frequency at the same time with different codes. **Near-far problem:** a near phone drowns a far one, so **power control** adjusts each phone many times a second. **Soft handoff:** talk to two towers for a while. **Rake receiver:** adds up echoes of the signal.

## GPRS and SMS

GSM voice holds a line for the whole call. **GPRS** (2.5G) adds packets: always on, pay by data, up to about 171 kbps in theory. Two new nodes: **SGSN** (serves the phone) and **GGSN** (the door to the internet). **EDGE** made it faster.

**SMS** goes phone → SMSC → phone, over the signalling channel, so it can arrive during a call.

## Mobile computing, middleware and gateways

**Problems:** weak and changing links, battery, small screen, security, moving between networks.

**Middleware** is software between apps and networks. It hides differences and helps with going offline, messages and transactions. A **gateway** changes one protocol to another. **WAP** was an early example: it turned web pages into a small form for old phones.

## Mobile IP, step by step

1. The phone finds an agent in the new network (**agent discovery**).
2. It tells its home agent the new **care-of address** (**registration**).
3. Mail for its home address reaches the **home agent**, which sends it through a **tunnel**.
4. The phone answers the sender directly. The path makes a triangle, so this is **triangular routing**.

## Communication satellites

| Orbit | Height | Delay | Use |
|---|---|---|---|
| LEO | About 500 to 2000 km | Small | Phones, internet, many satellites needed |
| MEO | About 5000 to 20,000 km | Medium | GPS |
| GEO | 35,786 km | About 250 ms up and down | TV; looks fixed in the sky; 3 cover most of the Earth |

**Uplink** and **downlink** use different frequencies, so that they do not disturb each other. **Footprint:** the area it covers.

## Ad hoc networks and geolocation

| Protocol | Type | Idea |
|---|---|---|
| DSDV | Table-driven | Keep all routes ready |
| AODV | On demand | Ask when needed; each node keeps the next hop |
| DSR | On demand | The whole route travels in the packet |

**Exposed terminal:** a node stays silent although its sending would harm nobody. **Hidden terminal:** two senders clash at a receiver without hearing each other.

**Finding a place:** **GPS** needs 4 satellites (three for the position, one for the clock error). Others: cell ID, **time of arrival**, **time difference**, **angle of arrival**, signal strength.

---

[Previous: Network security](../unit-09/06-network-security.md) · [Next: Cloud and Internet of Things](../unit-09/08-cloud-and-internet-of-things.md)
