# Computer basics and terminology

[Unit 8: Information and Communication Technology (ICT)](../08-ict.md)

**Syllabus covered:** ICT: general abbreviations and terminology.

## Learn

This unit will be easy for you as an engineer. The risk is in full forms and in simple definitions, so practise those.

### What is ICT?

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

### Memory

```mermaid
flowchart TD
  N0["Registers: fastest, smallest"] --> N1
  N1["Cache"] --> N2
  N2["RAM"] --> N3
  N3["SSD or hard disk"] --> N4
  N4["Cloud or tape: slowest, largest"]
```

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

### Number systems

| | Base | Digits | One digit = |
|---|---|---|---|
| Binary | 2 | 0, 1 | 1 bit |
| Octal | 8 | 0–7 | 3 bits |
| Decimal | 10 | 0–9 | – |
| Hexadecimal | 16 | 0–9, A–F | 4 bits |

*Example.* 45 = 101101₂ = 55₈ = 2D₁₆. More in [Data representation](../../paper-2/unit-02/04-data-representation.md).

**Codes:** ASCII (7 bits, 128 characters), Extended ASCII (8 bits), **Unicode** (all scripts; UTF-8 is the common form).

### Devices

| Input | Output | Both |
|---|---|---|
| Keyboard, mouse, scanner, microphone, webcam, OMR, OCR, MICR, bar code reader | Monitor, printer, plotter, speaker, projector | Touch screen, modem |

| | Reads | Where |
|---|---|---|
| OMR | Marks | Answer sheets |
| OCR | Printed letters | Scanned pages |
| MICR | Magnetic ink | Bank cheques |

**Printers:** *impact* (dot matrix, daisy wheel) and *non-impact* (inkjet, laser).

### Software

```mermaid
flowchart LR
  R["Software"] --> N0["System: operating system, drivers"]
  R --> N1["Application: Word, browser"]
  R --> N2["Utility: antivirus, backup"]
```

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

### Newer terms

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

### Full forms by group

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

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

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

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Memory units.* Match each unit with its size.

| | List I | | List II |
|---|---|---|---|
| **A** | 1 byte | **I** | 1024 bytes |
| **B** | 1 KB | **II** | 1024 KB |
| **C** | 1 MB | **III** | 8 bits |
| **D** | 1 nibble | **IV** | 4 bits |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-IV, B-I, C-III, D-II
- (C) A-III, B-I, C-II, D-IV
- (D) A-IV, B-III, C-II, D-I

<details><summary>Show answer</summary>

**(C)** A-III, B-I, C-II, D-IV

In networks and on disks, kilo often means 1000.

</details>

**Q2.** *Number system.* The binary form of decimal 45 is

- (A) 110101
- (B) 101101
- (C) 101011
- (D) 100101

<details><summary>Show answer</summary>

**(B)** 101101

32 + 8 + 4 + 1 = 45.

</details>

**Q3.** *Software.* Match each kind with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | System software | **I** | Operating system |
| **B** | Application software | **II** | Compiler |
| **C** | Utility | **III** | Word processor |
| **D** | Programming tool | **IV** | Virus scanner |

Options:

- (A) A-II, B-I, C-IV, D-III
- (B) A-III, B-I, C-IV, D-II
- (C) A-I, B-II, C-III, D-IV
- (D) A-I, B-III, C-IV, D-II

<details><summary>Show answer</summary>

**(D)** A-I, B-III, C-IV, D-II

Utilities look after the computer itself.

</details>

**Q4.** *Full forms.* Match each short form with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | ROM | **I** | Universal serial bus |
| **B** | CPU | **II** | Portable document format |
| **C** | USB | **III** | Central processing unit |
| **D** | PDF | **IV** | Read only memory |

Options:

- (A) A-IV, B-III, C-II, D-I
- (B) A-IV, B-III, C-I, D-II
- (C) A-I, B-IV, C-III, D-II
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(B)** A-IV, B-III, C-I, D-II

RAM is random access memory and loses its content without power.

</details>

**Q5.** *Input or output.* Which device is used for both input **and** output?

- (A) Touch screen
- (B) Mouse
- (C) Scanner
- (D) Printer

<details><summary>Show answer</summary>

**(A)** Touch screen

It shows a picture and accepts touches.

</details>
