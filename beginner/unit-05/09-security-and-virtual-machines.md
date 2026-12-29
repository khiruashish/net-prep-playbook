# Security and virtual machines

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*Protection, access control, authentication, attacks, hypervisors*

**In this lesson:** the basics; Access matrix, worked; Taking rights back; Program, system and network threats; Passwords and user authentication; Cryptography and defences; Virtual machines in detail.

**Exam weight:** 1 questions in 1 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## Access matrix, worked

| | File1 | File2 | Printer |
|---|---|---|---|
| **Asha** | read, write | read | print |
| **Ravi** | read | | print |

- **ACL of File1** (a column): Asha rw, Ravi r.
- **Capability list of Ravi** (a row): File1 r, Printer print.

Special rights: **copy** (pass a right on), **owner** (change the column), **control** (change a row).

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q17.

## Taking rights back

**Revocation** is easy with ACLs: change the list. With capabilities the rights are scattered. Ways: they expire and must be renewed, the file keeps back-pointers, or the capability points through a table that can be cut. Questions to ask: at once or later, for one or all users, for some or all rights, for a time or for ever.

## Program, system and network threats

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

## Passwords and user authentication

Systems store a **hash**, never the password. A random **salt** makes equal passwords look different. **One-time passwords** (OTP) work once. **Biometrics** use a finger or face. Two different kinds together make **two-factor** login. Two passwords are not two factors.

## Cryptography and defences

**Symmetric** encryption uses one key, **asymmetric** a pair. They are explained in [network security](../unit-09/06-network-security.md).

Defences work in layers: security policy, regular updates, firewall, antivirus, **intrusion detection** (**signature-based** finds known attacks, **anomaly-based** finds unusual behaviour), logs and backups.

## Virtual machines in detail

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

---

[Previous: Storage and files](../unit-05/08-storage-and-files.md) · [Next: Linux and Windows](../unit-05/10-linux-and-windows.md)
