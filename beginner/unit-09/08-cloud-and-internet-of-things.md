# Cloud and Internet of Things

[Back to Unit 9 lessons](../unit-09.md) · [Detailed notes for this unit](../../paper-2/09-data-communication-networks.md)

*Renting computers over the internet (SaaS, PaaS, IaaS), and everyday objects that send data*

**In this lesson:** the basics; IaaS, PaaS and SaaS: who manages what; Public, private, community and hybrid cloud; Virtual servers and virtualisation types; Cloud storage and databases; Resource management and SLA; IoT: layers, devices and protocols; What makes virtual servers possible?; Service agreement and virtual machines, in order; Cloud product names, and serverless.

**Exam weight:** 7 questions in 7 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q58.

## IaaS, PaaS and SaaS: who manages what

| | Own server | IaaS | PaaS | SaaS |
|---|---|---|---|---|
| App | You | You | You | Provider |
| Data | You | You | You | You use it |
| Runtime, OS | You | You | Provider | Provider |
| Machines, network | You | Provider | Provider | Provider |

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q64.

## Public, private, community and hybrid cloud

| | Cost | Control | Suits |
|---|---|---|---|
| Public | Pay for use | Low | Start-ups, websites |
| Private | High | High | Banks, government |
| Community | Shared | Medium | Several hospitals |
| Hybrid | Mixed | Mixed | Private data + public crowds |

**Cloud bursting:** a private cloud uses a public one on busy days.

## Virtual servers and virtualisation types

A **virtual server** looks like a whole machine but is a slice of one. **Types:** server, storage, network, desktop and application virtualisation. **Containers** (Docker) are lighter: they share the kernel. **Kubernetes** manages many containers.

**Worked example.** A server with 64 GB runs VMs of 8 GB each, with 8 GB kept for the hypervisor: 7 VMs.

## Cloud storage and databases

| Storage | Like | Example use |
|---|---|---|
| Object | A coat check: give a key, get the item | Photos, backups (Amazon S3) |
| Block | A raw disk | Databases |
| File | A shared folder | Office documents |

**Database as a service:** the provider does backup, updates and scaling.

## Resource management and SLA

**Elasticity:** grow and shrink by itself. **Load balancer:** shares requests among servers. **Provisioning:** giving resources, fixed or on demand.

**An SLA** states uptime, speed, support time, and what you get if they fail.

| Uptime | Down per year |
|---|---|
| 99% | About 3.65 days |
| 99.9% | About 8.8 hours |
| 99.99% | About 53 minutes |

**Worked example.** Two parts in a row with 99% each: 0.99 × 0.99 = 98%. Two copies side by side: 1 − 0.01² = 99.99%.

## IoT: layers, devices and protocols

```mermaid
flowchart LR
  S[Sensor: soil is dry] --> G[Gateway] --> C[Cloud: decide] --> A[Actuator: start the pump]
```

A **sensor** measures; an **actuator** acts. **RFID** tags identify things without contact.

| Protocol | Range | Power |
|---|---|---|
| Bluetooth LE | About 10 to 100 m | Very low |
| Zigbee | About 10 to 100 m, mesh | Very low |
| Wi-Fi | About 50 m | High |
| LoRaWAN | Kilometres | Very low |
| NB-IoT | Kilometres | Low |

**MQTT:** devices **publish** to a topic such as farm/moisture, and others **subscribe**, through a **broker**. **CoAP** is like a small HTTP over UDP.

## What makes virtual servers possible?

The **hypervisor**. A load balancer only shares requests; a firewall only filters; DNS only finds addresses.

**Asked in:** [June 2026](../../previous-papers/sessions/june-2026.md) Q135.

## Service agreement and virtual machines, in order

**SLA (service level agreement):** the promise about uptime, speed and help. It is a matter of **trust** between customer and provider.

**Order:** put a hypervisor on the server → create virtual machines → give them CPU and memory → run separate work on them.

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q68; [June 2025](../../previous-papers/sessions/june-2025.md) Q26.

## Cloud product names, and serverless

| Name | Kind |
|---|---|
| Amazon EC2 | Virtual machines (IaaS) |
| Amazon S3 | Storage |
| Amazon CloudFront | Delivers content from places near the user |
| Google App Engine | Platform to run your code (PaaS) |
| Microsoft Azure | Whole cloud platform: IaaS and PaaS |
| Gmail, Office on the web | SaaS |

**Serverless (function as a service, FaaS):** you upload one small function. It runs only when something calls it, and you pay only for those moments. Servers still exist, but the provider looks after them.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q78.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q49: Lowest-power IoT radio among the options.

---

[Previous: Mobile technology](../unit-09/07-mobile-technology.md) · [Next: Approaches to AI](../unit-10/01-approaches-to-ai.md)
