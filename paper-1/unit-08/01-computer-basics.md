# Computer basics and terminology

[Unit 8: Information and Communication Technology (ICT)](../08-ict.md)

**Syllabus covered:** ICT: general abbreviations and terminology.

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

A kitchen takes vegetables (input), cooks them (process), keeps some in the fridge (storage) and serves a dish (output). A computer does the same with data.

### Words you need first

| Word | Meaning |
|---|---|
| **Hardware** | parts you can touch |
| **Software** | instructions |
| **CPU** | the part that carries out instructions |
| **RAM** | quick working memory, lost when power goes |
| **ROM** | memory that keeps its content |
| **Bit** | 0 or 1 |
| **Byte** | 8 bits |

### The whole picture

```mermaid
flowchart LR
N0["Input"]
N1["Process in the CPU"]
N2["Output"]
N0 --> N1
N1 --> N2
```

### What ICT means

Information and Communication Technology: all tools that store, change and send information, from radio to smartphone.

**Advantages**

- Speed
- Reach
- Easy sharing

**Disadvantages and limits**

- **Digital divide:** not all have access
- Health and privacy risks

**Where it is used**

- Education, banking, health, government

### Types of computers: the basics

By working: analog measures, digital counts, hybrid does both. By size: micro, mini, mainframe, super. By purpose: general or special.

**Example:** A petrol pump measures the flow and calculates the price: hybrid.

**Where it is used**

- **Bank payments:** mainframe
- **Weather forecast:** supercomputer
- **Your work:** microcomputer

> **Common mistake:** A microcomputer is smaller than a minicomputer.

### Input and output devices

Input devices bring data in: keyboard, mouse, scanner, microphone. Output devices bring results out: monitor, printer, speaker.

**Where it is used**

- Choosing equipment for a classroom or an office

> **Common mistake:** A touch screen is both.

### Memory and storage

RAM is your desk: quick but cleared at the end of the day. A disk is your cupboard: slower but it keeps things.

**Main points**

- **Order of speed:** registers, cache, RAM, SSD, hard disk
- **Sizes:** KB, MB, GB, TB, each about a thousand times the last

**Advantages**

- **RAM:** fast
- **Disk:** large, keeps data

**Disadvantages and limits**

- **RAM:** empties when power goes
- **Disk:** slower

### Software: the basics

System software runs the machine (Windows, Linux, Android). Application software does your work (word processor, browser).

**Main points**

- **Open source:** anyone can see and change the code
- **Proprietary:** owned by a company

**Where it is used**

- System software runs the machine; application software does your work

### Number systems: the basics

Computers use base 2 because a switch has two states. Base 8 and base 16 are short ways to write base 2.

**Example:** 1101 in base 2 = 8 + 4 + 0 + 1 = 13.

**Where it is used**

- Colours, addresses, machine code

### Common abbreviations

Learn the full form together with the use.

**Main points**

- **URL:** address of a page
- **HTTP:** rules for sending pages
- **PDF:** fixed-layout file
- **OCR:** turns a picture of text into text
- **GPS:** finds position
- **USB:** connects devices

**Advantages**

- Easy marks if you learn a few each day

### Security words

A virus joins a file, a worm spreads alone, phishing tricks you into giving secrets, and a firewall checks traffic.

**Where it is used**

- Strong passwords, updates, backups and care with links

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

### Types of computers

Computers are grouped in three ways: by **how they work**, by **size and power**, and by **purpose**.

```mermaid
flowchart LR
  C["Computers"] --> W["By working"]
  C --> S["By size"]
  C --> P["By purpose"]
  W --> W1["Analog, digital, hybrid"]
  S --> S1["Micro, mini, mainframe, super"]
  P --> P1["General, special"]
```

**1. By how they work**

| | Analog | Digital | Hybrid |
|---|---|---|---|
| Handles | Values that change smoothly: speed, pressure, temperature | Separate values, 0 and 1 | Both |
| Main job | **Measures** | **Counts** and calculates | Measures, then calculates |
| Accuracy | Lower | High | High |
| Memory | Little or none | Large | Yes |
| Examples | Needle speedometer, slide rule | Laptop, phone, calculator | Patient monitor in a hospital, petrol pump, flight simulator, factory process control |

*Picture it.* A clock with moving hands shows time smoothly: analog. A clock with number digits jumps from 10:41 to 10:42: digital.

*Hybrid example.* A hospital monitor picks up the heartbeat as a smooth signal, changes it to numbers, and sounds an alarm if the rate is unsafe.

**2. By size and power**

| Type | Users | Where it is used | Examples |
|---|---|---|---|
| **Microcomputer** (personal computer) | Usually one | Home, office, classroom | Desktop, laptop, tablet, phone |
| **Minicomputer** (midrange) | Tens to a few hundred | Small and medium firms, laboratories | DEC PDP-8 and PDP-11, IBM AS/400 |
| **Mainframe** | Thousands at the same time | Banks, railway booking, insurance, census | IBM Z series |
| **Supercomputer** | A few very large jobs | Weather forecast, space, nuclear and medical research | PARAM (India, C-DAC), Cray, Frontier |

**Order of power:** micro < mini < mainframe < super.

**Mainframe or supercomputer?** A mainframe does **very many small jobs** together, such as bank payments. A supercomputer does **one huge calculation** as fast as possible. Its speed is given in **FLOPS** (floating-point operations per second); a mainframe's is often given in **MIPS** (million instructions per second).

**Other names you will meet**

- **Workstation:** a strong single-user computer for design, engineering and film work.
- **Server:** a computer that gives a service (files, web pages, mail) to other computers.
- **Embedded computer:** a small computer inside another machine, such as a washing machine or a car.

**3. By purpose**

- **General purpose:** does many jobs when you change the program, like a laptop.
- **Special purpose:** made for one job, like a cash machine or a traffic-light controller. It is quick at that job but cannot easily do another.

**Exam trap.** "Mini" does not mean the smallest. A **micro**computer is smaller than a **mini**computer.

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

*Example.* 45 = 101101₂ = 55₈ = 2D₁₆. All the methods and shortcuts, with examples: [Number system conversions](../../paper-2/unit-02/13-number-system-conversions.md).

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

**Q6.** *Types of computers.* Match each computer with its use.

| List I | List II |
|---|---|
| A. Supercomputer | I. One person’s daily work |
| B. Mainframe | II. Weather forecast |
| C. Microcomputer | III. Lakhs of bank payments a day |
| D. Embedded computer | IV. Inside a washing machine |

Options:

- (A) A-II, B-III, C-I, D-IV
- (B) A-III, B-II, C-I, D-IV
- (C) A-II, B-I, C-III, D-IV
- (D) A-IV, B-III, C-I, D-II

<details><summary>Show answer</summary>

**(A)** A-II, B-III, C-I, D-IV

One huge calculation needs a supercomputer; very many small jobs need a mainframe.

</details>

**Q7.** *Hybrid.* A machine measures blood pressure as a smooth signal, changes it to digits and stores the readings. It is best described as

- (A) An analog computer
- (B) A digital computer
- (C) A hybrid computer
- (D) A mainframe

<details><summary>Show answer</summary>

**(C)** A hybrid computer

It joins the measuring part of an analog computer with the calculating and storing part of a digital one.

</details>

**Q8.** *Order.* Which list goes from least to most powerful?

- (A) Mini, micro, mainframe, super
- (B) Micro, mini, mainframe, super
- (C) Micro, mainframe, mini, super
- (D) Micro, mini, super, mainframe

<details><summary>Show answer</summary>

**(B)** Micro, mini, mainframe, super

Micro is smaller than mini, although "mini" sounds small.

</details>

**Q9.** *Speed unit.* The speed of a supercomputer is usually given in

- (A) DPI
- (B) FLOPS
- (C) Baud
- (D) RPM

<details><summary>Show answer</summary>

**(B)** FLOPS

FLOPS counts floating-point operations per second. DPI is for printers, baud for signals and RPM for disks.

</details>
