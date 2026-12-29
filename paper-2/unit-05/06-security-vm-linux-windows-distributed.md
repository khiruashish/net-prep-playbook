# Security, virtual machines, Linux, Windows and distributed systems

[Back to Unit 5](../05-system-software-operating-system.md)

**Syllabus covered:** protection; access matrix; access control; revocation; program, system and network threats; cryptography; authentication; defences; virtual machines; Linux; Windows; distributed systems.

## Protection and the access matrix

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

## Threats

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

## Cryptography and authentication

| | Symmetric | Asymmetric |
|---|---|---|
| Keys | One shared key | Public and private pair |
| Speed | Fast | Slow |
| Example | AES | RSA |

More is in [Unit 9](../09-data-communication-networks.md).

**Authentication** uses something you *know* (password), *have* (phone), *are* (fingerprint). Two different kinds make two-factor. **Passwords** are stored as salted, slow hashes (bcrypt, Argon2). The **salt** makes equal passwords look different and defeats ready-made tables.

**Orange Book classes (TCSEC):** D (least), C1, C2, B1, B2, B3, A1 (most).

## Virtual machines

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

## Linux

| Area | Point |
|---|---|
| Design | Multiuser, Unix-like, speed and standards (POSIX) |
| Kernel | Monolithic with **loadable modules** |
| Processes | fork, exec; `clone()` makes threads that share chosen parts |
| Scheduling | Completely Fair Scheduler: least *virtual run time* first, red-black tree. Newer kernels (from 6.6) use EEVDF |
| Memory | Buddy system, slab; demand paging |
| Files | Virtual File System over ext4 and others; ext3 and ext4 have a journal; `/proc` shows kernel data |
| I/O | Block, character and network devices |
| IPC | Signals, pipes, shared memory, semaphores, sockets |
| Network | Socket layer, protocols, drivers |

**VFS objects:** inode (a file), file (an open file), superblock (a file system), dentry (a name in a path).

## Windows

| Area | Point |
|---|---|
| Design | Security, reliability, compatibility, portability |
| HAL | Hides hardware differences |
| Kernel | Thread scheduling with **32 priorities**: 16 to 31 real-time, 1 to 15 variable, 0 for memory |
| Executive | Object, memory, process, I/O and security managers; local procedure calls |
| Terminal services, fast user switching | Several users have sessions on one machine |
| **NTFS** | Master File Table, journal, access control lists, compression, encryption |
| Registry | Central configuration store |
| Network | SMB file sharing, domains, Active Directory |

## Distributed systems

**Start here.** Many independent computers work together and look like one. Reasons: sharing, speed, reliability, communication.

| | Network OS | Distributed OS |
|---|---|---|
| User sees | Several machines; logs in to each | One system |
| Example | Remote login, file transfer | Data, computation or process migration done by the system |

**Design issues:** transparency, scalability, fault tolerance, no global clock.

**Robustness:** *detect* a failure by heartbeat, *reconfigure* routes and roles, *recover* and rejoin. A missing heartbeat cannot tell a dead site from a broken link.

### Order without a clock

**Lamport:** add 1 at each event; on receiving a message, take max(own, received) + 1.

```mermaid
sequenceDiagram
  participant P as P
  participant Q as Q
  Note over P: 1
  P->>Q: message sent at 2
  Note over Q: had 1, now max(1, 2) + 1 = 3
  Q->>P: message sent at 4
  Note over P: max(2, 4) + 1 = 5
```

If a happened before b, then L(a) < L(b). The reverse is not certain; *vector clocks* give it.

**Mutual exclusion, messages per entry:** centralised 3; Ricart-Agrawala 2(n − 1); token ring 1 or more. **Election:** *bully* (the highest number wins) and *ring*.

### Distributed file systems

| | NFS | AFS |
|---|---|---|
| Server | Stateless (up to version 3) | Remembers callbacks |
| Client cache | Blocks | Whole files |

*Location transparency:* the name does not show the place. *Location independence:* the name stays even if the file moves. A **stateless** server recovers easily; a **stateful** one is faster.

## Check yourself

1. A capability list corresponds to which part of the access matrix?
2. What is the difference between a virus and a worm?
3. Which hypervisor type needs a host OS?
4. Lamport clock of Q is 7. It receives a message stamped 4. What is the new value?

<details>
<summary>Show answers</summary>

1. A **row**.
2. A worm spreads **without a host program**.
3. **Type 2**.
4. **8**.

</details>
