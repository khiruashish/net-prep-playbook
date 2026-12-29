# Mobile technology, cloud computing and IoT

[Back to Unit 9](../09-data-communication-networks.md)

**Syllabus covered:** GSM and CDMA; GSM services and architecture; mobile computing; middleware and gateway; mobile IP; satellites; cellular topology; ad hoc networks; wireless geolocation; GPRS and SMS; SaaS, PaaS and IaaS; public and private cloud; virtualisation; storage; resource management; SLA; basics of IoT.

## Cellular idea

**Start here.** One tall tower for a city could serve only a few hundred calls. Instead, divide the city into small *cells*. Cells that are far apart use the **same frequencies** again.

- Cells are drawn as **hexagons**: they cover the plane with no gaps.
- **Cluster size** N = i² + ij + j²: 1, 3, 4, 7, 9, 12.
- **Reuse distance** D = R√(3N). For N = 7 and R = 2 km: 2 × 4.58 = **9.17 km**.

*Example.* 490 channels and N = 7 give **70** channels per cell. Smaller N means more channels per cell but more interference.

**More capacity:** cell splitting, sectors (three of 120°), microcells.

| Handoff | |
|---|---|
| Hard | Break, then make (GSM) |
| Soft | Make, then break (CDMA) |

| Generation | Technology | Gives |
|---|---|---|
| 1G | Analog, FDMA | Voice |
| 2G | GSM, CDMA (IS-95) | Digital voice, SMS |
| 2.5G | GPRS; EDGE after it | Packet data |
| 3G | WCDMA, CDMA2000 | Mobile internet |
| 4G | LTE, OFDMA | All-IP broadband |
| 5G | New Radio | Very high speed, about 1 ms latency aim, many devices |

## GSM

GSM uses FDMA **and** TDMA: carriers of 200 kHz, each with **8** time slots.

```mermaid
flowchart LR
  subgraph MS[Mobile station]
    ME[Phone] --- SIM[SIM]
  end
  subgraph BSS[Base station subsystem]
    BTS[BTS: tower] --- BSC[BSC: controls towers]
  end
  subgraph NSS[Network subsystem]
    MSC[MSC: switch] --- HLR[(HLR)]
    MSC --- VLR[(VLR)]
    MSC --- AUC[(AuC)]
    MSC --- EIR[(EIR)]
  end
  MS -->|Um| BSS -->|A| NSS
  MSC --- P[Phone network]
```

| Database | Holds |
|---|---|
| **HLR** | Permanent data of the home subscribers |
| **VLR** | Temporary data of visitors in this area |
| AuC | Secret keys |
| EIR | List of handsets by **IMEI** (blocks stolen ones) |

| Number | Identifies |
|---|---|
| IMSI | The subscriber (in the SIM) |
| IMEI | The handset |
| TMSI | A temporary name, to hide the IMSI |

**Services:** *bearer* (data), *teleservices* (speech, SMS, emergency), *supplementary* (call forwarding, caller identity).

**SMS:** up to 160 characters of 7 bits, through a store-and-forward centre (SMSC), on *signalling* channels. That is why it can arrive during a call.

**GPRS** adds packets to GSM. **SGSN** serves the mobile (location, delivery). **GGSN** is the door to the Internet. You pay for data, not for time, and are always connected.

**CDMA** needs exact *power control*, because of the **near-far** problem.

## Mobile computing

Problems: moving users, weak links, small batteries, small screens. **Middleware** hides these: it stores, queues and adapts data between the mobile and the server. A **gateway** translates protocols; the old WAP gateway turned WAP into HTTP.

### Mobile IP

**Start here.** Your IP address belongs to your home network. If you move, letters still go to the old house. So the old house forwards them.

```mermaid
sequenceDiagram
  participant C as Sender
  participant H as Home agent
  participant F as Foreign agent
  participant M as Mobile
  M->>F: I am here
  F->>H: Register care-of address
  C->>H: Packet to the home address
  H->>F: Tunnel (packet inside a packet)
  F->>M: Packet
  M->>C: Direct reply
```

Three steps: **agent discovery, registration, tunnelling**. The detour through home is *triangle routing*. Mobile IPv6 needs no foreign agent.

### TCP over wireless

TCP thinks that each loss is congestion, and slows down. But wireless losses are often just noise. Answers: indirect TCP (split the connection), snooping TCP, mobile TCP.

## Ad hoc networks

A MANET has no base station; each device also acts as a router. The topology changes all the time.

| Routing | Finds paths | Example |
|---|---|---|
| Proactive | Always ready | DSDV, OLSR |
| Reactive | When needed | AODV, DSR |
| Hybrid | Both | ZRP |

**Hidden terminal:** two senders cannot hear each other and collide at the receiver. **Exposed terminal:** a station stays silent without need. RTS/CTS helps with the first.

## Satellites and location

| Orbit | Height (about) | Use |
|---|---|---|
| **GEO** | 35,786 km | TV; seems fixed; 3 cover most of the Earth; delay about 250 ms one way |
| MEO | 2,000 to 35,786 km | GPS (about 20,200 km) |
| LEO | Under 2,000 km | Iridium, Starlink; small delay |

**GPS** needs **4** satellites: three for the place, one more for the clock error. Other methods: cell identity, angle of arrival, time of arrival, signal strength. India's own system is **NavIC**.

## Cloud computing

**Start here.** You do not build a power station at home. You plug in and pay for what you use. Cloud does this with computers.

**NIST's five features:** on-demand self-service, broad network access, resource pooling, rapid elasticity, measured service.

| You manage ↓ | On premises | IaaS | PaaS | SaaS |
|---|---|---|---|---|
| Application, data | You | You | You | Provider (your data stays yours) |
| Runtime, OS | You | You | Provider | Provider |
| Servers, storage, network | You | Provider | Provider | Provider |
| Example | Own server room | EC2 | Heroku, App Engine | Gmail |

| Deployment | For |
|---|---|
| Public | Everyone |
| Private | One organisation |
| Community | Organisations with a shared need |
| Hybrid | A mix, connected |

- **Virtualisation** makes many *virtual servers* from one machine: see [Unit 5](../unit-05/06-security-vm-linux-windows-distributed.md).
- **Storage:** *block* (a disk), *file* (shared folders), *object* (S3; with keys, over HTTP). **Database storage:** managed SQL or NoSQL services.
- **Resource management:** scheduling, load balancing, autoscaling, migration. *Vertical* scaling = a bigger machine; *horizontal* = more machines.
- **SLA:** the promise about availability, speed and support, and the penalty. 99.9% allows about **8.8 hours** of failure in a year; 99.99% about 53 minutes.

## Internet of Things

Objects that sense, connect and act.

```mermaid
flowchart LR
  S["Sensors, actuators"] --> G[Gateway] --> N[Network] --> C["Cloud: store, analyse"] --> A[Application]
  A -.->|command| S
```

| Protocol | Point |
|---|---|
| **MQTT** | Publish and subscribe through a *broker*, over TCP, very light |
| CoAP | Like a small HTTP, over UDP |
| Zigbee, BLE | Short distance, low power |
| LoRaWAN, NB-IoT | Long distance, low power |
| RFID, NFC | Very short distance |

**Edge** or **fog** computing works near the device: less delay, less traffic. **Problems:** security, power, standards, privacy.

## Check yourself

1. A system has 336 channels and cluster size 4. How many channels per cell?
2. Which GSM database stores visitors?
3. You rent virtual machines and install your own database. Which model is it?
4. Is 10 a possible cluster size?

<details>
<summary>Show answers</summary>

1. **84**.
2. **VLR**.
3. **IaaS**.
4. **No**. No whole numbers i, j give i² + ij + j² = 10.

</details>
