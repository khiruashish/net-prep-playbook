# Computer basics and terminology

[Back to Unit 8](../08-ict.md)

**Syllabus covered:** ICT: general abbreviations and terminology.

This unit will be easy for you as an engineer. The risk is in full forms and in simple definitions, so practise those.

## What is ICT?

**Start here.** ICT is every technology that helps to *create, store, process, send and share* information: from radio to a cloud service. IT is about processing; the C adds **communication**.

```mermaid
flowchart LR
  I[Input] --> P["CPU: control unit, ALU, registers"] --> O[Output]
  P <--> M["Main memory: RAM, ROM"]
  M <--> S[Secondary storage]
```

| Generation | Technology | Years (about) |
|---|---|---|
| 1 | Vacuum tube | 1940–56 |
| 2 | Transistor | 1956–63 |
| 3 | Integrated circuit | 1964–71 |
| 4 | Microprocessor (VLSI) | 1971 on |
| 5 | Artificial intelligence | Present and future |

## Memory

| | RAM | ROM |
|---|---|---|
| Power off | **Lost** (volatile) | Kept |
| Use | Working space | Start-up instructions |

| Kind | Point |
|---|---|
| SRAM | Fast, dear: cache |
| DRAM | Needs refresh: main memory |
| PROM | Written once |
| EPROM | Erased by ultraviolet light |
| EEPROM, flash | Erased by electricity: pen drive, SSD |

**Speed, fast to slow:** registers > cache > RAM > SSD > hard disk > optical disc > tape. Cost per bit follows the same order. **Virtual memory** uses the disk as if it were RAM.

| Unit | Size |
|---|---|
| Nibble | 4 bits |
| Byte | 8 bits |
| KB, MB, GB, TB, PB, EB, ZB, YB | Each 1,024 times the one before (in most exam questions) |

*Example.* 2 GB ÷ 4 MB = 2048 ÷ 4 = **512** files.

**Speed units:** Hz (clock), MIPS, FLOPS; data in **bits** per second. 100 Mbps moves 12.5 megabytes each second at best.

## Number systems

| | Base | Digits | One digit = |
|---|---|---|---|
| Binary | 2 | 0, 1 | 1 bit |
| Octal | 8 | 0–7 | 3 bits |
| Decimal | 10 | 0–9 | – |
| Hexadecimal | 16 | 0–9, A–F | 4 bits |

*Example.* 45 = 101101₂ = 55₈ = 2D₁₆. More in [Data representation](../../paper-2/unit-02/02-data-representation-arithmetic.md).

**Codes:** ASCII (7 bits, 128 characters), Extended ASCII (8 bits), **Unicode** (all scripts; UTF-8 is the common form).

## Devices

| Input | Output | Both |
|---|---|---|
| Keyboard, mouse, scanner, microphone, webcam, OMR, OCR, MICR, bar code reader | Monitor, printer, plotter, speaker, projector | Touch screen, modem |

| | Reads | Where |
|---|---|---|
| OMR | Marks | Answer sheets |
| OCR | Printed letters | Scanned pages |
| MICR | Magnetic ink | Bank cheques |

**Printers:** *impact* (dot matrix, daisy wheel) and *non-impact* (inkjet, laser).

## Software

| System | Application |
|---|---|
| Operating system, drivers, utilities, compilers | Word processor, browser, accounts |

| Licence | Price | Source code |
|---|---|---|
| Proprietary | Usually paid | Closed |
| Freeware | Free | Closed |
| Shareware | Free for a time | Closed |
| **Open source** | Often free | **Open** |

**File types:** .docx, .xlsx, .pptx; .pdf; .jpg, .png, .gif (pictures); .mp3, .wav (sound); .mp4 (video); .zip (compressed); .csv (table as text).

**Spreadsheet facts:** `=A1+B1` is relative; `=$A$1` is absolute. Shortcuts: Ctrl + C, V, X, Z, S, P, F.

## Newer terms

| Term | In one line |
|---|---|
| Artificial intelligence | Machines doing tasks that need human-like thinking |
| Machine learning | Learning from data |
| Generative AI | Makes new text, pictures, sound |
| Big data | Too large, fast or mixed for ordinary tools |
| Cloud | Computing as a rented service |
| Internet of Things | Objects that sense and connect |
| Blockchain | A shared record that is hard to change |
| AR, VR | Adds to the real world; replaces it |
| Quantum computing | Uses qubits |

## Full forms by group

| Hardware | | Network | |
|---|---|---|---|
| CPU | Central Processing Unit | LAN, MAN, WAN | Local, Metropolitan, Wide Area Network |
| ALU | Arithmetic Logic Unit | ISP | Internet Service Provider |
| RAM | Random Access Memory | HTTP(S) | HyperText Transfer Protocol (Secure) |
| ROM | Read Only Memory | HTML | HyperText Markup Language |
| BIOS | Basic Input Output System | URL | Uniform Resource Locator |
| USB | Universal Serial Bus | FTP | File Transfer Protocol |
| LCD | Liquid Crystal Display | DNS | Domain Name System |
| LED | Light Emitting Diode | TCP/IP | Transmission Control Protocol / Internet Protocol |
| SSD | Solid State Drive | VoIP | Voice over Internet Protocol |
| OMR | Optical Mark Recognition | VPN | Virtual Private Network |
| MICR | Magnetic Ink Character Recognition | WWW | World Wide Web |

## Check yourself

1. Which memory is erased by ultraviolet light?
2. How many bytes are in 4 KB?
3. Convert binary 11010 to decimal.
4. Is a compiler system or application software?

<details>
<summary>Show answers</summary>

1. **EPROM**.
2. **4,096**.
3. **26**.
4. **System software**.

</details>
