# Network security

[Unit 9: Data Communication and Computer Networks](../09-data-communication-networks.md)

*Keeping messages private: attacks, encryption, RSA, digital signatures, firewalls*

**Exam weight:** 28 questions in 13 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

**Goals:** confidentiality, integrity, authentication, **non-repudiation** (the sender cannot deny it).

**Attacks:** **passive** (only listening) and **active** (changing, pretending, replaying, flooding).

**Encryption** turns **plaintext** into **ciphertext** using a **key**.

- **Symmetric (one shared key):** fast. **DES** (56-bit key, 64-bit block, 16 rounds, now unsafe), **AES** (128-bit block; 128, 192 or 256-bit key; 10, 12 or 14 rounds). The problem is sharing the key safely.
- **Asymmetric (two keys):** a **public** key anyone may know and a **private** key you keep. Slower. **RSA**, **ECC**. **Diffie-Hellman** lets two people agree on a key in public.

**Worked example.** Caesar cipher, shift 3: CAT becomes FDW.

**Worked example.** Small RSA: p = 3, q = 11, n = 33, φ = 2 × 10 = 20. Choose e = 3; d = 7 because 3 × 7 = 21 = 1 (mod 20). Encrypt 4: 4³ = 64 mod 33 = 31. Decrypt: 31⁷ mod 33 = 4.

**Which key?** For secrecy, lock with the **receiver's public** key. For a **digital signature**, sign with the **sender's private** key, and anyone checks with the sender's public key.

**Hash function:** makes a short fixed fingerprint of a message. It cannot be reversed. SHA-256; MD5 is no longer safe.

**Certificate:** a trusted authority confirms whose public key it is. **TLS** protects HTTPS, **IPsec** protects the IP layer, and a **VPN** makes a private path over the internet.

**Firewall:** allows or blocks traffic by rules. **Packet filter**, **stateful**, **application proxy**.

**Exam tip.** A signature gives authentication, integrity and non-repudiation, but not secrecy.

**Quick check.** A sends a secret to B. Whose key encrypts it?

<details>
<summary>Show the answer</summary>

B's public key.

</details>

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q25; [November 2021](../../previous-papers/2021.md?id=november-2021) Q97; [June 2025](../../previous-papers/2025.md?id=june-2025) Q12.

### Goals and kinds of attack

```mermaid
flowchart LR
  R["Security goals"] --> N0["Confidentiality: only the right people read"]
  R --> N1["Integrity: nobody changes it"]
  R --> N2["Availability: it works when needed"]
```

| Goal | Attack that breaks it |
|---|---|
| Confidentiality | Reading secretly (snooping), traffic analysis |
| Integrity | Changing, replaying, pretending |
| Availability | Denial of service |

**Passive** attacks are hard to notice but can be prevented with encryption. **Active** attacks are hard to prevent but can be noticed.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q79.

### Malware

**Virus** needs a host file. **Worm** travels alone. **Trojan** pretends to be useful. **Ransomware** locks files. **Spyware** watches. **Rootkit** hides itself. **Botnet** is an army of infected machines controlled by someone else. Defence: updates, antivirus, backups, and care with attachments.

### Old ciphers and steganography

**Substitution** changes letters. **Transposition** changes their order.

**Worked example.** **Vigenère**, key AB: HELLO with shifts 0, 1, 0, 1, 0 gives HFLMO.

**Worked example.** **Rail fence** with 2 rows: HELLO → H L O / E L → HLOEL.

**One-time pad:** a random key as long as the message, used once. It cannot be broken, but sharing the key is hard.

**Steganography** hides that a message exists, for example in the last bits of a picture. **Cryptography** hides the meaning, not the message.

### Secret-key algorithms: DES and AES

```mermaid
flowchart TD
  A["Message"] -->|"shared secret key"| B["Cipher text"]
  B -->|"the same key"| C["Message"]
```

| | DES | 3DES | AES |
|---|---|---|---|
| Block | 64 | 64 | 128 |
| Key | 56 | 112 or 168 | 128, 192, 256 |
| Rounds | 16 | 48 | 10, 12, 14 |
| Structure | Feistel | Feistel | Substitution-permutation |

An **AES round** has SubBytes, ShiftRows, MixColumns and AddRoundKey. The last round leaves out MixColumns.

**Modes:** **ECB** (equal blocks look equal; weak), **CBC** (each block mixed with the one before), **CTR** (uses a counter; can run in parallel).

**Worked example.** n people, each pair with its own secret key: n(n − 1)/2 keys. For 100 people 4950. With public keys only 200.

**Asked in:** [June 2025](../../previous-papers/2025.md?id=june-2025) Q78.

### Public-key algorithms: RSA and Diffie-Hellman

**RSA steps:** choose primes p, q; n = pq; φ = (p − 1)(q − 1); choose e with no common factor with φ; find d with ed = 1 mod φ. Encrypt c = mᵉ mod n. Decrypt m = cᵈ mod n.

```mermaid
flowchart TD
  A["Message"] -->|"receiver's public key"| B["Cipher text"]
  B -->|"receiver's private key"| C["Message"]
```

**Worked example.** p = 5, q = 11: n = 55, φ = 40. e = 3, d = 27 (81 = 2 × 40 + 1). m = 2: c = 8. Back: 8²⁷ mod 55 = 2.

**Diffie-Hellman:** agree on p = 23, g = 5 in public. Asha picks 6 and sends 5⁶ mod 23 = 8. Ravi picks 15 and sends 5¹⁵ mod 23 = 19. Asha: 19⁶ mod 23 = 2. Ravi: 8¹⁵ mod 23 = 2. Both have the secret **2**. It has no proof of identity, so a **man in the middle** is possible without signatures.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q32; [September 2022](../../previous-papers/2022.md?id=september-2022) Q18; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q84.

### Hash functions and digital signatures

A good hash: any size in, fixed size out; one way; no two messages found with the same hash. SHA-1 gives 160 bits, SHA-256 gives 256.

```mermaid
flowchart LR
  M[Message] --> H[Hash] --> S[Sign with my private key] --> X[Send with the message]
  X --> V[Receiver checks with my public key]
```

We sign the hash, not the whole message, because it is short. A **MAC** uses a shared secret key: it proves the message is unchanged, but not to a third person.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q54; [December 2023](../../previous-papers/2023.md?id=december-2023) Q20.

### VPN, IPsec and TLS

A **VPN** makes a private tunnel through the public internet. **IPsec** has **AH** (checks who and whether changed) and **ESP** (also encrypts). **Transport mode** protects only the data; **tunnel mode** protects the whole packet and is used for VPNs.

**TLS** (in HTTPS): agree on methods, check the server's certificate, make a shared key, then use fast symmetric encryption.

### Firewalls

```mermaid
flowchart TD
  N0["Internet"] --> N1
  N1["Firewall: checks each packet"] --> N2
  N2["Allowed? Pass"] --> N3
  N3["Else drop"] --> N4
  N4["Inside network"]
```

| Type | Looks at | Layer |
|---|---|---|
| Packet filter | Addresses and ports of each packet | 3 and 4 |
| Stateful | Also whether it belongs to an open connection | 3 and 4 |
| Application proxy | The content itself | 7 |

A small list of rules:

| Rule | From | To port | Do |
|---|---|---|---|
| 1 | Anyone | 443 | Allow |
| 2 | Office network | 22 | Allow |
| 3 | Anyone | Any | Block |

Rules are read from the top, and the first match wins. A **DMZ** is a middle zone for public servers. A firewall cannot stop an attack that starts inside.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q66; [November 2020](../../previous-papers/2020.md?id=november-2020) Q60; [December 2024](../../previous-papers/2024.md?id=december-2024) Q52.

### Block ciphers at a glance

| Cipher | Block | Key | Rounds |
|---|---|---|---|
| DES | 64 | 56 (written as 64) | 16 |
| IDEA | 64 | 128 | 8.5 |
| Blowfish | 64 | 32 to 448 | 16 |
| RC5 | 32, 64, 128 | 0 to 2040 | 0 to 255 |
| AES | 128 | 128, 192, 256 | 10, 12, 14 |

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q45.

### Caesar and columnar transposition, worked

**Caesar, decrypt:** go back by the key. Example: KHOOR with key 3: H E L L O.

**Columnar transposition:** write in rows, read by columns in the order of the key. Example: MEET ME NOW, key 3 1 2:

```text
key  3 1 2
     M E E
     T M E
     N O W
```

Read column 1 (E M O), 2 (E E W), 3 (M T N): **EMOEEWMTN**. The letters are the same, only their order changed.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q48, Q50; [November 2020](../../previous-papers/2020.md?id=november-2020) Q89.

### Challenge and response

To prove that you know a secret without sending it: the **verifier** sends a fresh random number (a **nonce**). You, the **claimant**, encrypt or hash it with the secret and send the answer back. A listener cannot use it again, because the next number will differ.

**RSA relation to remember:** e × d ≡ 1 mod φ(n), C = Mᵉ mod n, M = Cᵈ mod n.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q29; [July 2018](../../previous-papers/july-2018-paper-2.md) Q47.

### Speed of the two kinds of keys; IP spoofing

**Public-key** methods are much **slower**, because they calculate with very large numbers. So real systems use them only to agree on a key, then switch to AES.

**IP spoofing:** sending packets with a false source address. **Defence:** routers drop packets whose source cannot come from that side (**ingress filtering**).

**Signing:** signature = Mᵈ mod n with **my** private key; anyone checks with e. Example: p = 3, q = 11, e = 3, d = 7. Sign 2: 2⁷ mod 33 = 29. Check: 29³ mod 33 = 2.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q90; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q113.

### Inside one DES round; key lengths; cipher kinds

**The DES function:** widen 32 bits to 48 (expansion) → XOR with the round key → S-boxes (48 to 32) → straight permutation.

| Method | Key in bits |
|---|---|
| DES | 56 |
| Triple DES | 112 or 168 |
| AES | 128, 192, 256 |
| IDEA | 128 |
| Blowfish | 32 to 448 |
| RSA | 1024 and more (2048 today) |

**Monoalphabetic:** a letter always becomes the same letter. **Polyalphabetic:** it changes with the position. **Stream cipher:** bit by bit. **CFB mode** turns a block cipher into a self-synchronising stream cipher.

**Secret keys for everyone:** n people need n(n − 1)/2. Example: 8 people: 28.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q61, Q90; [December 2019](../../previous-papers/2019.md?id=december-2019) Q90; [September 2022](../../previous-papers/2022.md?id=september-2022) Q45, Q82; [December 2023](../../previous-papers/2023.md?id=december-2023) Q74.

### The five modes of a block cipher

| Mode | Idea | Note |
|---|---|---|
| ECB (codebook) | Each block alone | Equal blocks look equal: unsafe |
| CBC | Mixes each block with the coded block before it | Needs a starting value |
| CFB | Works like a stream, feeds back the **coded text** | Repairs itself after an error |
| OFB | Works like a stream, feeds back the **key stream** | A wrong bit harms only one bit |
| CTR | Codes a counter for every block | Blocks can be done in parallel |

**Attacks on the way:** **sniffing** (reading along), **spoofing** (false sender address), **man-in-the-middle** (sitting between two people and changing messages), **replay** (sending an old message again).

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q89; [September 2022](../../previous-papers/2022.md?id=september-2022) Q45.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Security goals

**CIA:** confidentiality, integrity, availability. Also authentication and non-repudiation.

| | Passive attack | Active attack |
|---|---|---|
| Does | Listens | Changes, forges, blocks |
| Example | Traffic analysis | Replay, denial of service |
| Best defence | Prevent | Detect and recover |

**Malware** types are explained in [Unit 5](../unit-05/09-security-and-virtual-machines.md).

**Cryptography** hides the *meaning*. **Steganography** hides the *existence*, for example in the lowest bits of a picture.

### Secret-key cryptography

One key for both sides. For n people, **n(n − 1)/2** keys.

| Classic cipher | Example |
|---|---|
| Caesar (+3) | CAT → FDW |
| Vigenère | A different shift for each letter |
| Transposition | Change the order, keep the letters |
| One-time pad | Unbreakable if the key is random, as long as the text, and used once |

| | Block | Key | Rounds |
|---|---|---|---|
| DES | 64 | 56 | 16 (Feistel) |
| 3DES | 64 | 112 or 168 | 48 |
| **AES** | **128** | 128, 192, 256 | 10, 12, 14 (not Feistel) |

**Modes:** ECB (equal blocks look equal: weak), CBC (chained), CFB, OFB, CTR (parallel), GCM (also checks integrity). Stream ciphers: RC4 (broken), ChaCha20.

### Public-key cryptography

**Start here.** Give everybody an open padlock, and keep the only key. Anyone can lock a box for you; only you can open it.

| Aim | Use |
|---|---|
| Secrecy | Encrypt with the **receiver's public** key |
| Signature | Sign with the **sender's private** key |

#### RSA

1. p = 3, q = 11. n = 33. φ = 2 × 10 = 20.
2. Choose e = 3, with no common factor with 20.
3. d = 7, since 3 × 7 = 21 ≡ 1 (mod 20).
4. Encrypt M = 4: 4³ mod 33 = 64 mod 33 = **31**.
5. Decrypt: 31⁷ mod 33 = **4**.

Its safety rests on the difficulty of *factoring* n.

#### Diffie-Hellman

Both agree on a secret over an open line. p = 23, g = 5; secrets a = 6, b = 15. A sends 5⁶ mod 23 = 8. B sends 5¹⁵ mod 23 = 19. Shared: 19⁶ mod 23 = 8¹⁵ mod 23 = **2**. It rests on the *discrete logarithm*. Without authentication, a **man in the middle** can deceive both. Elliptic curves give the same safety with shorter keys.

**In practice:** a public key method agrees on a session key, then AES does the work. TLS is an example.

### Hash and signature

A hash gives a fixed-size fingerprint: *one-way*, and hard to find two inputs with the same value. MD5 (128 bits) and SHA-1 (160) are broken for this use. SHA-256 is good. By the *birthday* effect, an n-bit hash needs about 2^(n/2) tries for a collision.

```mermaid
flowchart LR
  M[Message] --> H[Hash] -->|sender's private key| S[Signature]
  S -->|sender's public key| V[Hash inside]
  M --> H2[Hash again] --> C{Equal?}
  V --> C
```

A signature gives integrity, authentication and **non-repudiation**; it does **not** give secrecy. A **MAC** uses a shared key, so it cannot give non-repudiation. A **certificate** (X.509), signed by an authority, ties a public key to its owner.

### VPN and firewall

**VPN:** a private tunnel through the public Internet. **IPsec** works at the network layer.

| IPsec | Gives |
|---|---|
| AH | Integrity and authentication, no secrecy |
| **ESP** | Also **encryption** |
| Transport mode | Protects the payload |
| Tunnel mode | Protects the whole packet, with a new header |

| Protection at | Protocol |
|---|---|
| Application | PGP, S/MIME |
| Transport | TLS |
| Network | IPsec |

| Firewall | Looks at |
|---|---|
| Packet filter | Addresses, ports |
| Stateful | Also the state of the connection |
| Proxy (application gateway) | The content |

A **DMZ** is a separate zone for public servers. A firewall does not help against attacks from inside.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. RSA with p = 5, q = 11, e = 3. Find d.
2. How many secret keys do 20 people need for pairwise secrecy?
3. A signature is checked with whose key?

<details>
<summary>Show answers</summary>

1. **27**. 3 × 27 = 81 ≡ 1 (mod 40).
2. **190**.
3. The **sender's public** key.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *RSA keys.* p = 5, q = 11 and e = 3. What is the private exponent d?

- (A) 37
- (B) 7
- (C) 13
- (D) 27

<details><summary>Show answer</summary>

**(D)** 27

φ(n) = 4 × 10 = 40. 3 × 27 = 81 = 2 × 40 + 1, so 3 × 27 leaves the remainder 1.

</details>

**Q2.** *RSA coding.* With n = 55 and e = 3, the message 4 is coded as

- (A) 64
- (B) 12
- (C) 9
- (D) 14

<details><summary>Show answer</summary>

**(C)** 9

4³ = 64 and 64 mod 55 = 9.

</details>

**Q3.** *Number of keys.* 12 people want to talk secretly, each pair with its own secret key. How many keys are needed?

- (A) 132
- (B) 66
- (C) 24
- (D) 12

<details><summary>Show answer</summary>

**(B)** 66

12 × 11/2 = 66. With public-key methods 12 pairs of keys would be enough.

</details>

**Q4.** *Diffie-Hellman.* p = 13, g = 2. Asha's secret is 3 and Bala's secret is 5. What is their common key?

- (A) 2
- (B) 6
- (C) 8
- (D) 12

<details><summary>Show answer</summary>

**(C)** 8

Asha sends 2³ mod 13 = 8. Bala works out 8⁵ mod 13 = 8. The other way: 2⁵ mod 13 = 6 and 6³ mod 13 = 8.

</details>

**Q5.** *Goals of security.* Match each goal with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Confidentiality | **I** | Only the right people can read it |
| **B** | Integrity | **II** | The sender cannot deny it later |
| **C** | Authentication | **III** | Nobody has changed it on the way |
| **D** | Non-repudiation | **IV** | The sender is really who he says |

Options:

- (A) A-I, B-III, C-IV, D-II
- (B) A-IV, B-III, C-II, D-I
- (C) A-III, B-I, C-IV, D-II
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(A)** A-I, B-III, C-IV, D-II

A digital signature gives the last three, but it does not hide the message.

</details>

**Q6.** *Harmful programs.* Match each kind with its behaviour.

| | List I | | List II |
|---|---|---|---|
| **A** | Virus | **I** | Hides in another file and spreads when it is run |
| **B** | Worm | **II** | Looks useful but does harm |
| **C** | Trojan horse | **III** | Spreads by itself through the network |
| **D** | Ransomware | **IV** | Locks files and asks for money |

Options:

- (A) A-I, B-IV, C-III, D-II
- (B) A-III, B-I, C-II, D-IV
- (C) A-I, B-II, C-IV, D-III
- (D) A-I, B-III, C-II, D-IV

<details><summary>Show answer</summary>

**(D)** A-I, B-III, C-II, D-IV

A worm needs no host file and no click.

</details>

**Q7.** *Firewall.* By which of these can a packet-filtering firewall decide?

- **A.** Source address
- **B.** Destination port
- **C.** Protocol, such as TCP or UDP
- **D.** The meaning of an e-mail attachment

Options:

- (A) A only
- (B) A, B and C only
- (C) C only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(B)** A, B and C only

A packet filter looks only at headers. Looking at the content needs an application gateway.

</details>

**Q8.** *Two kinds of keys.* Read the assertion and the reason, then choose.

- **Assertion A:** Real systems use public-key methods only to agree on a secret key.
- **Reason R:** Public-key methods are much slower than secret-key methods.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

After the start, a quick secret-key method such as AES codes the data.

</details>

**Q9.** *Steganography.* Hiding a message in the least significant bits of an image so that nobody suspects it is

- (A) Steganography
- (B) A digital signature
- (C) Hashing
- (D) Symmetric encryption

<details><summary>Show answer</summary>

**(A)** Steganography hides that a message exists. Encryption hides only its meaning.

</details>

## Past papers

23 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 113 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 12, 78 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 52 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 20, 74 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 84 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 18, 45, 82 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 97 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 32, 54, 60, 89 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 25, 79, 90 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 89, 90 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 61, 66, 90 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q29: Correct RSA equations.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q45: Match DES, IDEA, Blowfish and AES with their sizes.
- Q47: What does the claimant do in challenge-response?
- Q48: Decrypt WTAAD, Caesar key 15.
- Q50: Transposition with plaintext order 2, 4, 1, 3.
