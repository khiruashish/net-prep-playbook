# Data communication

[Back to Unit 9 lessons](../unit-09.md) · [Detailed notes for this unit](../../paper-2/09-data-communication-networks.md)

*Sending bits: signals, bandwidth, Nyquist and Shannon, modulation, multiplexing, media, errors*

**In this lesson:** the basics; Components of a communication system; Analog and digital signals; Bandwidth, throughput and latency; Line coding: digital data to digital signal; Analog to digital: PCM and delta modulation; Digital to analog: ASK, FSK, PSK, QAM; Multiplexing, worked; Transmission media; Transmission errors; Frequency and period; RZ coding and choosing a line code; TDM speed, and baud in Manchester code; How much bandwidth does a website need?.

**Exam weight:** 18 questions in 11 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## Components of a communication system

**Message, sender, receiver, medium, protocol.** In a phone call: your words, your phone, your friend's phone, the network, and the agreed way to talk.

**Good communication:** delivery (right place), accuracy, timeliness, and low **jitter** (uneven delay, which spoils calls).

## Analog and digital signals

A sine wave has **amplitude** (height), **frequency** (waves per second, in Hz) and **phase** (starting point). Period = 1/frequency. Example: 50 Hz has a period of 20 ms.

**Bandwidth** = highest − lowest frequency. Example: A signal from 300 to 3400 Hz has a bandwidth of 3100 Hz.

**Bit rate** is bits per second. **Baud rate** is signal changes per second. Bit rate = baud × log₂(levels). Example: 2400 baud with 16 levels: 9600 bps.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q88; [December 2024](../../previous-papers/sessions/december-2024.md) Q16; [June 2026](../../previous-papers/sessions/june-2026.md) Q131.

## Bandwidth, throughput and latency

**Bandwidth** is the width of the road, **throughput** is the traffic that really passes, and **latency** is the travel time.

**Latency** = propagation + transmission + queuing + processing.

**Worked example.** Send 1000 bytes over a 1 Mbps link of 2000 km (speed 2 × 10⁸ m/s). Transmission = 8000/10⁶ = 8 ms. Propagation = 2 × 10⁶/2 × 10⁸ = 10 ms. Total **18 ms**.

**Bandwidth-delay product** = bits that fill the pipe: 10⁶ × 0.01 = 10,000 bits.

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q35; [June 2023](../../previous-papers/sessions/june-2023.md) Q81.

## Line coding: digital data to digital signal

| Code | Rule |
|---|---|
| Unipolar | 1 = high, 0 = zero |
| NRZ-L | The level shows the bit |
| NRZ-I | A change means 1; no change means 0 |
| Manchester | A change in the middle of every bit; used in old Ethernet |
| Differential Manchester | Middle change for timing; a change at the start means 0 |
| AMI | 0 = zero; 1s alternate + and − |

**Problem:** a long run of the same bit loses the timing. Manchester solves it but needs twice the bandwidth. **4B/5B** and **scrambling** (B8ZS, HDB3) are other cures.

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q84.

## Analog to digital: PCM and delta modulation

```mermaid
flowchart LR
  V[Voice] --> S[Sample] --> Q[Quantise: round to a level] --> E[Encode in bits]
```

**Worked example.** Telephone voice up to 4000 Hz: 8000 samples per second × 8 bits = **64 kbps**.

Rounding causes **quantisation error**; more bits make it smaller, about 6 dB for each bit.

**Delta modulation** sends only one bit: up or down. Simple, but it can lag behind a fast signal.

## Digital to analog: ASK, FSK, PSK, QAM

| Method | Changes | Note |
|---|---|---|
| ASK | Height | Suffers from noise |
| FSK | Frequency | Needs more bandwidth |
| PSK | Phase | Better with noise |
| QAM | Height and phase | Most bits per change |

**Worked example.** 64-QAM: log₂ 64 = 6 bits per change. At 1 Mbaud: 6 Mbps.

**Baseband** sends the digital signal directly (Ethernet). **Broadband** moves it onto a carrier wave, so many can share the medium (cable TV).

## Multiplexing, worked

**FDM:** = 5 channels of 100 kHz with 10 kHz guard bands: 5 × 100 + 4 × 10 = 540 kHz.

**TDM:** = the T1 line: 24 voices × 8 bits + 1 framing bit = 193 bits, 8000 times a second = **1.544 Mbps**.

**Synchronous TDM** gives fixed turns, even to silent ones. **Statistical TDM** gives turns only to those with data, so it needs an address in each slot. **WDM** is FDM with light.

**Spread spectrum** uses more bandwidth for safety: **frequency hopping** (Bluetooth) and **direct sequence**.

## Transmission media

| Medium | Good | Weak |
|---|---|---|
| Twisted pair | Cheap, easy | Short distance, noise |
| Coaxial | Better shield | Thicker |
| Optical fibre | Huge bandwidth, no electrical noise | Cost, joining |
| Radio | Goes through walls | Interference |
| Microwave | Long links | Needs a clear line of sight |
| Infrared | Safe inside a room | Blocked by walls |

**Fibre:** light stays in by **total internal reflection**. **Single-mode** (one path, long distance) and **multimode** (many paths, shorter).

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q77.

## Transmission errors

**Attenuation:** the signal weakens; an **amplifier** or **repeater** helps. **Distortion:** the shape changes. **Noise:** unwanted signals (thermal, crosstalk, impulse).

**Worked example.** Power falls from 10 mW to 5 mW: 10 log₁₀(0.5) = −3 dB.

**Single-bit error:** one bit. **Burst error:** several near each other. **Handling:** detect and resend (**ARQ**), or send enough extra to repair (**forward error correction**).

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q110.

## Frequency and period

f = 1/T. Example: A period of 20 ms: f = 1/0.02 = **50 Hz** = 0.05 kHz.

| Unit | Seconds | Partner |
|---|---|---|
| ms | 10⁻³ | kHz |
| µs | 10⁻⁶ | MHz |
| ns | 10⁻⁹ | GHz |

**Noiseless channel (Nyquist):** = B = 4 kHz, 8 levels: 2 × 4000 × 3 = **24 kbps**.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q42; [November 2020](../../previous-papers/sessions/november-2020.md) Q34.

## RZ coding and choosing a line code

**RZ (return to zero):** the signal returns to 0 in the middle of each bit. It gives the timing, but needs three levels and more bandwidth.

| Problem | Meaning | Codes that avoid it |
|---|---|---|
| DC component | The average level is not 0 | Manchester, AMI |
| Lost timing | Long runs without a change | Manchester, RZ |

**Unipolar** uses one voltage level besides 0, has a DC part and loses timing. In **NRZ-I** a 1 **does** turn the signal over.

**PCM in full:** low-pass filter → sample → quantise → encode.

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q63; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q110, Q112, Q118.

## TDM speed, and baud in Manchester code

**Worked example.** Four channels of 50 kbps, joined by time division: output 200 kbps. If each slot holds 2 bits from each channel, a frame has 8 bits, and 25,000 frames pass each second.

**Manchester:** two signal pieces for each bit, so bit rate = **half** the baud rate.

**Used with light:** wavelength division. **Digital:** time division. **Analogue:** frequency division.

**Real throughput** = frames per second × bits per frame. Example: 6000 frames a minute of 5000 bits: 500,000 bps.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q56; [November 2021](../../previous-papers/sessions/november-2021.md) Q94, Q98; [December 2023](../../previous-papers/sessions/december-2023.md) Q33.

## How much bandwidth does a website need?

**Worked example.** 6000 users each ask for a page of 5000 bytes once a minute.

1. Requests a second: 6000/60 = 100.
2. Bits for each page: 5000 × 8 = 40,000.
3. Together: 100 × 40,000 = **4 Mbps**.

**Traps:** bytes against bits (× 8), and minutes against seconds (÷ 60).

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q49.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q42: Frequency for a period of 100 ms.

---

[Previous: Code generation and optimization](../unit-08/09-code-generation-and-optimization.md) · [Next: Networks and topologies](../unit-09/02-networks-and-topologies.md)
