# Data communication

[Back to Unit 9](../09-data-communication-networks.md)

**Syllabus covered:** components; simplex, half and full duplex; analog and digital signals; noiseless and noisy channels; bandwidth, throughput and latency; digital and analog transmission; encoding and modulation; broadband and baseband; multiplexing; media; transmission errors and their handling.

## Components and direction

**Start here.** Posting a letter needs a sender, a receiver, a message, a road and a shared language. Data communication has the same five parts: **sender, receiver, message, medium, protocol**.

| Mode | Direction | Example |
|---|---|---|
| Simplex | One way only | Keyboard, radio broadcast |
| Half duplex | Both, one at a time | Walkie-talkie |
| Full duplex | Both at once | Telephone |

## Signals

Analog is smooth; digital has steps. **Frequency** = 1/period. **Bandwidth** = highest − lowest frequency.

A digital signal has L levels. Bits per level = log₂ L. **Bit rate** = bits per second. **Baud rate** = signal changes per second.

> Bit rate = baud rate × bits per signal element

*Example.* 16-QAM has 4 bits per symbol. At 2,400 baud: **9,600 bps**.

## How fast can a channel be?

| Channel | Formula | Name |
|---|---|---|
| Noiseless | C = 2B log₂ L | Nyquist |
| Noisy | C = B log₂(1 + S/N) | Shannon |

**Worked example.** B = 3,000 Hz.

- Noiseless with 4 levels: 2 × 3000 × 2 = **12,000 bps**.
- S/N of 30 dB: 30 = 10 log₁₀(S/N), so S/N = 1,000. C = 3000 × log₂ 1001 ≈ **29,900 bps**.

**Method:** Shannon gives the upper limit; then Nyquist gives the levels needed. **Trap:** change decibels to a ratio before using Shannon.

**Decibels:** 3 dB lost means half the power. 10 dB means a tenth.

## Delay

**Start here.** A highway: *bandwidth* is the number of lanes, *throughput* the cars that really pass, *latency* the travel time.

> Latency = transmission + propagation + queuing + processing

- **Transmission** = size ÷ rate: time to push all bits out.
- **Propagation** = distance ÷ speed: time for one bit to travel.

**Worked example.** 1,000 bytes, 1 Mbps, 2,000 km at 2 × 10⁸ m/s. Transmission = 8000/10⁶ = **8 ms**. Propagation = 2 × 10⁶/(2 × 10⁸) = **10 ms**.

**Bandwidth × delay** = bits that fill the pipe: 10⁶ × 0.01 = 10,000 bits.

## Four conversions

```mermaid
flowchart TD
  DD["Digital data → digital signal: line coding"]
  AD["Analog data → digital signal: PCM, delta"]
  DA["Digital data → analog signal: ASK, FSK, PSK, QAM"]
  AA["Analog data → analog signal: AM, FM, PM"]
```

### Line coding

| Code | 0 | 1 | Clock inside? |
|---|---|---|---|
| NRZ-L | One level | Other level | No |
| NRZ-I | No change | Change | Only for 1s |
| RZ | Returns to zero in the middle of the bit | | Yes; 3 levels |
| **Manchester** | One direction of mid-bit change | The other | **Yes** |
| Differential Manchester | Change at the start | No change at the start | Yes |
| AMI | Zero | + and − in turn | Problem with long 0s |

Manchester needs **twice** the baud of NRZ. Classic 10 Mbps Ethernet used it. **4B/5B** sends 5 bits for 4, so that there are never too many 0s; **scrambling** (B8ZS, HDB3) replaces long runs of zeros.

### PCM

Sample → quantise → encode. **Nyquist sampling:** at least **2 × the highest frequency**. Voice to 4,000 Hz: 8,000 samples × 8 bits = **64 kbps**. Each extra bit improves the signal-to-noise ratio by about 6 dB: 6.02n + 1.76.

**Delta modulation** sends only "up" or "down": 1 bit per sample.

### Digital to analog

| Method | Changes | Note |
|---|---|---|
| ASK | Amplitude | Sensitive to noise |
| FSK | Frequency | More bandwidth |
| PSK | Phase | Strong; QPSK has 2 bits |
| QAM | Amplitude and phase | 64-QAM: 6 bits |

**Baseband** sends the digital signal itself and uses the whole cable. **Broadband** modulates onto carriers, so many channels share the medium.

## Multiplexing

| | Share by | Example |
|---|---|---|
| FDM | Frequency, with guard bands | Radio |
| WDM | Wavelength of light | Fibre |
| Synchronous TDM | Fixed time slots; empty ones are wasted | T1 |
| Statistical TDM | Slots on demand; needs addresses | Packet links |
| CDM | Codes | CDMA |

**T1:** 24 channels × 8 bits + 1 = 193 bits per frame × 8,000 = **1.544 Mbps**. **E1:** 32 × 8 × 8,000 = **2.048 Mbps**.

**Spread spectrum:** FHSS hops between frequencies; DSSS sends each bit as many *chips*.

## Media

| Guided | Point |
|---|---|
| Twisted pair | Cheap; the twist cancels noise |
| Coaxial | Better shielding; cable TV |
| **Optical fibre** | Light by *total internal reflection*; very fast, no electrical noise |

Fibre: *multimode* (LED, short) and *single-mode* (laser, long distance).

| Unguided | Point |
|---|---|
| Radio | All directions, passes walls |
| Microwave | Line of sight |
| Infrared | Short, does not pass walls |

## Errors

**Impairments:** attenuation (weaker), distortion (parts arrive at different times), noise (thermal, induced, crosstalk, impulse).

*Single-bit* error: one bit. *Burst* error of length n: from the first to the last wrong bit is n bits.

| Method | Finds |
|---|---|
| Parity | Any odd number of errors |
| 2-D parity | All errors of up to 3 bits; corrects 1 |
| Checksum | Most; used in IP, TCP, UDP |
| **CRC** | All bursts up to the length of the check |

### CRC worked example

Data 1101, generator 1011 (degree 3, so add 000). Divide 1101000 by 1011 using XOR:

```text
1101000
1011        -> 0110000
 1011       -> 0011100
  1011      -> 0001010
   1011     -> 0000001
```

The remainder is **001**, so send **1101001**. The receiver divides again, and remainder 0 means "no error found". A generator with the factor x + 1 finds all odd errors.

**Internet checksum:** add the 16-bit words, add the carry back in, complement.

**After detection:** ask again (**ARQ**), or correct at the receiver (**FEC**, such as a Hamming code: see [Data representation](../unit-02/02-data-representation-arithmetic.md)).

## Check yourself

1. How many levels are needed for 24 kbps over a noiseless 4 kHz channel?
2. S/N is 63 and B is 1 MHz. Find the capacity.
3. A signal is 20 Hz to 20 kHz, 16 bits per sample, one channel. Find the least bit rate.
4. What is the baud rate of 64-QAM at 36 Mbps?

<details>
<summary>Show answers</summary>

1. **8**. 24 = 2 × 4 × 3 bits.
2. **6 Mbps**.
3. **640 kbps**. 40,000 × 16.
4. **6 Mbaud**.

</details>
