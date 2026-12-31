# Security and virtual machines

[Unit 5: System Software and Operating System](../05-system-software-operating-system.md)

*Protection, access control, authentication, attacks, hypervisors*

**Exam weight:** 1 questions in 1 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

A building has guards (protection), a list of who may enter which room (access matrix), and thieves with tricks (threats). A computer is such a building.

### Words you need first

| Word | Meaning |
|---|---|
| **Domain** | a set of rights |
| **Access matrix** | who may do what |
| **Authentication** | proving who you are |
| **Malware** | harmful software |
| **Virtual machine** | a computer made by software |
| **Hypervisor** | the software that runs virtual machines |

### The whole picture

```mermaid
flowchart TD
A[App] --> G1[Guest system 1]
B[App] --> G2[Guest system 2]
G1 --> H[Hypervisor]
G2 --> H
H --> HW[Hardware]
```

### Protection and security

Protection is inner control: who may use what. Security also fights attackers from outside.

**Where it is used**

- **Rule:** give only the rights that are needed (least privilege)

### Access matrix and access control

Rows are users, columns are objects, cells are rights. Stored by column it is an access list; by row, a capability list.

**Picture it:** Access list: a guest list at the door. Capability: a key in your pocket.

**Advantages**

- **Access list:** easy to take rights back
- **Capability:** quick check

### Revocation of access rights

Taking rights back: at once or later, for all or some, for ever or for a time.

**Disadvantages and limits**

- Keys already given out are hard to collect

### Program threats

Virus: joins a program. Trojan: pretends to be useful. Logic bomb: waits for a condition. Trapdoor: a secret entrance. Buffer overflow: too much input breaks in.

**Where it is used**

- Install only from trusted places; check input lengths in your programs

### System and network threats

Worm: spreads alone. Port scanning: looks for open doors. Denial of service: blocks others with a flood.

**Where it is used**

- Close unused ports, update, watch the traffic

### Cryptography as a security tool

Encryption hides content, a hash shows changes, a signature shows who wrote it.

**Advantages**

- Protects data even if it is stolen

**Disadvantages and limits**

- If the key is lost, the data is lost

### User authentication

Something you know (password), have (phone), or are (fingerprint). Two together are much safer.

**Advantages**

- **Password:** cheap
- **Fingerprint:** nothing to remember

**Disadvantages and limits**

- **Password:** guessed or shared
- **Fingerprint:** cannot be changed if copied

> **Common mistake:** Store salted hashes and never the passwords.

### Security defences

Several walls: updates, firewall, antivirus, intrusion detection, logs, training.

**Disadvantages and limits**

- No wall is perfect, so use several and keep backups

### Virtual machines: the basics

Several complete computers on one real one.

**Main points**

- **Type 1:** directly on the hardware (servers)
- **Type 2:** as a program on an ordinary system (testing)

**Advantages**

- Separate, easy to copy and move
- Better use of hardware

**Disadvantages and limits**

- Some loss of speed
- If the host fails, all fail

**Where it is used**

- Cloud, trying software, old systems

## Learn

### The basics

**Protection** controls what each user or program may do inside the system. **Security** defends it from attackers. The goals are **CIA: confidentiality** (no secrets leak), **integrity** (no wrong changes) and **availability** (it works when needed).

**Authentication** checks who you are: something you know (password), have (phone) or are (fingerprint). Using two kinds is two-factor. **Authorization** decides what you may do.

**Access matrix:** rows are users, columns are files, cells are rights (read, write, run).

- **Access control list (ACL):** kept with the file: who may use it. A column of the matrix.
- **Capability list:** kept with the user: what they may use. A row of the matrix.

**Principle of least privilege:** give only the rights needed.

**Threats, for recognition:** a **virus** attaches to programs, a **worm** spreads by itself, a **Trojan horse** pretends to be useful, **ransomware** locks files for money, and **denial of service** floods a system. Defences: updates, antivirus, firewalls, backups, encryption.

**Virtual machine:** a complete computer made in software, so one real machine can run several systems.

- **Type 1 hypervisor** runs directly on the hardware (servers). **Type 2** runs on top of an OS (your laptop).
- **Para-virtualization:** the guest OS knows and cooperates. **Full virtualization:** it does not know.
- **Containers** share the host's kernel, so they are lighter than virtual machines.

**Worked example.** File permission rwxr-x--- in Linux: owner 7 (4+2+1), group 5 (4+1), others 0. Written as 750.

**Exam tip.** Salting adds random text to a password before hashing it, so equal passwords do not look equal.

**Quick check.** An ACL is stored with the file or with the user?

<details>
<summary>Show the answer</summary>

With the file.

</details>

### Access matrix, worked

| | File1 | File2 | Printer |
|---|---|---|---|
| **Asha** | read, write | read | print |
| **Ravi** | read | | print |

- **ACL of File1** (a column): Asha rw, Ravi r.
- **Capability list of Ravi** (a row): File1 r, Printer print.

Special rights: **copy** (pass a right on), **owner** (change the column), **control** (change a row).

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q17.

### Taking rights back

**Revocation** is easy with ACLs: change the list. With capabilities the rights are scattered. Ways: they expire and must be renewed, the file keeps back-pointers, or the capability points through a table that can be cut. Questions to ask: at once or later, for one or all users, for some or all rights, for a time or for ever.

### Program, system and network threats

```mermaid
flowchart LR
  R["Threats"] --> N0["Trojan horse: useful outside, harmful inside"]
  R --> N1["Virus: joins a file"]
  R --> N2["Worm: spreads by itself"]
  R --> N3["Denial of service: too many requests"]
```

| Threat | What it is | Defence |
|---|---|---|
| Trojan horse | Harmful program that looks useful | Install from trusted sources |
| Trap door | Hidden entry left by a programmer | Code review |
| Logic bomb | Waits for a date or event | Code review, monitoring |
| Buffer overflow | Input larger than its space | Length checks, safe languages |
| Virus | Attaches to files | Antivirus, updates |
| Worm | Spreads by itself over the network | Patches, firewall |
| Phishing | False message to steal passwords | Care, two-factor login |
| Denial of service | Too many requests | Filtering, rate limits |

### Passwords and user authentication

Systems store a **hash**, never the password. A random **salt** makes equal passwords look different. **One-time passwords** (OTP) work once. **Biometrics** use a finger or face. Two different kinds together make **two-factor** login. Two passwords are not two factors.

### Cryptography and defences

**Symmetric** encryption uses one key, **asymmetric** a pair. They are explained in [network security](../unit-09/06-network-security.md).

Defences work in layers: security policy, regular updates, firewall, antivirus, **intrusion detection** (**signature-based** finds known attacks, **anomaly-based** finds unusual behaviour), logs and backups.

### Virtual machines in detail

```mermaid
flowchart TD
  subgraph Type2[Type 2]
    G1[Guest OS] --> H1[Hypervisor app] --> O[Host OS] --> W1[Hardware]
  end
  subgraph Type1[Type 1]
    G2[Guest OS] --> H2[Hypervisor] --> W2[Hardware]
  end
```

- **Trap and emulate:** a guest's privileged instruction traps to the hypervisor, which does it safely.
- **Binary translation:** changes problem instructions on the fly.
- **Hardware help:** Intel VT-x and AMD-V.

**Benefits:** separation, several systems on one machine, easy copies (**snapshots**), and **live migration** to another machine while running.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Name the threat, defence or machine

Read what the program or person does.

**1.** A free game secretly sends your files to someone.

<details><summary>Show the working</summary>

- It looks useful but does harm.
- **Trojan horse**

</details>

**2.** Bad code joins itself to other programs and spreads when they run.

<details><summary>Show the working</summary>

- It needs a host program.
- **Virus**

</details>

**3.** A program copies itself over the network without help.

<details><summary>Show the working</summary>

- It needs no host program.
- **Worm**

</details>

**4.** Harmful code waits for a certain date.

<details><summary>Show the working</summary>

- It starts when a condition becomes true.
- **Logic bomb**

</details>

**5.** The programmer left a secret way to enter.

<details><summary>Show the working</summary>

- It goes round the normal checks.
- **Trap door (back door)**

</details>

**6.** Too much input runs over the end of an array and changes the return address.

<details><summary>Show the working</summary>

- The program must check the length of input.
- **Buffer overflow attack**

</details>

**7.** Thousands of machines flood one server.

<details><summary>Show the working</summary>

- It attacks availability.
- **Distributed denial of service (DDoS)**

</details>

**8.** A false bank page asks for your password.

<details><summary>Show the working</summary>

- It tricks the person, not the machine.
- **Phishing**

</details>

**9.** Someone acts as another user.

<details><summary>Show the working</summary>

- It breaks authentication.
- **Masquerading**

</details>

**10.** An old valid message is sent again to repeat a payment.

<details><summary>Show the working</summary>

- Time stamps or one-time numbers stop it.
- **Replay attack**

</details>

**11.** Password and then a code on your phone.

<details><summary>Show the working</summary>

- Something you know and something you have.
- **Two-factor authentication**

</details>

**12.** Random text is added to a password before hashing.

<details><summary>Show the working</summary>

- Two equal passwords then have different hashes.
- **Salt**

</details>

**13.** Each program gets only the rights it needs.

<details><summary>Show the working</summary>

- Damage stays small.
- **Principle of least privilege**

</details>

**14.** Rows are users, columns are files, and cells are rights.

<details><summary>Show the working</summary>

- It is a picture of all the rights.
- **Access matrix**

</details>

**15.** Each file has a list of who may do what.

<details><summary>Show the working</summary>

- It is one column of the matrix.
- **Access control list (ACL)**

</details>

**16.** Each user holds tickets that say what they may do.

<details><summary>Show the working</summary>

- It is one row of the matrix.
- **Capability list**

</details>

**17.** A VM manager runs straight on the hardware.

<details><summary>Show the working</summary>

- Examples are VMware ESXi and Xen.
- **Type 1 hypervisor**

</details>

**18.** A VM manager runs as a program on Windows.

<details><summary>Show the working</summary>

- VirtualBox is an example.
- **Type 2 hypervisor**

</details>

**19.** The guest OS is changed to work with the VM manager.

<details><summary>Show the working</summary>

- The guest knows that it is a guest.
- **Paravirtualisation**

</details>

**20.** A running VM moves to another server without stopping.

<details><summary>Show the working</summary>

- Memory pages are copied while it works.
- **Live migration**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Protection and the access matrix

**Start here.** *Protection* controls who inside the system may use what. *Security* defends against attackers. The first rule is **least privilege**: give only what the job needs.

| | File 1 | File 2 | Printer |
|---|---|---|---|
| **Teacher** | read, write | read | print |
| **Student** | read | – | print |

The matrix is mostly empty, so it is stored in one of two ways:

| | Access control list (ACL) | Capability list |
|---|---|---|
| Stored by | **Column**: with the object | **Row**: with the user |
| Easy question | Who can use File 1? | What can this user do? |
| Revocation | Easy | Hard: the tickets are spread out |
| Like | A guest list at the door | A key in the pocket |

Special rights: *copy*, *owner*, *control*, *switch* (change domain). Revocation can be immediate or delayed, selective or general, partial or total, temporary or permanent.

### Threats

| Program threat | Behaviour |
|---|---|
| Virus | Attaches to a program; needs a host |
| Worm | Spreads **by itself** through the network |
| Trojan horse | Looks useful, harms secretly |
| Trap door | A secret entry left by the programmer |
| Logic bomb | Acts when a condition comes true |
| Buffer overflow | Extra input overwrites the return address |
| Ransomware | Encrypts files and asks for money |

**System and network threats:** denial of service, port scanning, spoofing, man in the middle, replay.

**Defences:** bounds checks, non-executable stack, address randomisation (ASLR), updates, firewalls, intrusion detection (*signature* finds known attacks; *anomaly* finds unusual ones), audit logs.

### Cryptography and authentication

| | Symmetric | Asymmetric |
|---|---|---|
| Keys | One shared key | Public and private pair |
| Speed | Fast | Slow |
| Example | AES | RSA |

More is in [Unit 9](../09-data-communication-networks.md).

**Authentication** uses something you *know* (password), *have* (phone), *are* (fingerprint). Two different kinds make two-factor. **Passwords** are stored as salted, slow hashes (bcrypt, Argon2). The **salt** makes equal passwords look different and defeats ready-made tables.

**Orange Book classes (TCSEC):** D (least), C1, C2, B1, B2, B3, A1 (most).

### Virtual machines

**Start here.** One strong computer pretends to be several. Each guest believes that it has its own machine.

```mermaid
flowchart TD
  subgraph T1["Type 1: bare metal"]
    H1[Hardware] --> V1[Hypervisor] --> G1[Guest A]
    V1 --> G2[Guest B]
  end
  subgraph T2["Type 2: hosted"]
    H2[Hardware] --> O2[Host OS] --> V2[Hypervisor] --> G3[Guest]
  end
```

| Kind | Examples |
|---|---|
| Type 0 | In firmware: IBM LPARs |
| Type 1 | ESXi, Hyper-V, Xen |
| Type 2 | VirtualBox, VMware Workstation |
| Paravirtualisation | The guest is changed to cooperate |
| Programming environment | JVM, .NET CLR |
| Emulation | Another processor type; slow |

**How it works**

- **Trap-and-emulate:** a privileged instruction of the guest traps to the hypervisor.
- **Binary translation:** for instructions that do not trap.
- **Hardware help:** Intel VT-x, AMD-V, nested page tables.
- **Live migration:** copy memory while the guest runs, then only the changed pages, then switch.

**Containers** (Docker) share the host's kernel, so they are lighter but less isolated.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. A capability list corresponds to which part of the access matrix?
2. What is the difference between a virus and a worm?
3. Which hypervisor type needs a host OS?

<details>
<summary>Show answers</summary>

1. A **row**.
2. A worm spreads **without a host program**.
3. **Type 2**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Access list.* In an access matrix the rows are users and the columns are files. Storing it by **rows** gives

- (A) capability lists
- (B) log files
- (C) access control lists
- (D) page tables

<details><summary>Show answer</summary>

**(A)** capability lists

By columns, each file has its access control list.

</details>

**Q2.** *Threats.* Match each threat with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Trapdoor | **I** | A hidden entrance left by the programmer |
| **B** | Buffer overflow | **II** | Writing beyond the end of an array |
| **C** | Denial of service | **III** | Asking for a password under a false name |
| **D** | Phishing | **IV** | Flooding a server with requests |

Options:

- (A) A-I, B-III, C-II, D-IV
- (B) A-III, B-I, C-IV, D-II
- (C) A-II, B-IV, C-I, D-III
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(D)** A-I, B-II, C-IV, D-III

A buffer overflow can overwrite the return address.

</details>

**Q3.** *Passwords.* Which are good ideas?

- **A.** Store only a hash with a random salt
- **B.** Use a second factor, such as a code on the phone
- **C.** Send forgotten passwords by e-mail as plain text
- **D.** Slow down after several wrong tries

Options:

- (A) B and D only
- (B) A only
- (C) A, B and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

The salt makes ready-made tables of hashes useless.

</details>

**Q4.** *Virtual machines.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Type 1 hypervisor | **I** | The operating system inside |
| **B** | Type 2 hypervisor | **II** | Runs directly on the hardware |
| **C** | Guest | **III** | Runs as a program on an operating system |
| **D** | Paravirtualisation | **IV** | The guest knows that it is virtual |

Options:

- (A) A-II, B-I, C-IV, D-III
- (B) A-III, B-I, C-II, D-IV
- (C) A-II, B-I, C-III, D-IV
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(D)** A-II, B-III, C-I, D-IV

Containers share the kernel of the host and are lighter.

</details>

**Q5.** *Access rights.* Revoking a right is generally harder with capability lists than with access lists because

- (A) Capabilities cannot be protected
- (B) Access lists are kept with each user
- (C) Capabilities have no object names
- (D) Capabilities for one object are spread over many domains

<details><summary>Show answer</summary>

**(D)** An access list sits with the object, so one search finds the entry. Capabilities must be traced in each domain.

</details>

**Q6.** *User authentication.* The main purpose of adding a random salt to each password before hashing is to

- (A) Remove the need to protect the password file
- (B) Make the hash shorter
- (C) Make equal passwords give different hashes and defeat precomputed tables
- (D) Allow the system to recover a forgotten password

<details><summary>Show answer</summary>

**(C)** An attacker must attack each password separately. The salt is not secret and hashes still cannot be reversed.

</details>

## Past papers

1 question on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 17 |
