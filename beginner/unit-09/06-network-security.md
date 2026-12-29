# Network security

[Back to Unit 9 lessons](../unit-09.md) · [Detailed notes for this unit](../../paper-2/09-data-communication-networks.md)

*Keeping messages private: attacks, encryption, RSA, digital signatures, firewalls*

**In this lesson:** the basics; Goals and kinds of attack; Malware; Old ciphers and steganography; Secret-key algorithms: DES and AES; Public-key algorithms: RSA and Diffie-Hellman; Hash functions and digital signatures; VPN, IPsec and TLS; Firewalls.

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

## Goals and kinds of attack

| Goal | Attack that breaks it |
|---|---|
| Confidentiality | Reading secretly (snooping), traffic analysis |
| Integrity | Changing, replaying, pretending |
| Availability | Denial of service |

**Passive** attacks are hard to notice but can be prevented with encryption. **Active** attacks are hard to prevent but can be noticed.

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

## Public-key algorithms: RSA and Diffie-Hellman

**RSA steps:** choose primes p, q; n = pq; φ = (p − 1)(q − 1); choose e with no common factor with φ; find d with ed = 1 mod φ. Encrypt c = mᵉ mod n. Decrypt m = cᵈ mod n.

**Worked example.** p = 5, q = 11: n = 55, φ = 40. e = 3, d = 27 (81 = 2 × 40 + 1). m = 2: c = 8. Back: 8²⁷ mod 55 = 2.

**Diffie-Hellman:** agree on p = 23, g = 5 in public. Asha picks 6 and sends 5⁶ mod 23 = 8. Ravi picks 15 and sends 5¹⁵ mod 23 = 19. Asha: 19⁶ mod 23 = 2. Ravi: 8¹⁵ mod 23 = 2. Both have the secret **2**. It has no proof of identity, so a **man in the middle** is possible without signatures.

## Hash functions and digital signatures

A good hash: any size in, fixed size out; one way; no two messages found with the same hash. SHA-1 gives 160 bits, SHA-256 gives 256.

```mermaid
flowchart LR
  M[Message] --> H[Hash] --> S[Sign with my private key] --> X[Send with the message]
  X --> V[Receiver checks with my public key]
```

We sign the hash, not the whole message, because it is short. A **MAC** uses a shared secret key: it proves the message is unchanged, but not to a third person.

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

---

[Previous: Protocols and addressing](../unit-09/05-protocols-and-addressing.md) · [Next: Mobile technology](../unit-09/07-mobile-technology.md)
