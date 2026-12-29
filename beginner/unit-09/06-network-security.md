# Network security

[Back to Unit 9 lessons](../unit-09.md) · [Detailed notes for this unit](../../paper-2/09-data-communication-networks.md)

*Keeping messages private: attacks, encryption, RSA, digital signatures, firewalls*

**In this lesson:** the basics; Goals and kinds of attack; Malware; Old ciphers and steganography; Secret-key algorithms: DES and AES; Public-key algorithms: RSA and Diffie-Hellman; Hash functions and digital signatures; VPN, IPsec and TLS; Firewalls; Block ciphers at a glance; Caesar and columnar transposition, worked; Challenge and response; Speed of the two kinds of keys; IP spoofing; Inside one DES round; key lengths; cipher kinds; The five modes of a block cipher.

**Exam weight:** 28 questions in 13 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q25; [November 2021](../../previous-papers/sessions/november-2021.md) Q97; [June 2025](../../previous-papers/sessions/june-2025.md) Q12.

## Goals and kinds of attack

| Goal | Attack that breaks it |
|---|---|
| Confidentiality | Reading secretly (snooping), traffic analysis |
| Integrity | Changing, replaying, pretending |
| Availability | Denial of service |

**Passive** attacks are hard to notice but can be prevented with encryption. **Active** attacks are hard to prevent but can be noticed.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q79.

## Malware

**Virus** needs a host file. **Worm** travels alone. **Trojan** pretends to be useful. **Ransomware** locks files. **Spyware** watches. **Rootkit** hides itself. **Botnet** is an army of infected machines controlled by someone else. Defence: updates, antivirus, backups, and care with attachments.

## Old ciphers and steganography

**Substitution** changes letters. **Transposition** changes their order.

**Worked example.** **Vigenère**, key AB: HELLO with shifts 0, 1, 0, 1, 0 gives HFLMO.

**Worked example.** **Rail fence** with 2 rows: HELLO → H L O / E L → HLOEL.

**One-time pad:** a random key as long as the message, used once. It cannot be broken, but sharing the key is hard.

**Steganography** hides that a message exists, for example in the last bits of a picture. **Cryptography** hides the meaning, not the message.

## Secret-key algorithms: DES and AES

| | DES | 3DES | AES |
|---|---|---|---|
| Block | 64 | 64 | 128 |
| Key | 56 | 112 or 168 | 128, 192, 256 |
| Rounds | 16 | 48 | 10, 12, 14 |
| Structure | Feistel | Feistel | Substitution-permutation |

An **AES round** has SubBytes, ShiftRows, MixColumns and AddRoundKey. The last round leaves out MixColumns.

**Modes:** **ECB** (equal blocks look equal; weak), **CBC** (each block mixed with the one before), **CTR** (uses a counter; can run in parallel).

**Worked example.** n people, each pair with its own secret key: n(n − 1)/2 keys. For 100 people 4950. With public keys only 200.

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q78.

## Public-key algorithms: RSA and Diffie-Hellman

**RSA steps:** choose primes p, q; n = pq; φ = (p − 1)(q − 1); choose e with no common factor with φ; find d with ed = 1 mod φ. Encrypt c = mᵉ mod n. Decrypt m = cᵈ mod n.

**Worked example.** p = 5, q = 11: n = 55, φ = 40. e = 3, d = 27 (81 = 2 × 40 + 1). m = 2: c = 8. Back: 8²⁷ mod 55 = 2.

**Diffie-Hellman:** agree on p = 23, g = 5 in public. Asha picks 6 and sends 5⁶ mod 23 = 8. Ravi picks 15 and sends 5¹⁵ mod 23 = 19. Asha: 19⁶ mod 23 = 2. Ravi: 8¹⁵ mod 23 = 2. Both have the secret **2**. It has no proof of identity, so a **man in the middle** is possible without signatures.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q32; [September 2022](../../previous-papers/sessions/september-2022.md) Q18; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q84.

## Hash functions and digital signatures

A good hash: any size in, fixed size out; one way; no two messages found with the same hash. SHA-1 gives 160 bits, SHA-256 gives 256.

```mermaid
flowchart LR
  M[Message] --> H[Hash] --> S[Sign with my private key] --> X[Send with the message]
  X --> V[Receiver checks with my public key]
```

We sign the hash, not the whole message, because it is short. A **MAC** uses a shared secret key: it proves the message is unchanged, but not to a third person.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q54; [December 2023](../../previous-papers/sessions/december-2023.md) Q20.

## VPN, IPsec and TLS

A **VPN** makes a private tunnel through the public internet. **IPsec** has **AH** (checks who and whether changed) and **ESP** (also encrypts). **Transport mode** protects only the data; **tunnel mode** protects the whole packet and is used for VPNs.

**TLS** (in HTTPS): agree on methods, check the server's certificate, make a shared key, then use fast symmetric encryption.

## Firewalls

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q66; [November 2020](../../previous-papers/sessions/november-2020.md) Q60; [December 2024](../../previous-papers/sessions/december-2024.md) Q52.

## Block ciphers at a glance

| Cipher | Block | Key | Rounds |
|---|---|---|---|
| DES | 64 | 56 (written as 64) | 16 |
| IDEA | 64 | 128 | 8.5 |
| Blowfish | 64 | 32 to 448 | 16 |
| RC5 | 32, 64, 128 | 0 to 2040 | 0 to 255 |
| AES | 128 | 128, 192, 256 | 10, 12, 14 |

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q45.

## Caesar and columnar transposition, worked

**Caesar, decrypt:** go back by the key. Example: KHOOR with key 3: H E L L O.

**Columnar transposition:** write in rows, read by columns in the order of the key. Example: MEET ME NOW, key 3 1 2:

```text
key  3 1 2
     M E E
     T M E
     N O W
```

Read column 1 (E M O), 2 (E E W), 3 (M T N): **EMOEEWMTN**. The letters are the same, only their order changed.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q48, Q50; [November 2020](../../previous-papers/sessions/november-2020.md) Q89.

## Challenge and response

To prove that you know a secret without sending it: the **verifier** sends a fresh random number (a **nonce**). You, the **claimant**, encrypt or hash it with the secret and send the answer back. A listener cannot use it again, because the next number will differ.

**RSA relation to remember:** e × d ≡ 1 mod φ(n), C = Mᵉ mod n, M = Cᵈ mod n.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q29; [July 2018](../../previous-papers/july-2018-paper-2.md) Q47.

## Speed of the two kinds of keys; IP spoofing

**Public-key** methods are much **slower**, because they calculate with very large numbers. So real systems use them only to agree on a key, then switch to AES.

**IP spoofing:** sending packets with a false source address. **Defence:** routers drop packets whose source cannot come from that side (**ingress filtering**).

**Signing:** signature = Mᵈ mod n with **my** private key; anyone checks with e. Example: p = 3, q = 11, e = 3, d = 7. Sign 2: 2⁷ mod 33 = 29. Check: 29³ mod 33 = 2.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q90; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q113.

## Inside one DES round; key lengths; cipher kinds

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q61, Q90; [December 2019](../../previous-papers/sessions/december-2019.md) Q90; [September 2022](../../previous-papers/sessions/september-2022.md) Q45, Q82; [December 2023](../../previous-papers/sessions/december-2023.md) Q74.

## The five modes of a block cipher

| Mode | Idea | Note |
|---|---|---|
| ECB (codebook) | Each block alone | Equal blocks look equal: unsafe |
| CBC | Mixes each block with the coded block before it | Needs a starting value |
| CFB | Works like a stream, feeds back the **coded text** | Repairs itself after an error |
| OFB | Works like a stream, feeds back the **key stream** | A wrong bit harms only one bit |
| CTR | Codes a counter for every block | Blocks can be done in parallel |

**Attacks on the way:** **sniffing** (reading along), **spoofing** (false sender address), **man-in-the-middle** (sitting between two people and changing messages), **replay** (sending an old message again).

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q89; [September 2022](../../previous-papers/sessions/september-2022.md) Q45.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q29: Correct RSA equations.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q45: Match DES, IDEA, Blowfish and AES with their sizes.
- Q47: What does the claimant do in challenge-response?
- Q48: Decrypt WTAAD, Caesar key 15.
- Q50: Transposition with plaintext order 2, 4, 1, 3.

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/09-network-security.md), in the style of the exam.

---

[Previous: Protocols and addressing](../unit-09/05-protocols-and-addressing.md) · [Next: Mobile technology](../unit-09/07-mobile-technology.md)
