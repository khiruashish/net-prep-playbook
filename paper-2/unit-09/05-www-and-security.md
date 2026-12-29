# World Wide Web and network security

[Back to Unit 9](../09-data-communication-networks.md)

**Syllabus covered:** URL; DNS; e-mail architecture; SMTP, POP and IMAP; TELNET and FTP; malware; cryptography and steganography; secret-key and public-key algorithms; digital signature; VPN; firewalls.

## URL and HTTP

`https://www.example.com:443/docs/page?id=5#top`

| Part | Example |
|---|---|
| Scheme | https |
| Host | www.example.com |
| Port | 443 |
| Path, query, fragment | /docs/page, id=5, top |

The fragment stays in the browser; it is not sent to the server.

**HTTP** is stateless; cookies add memory.

| Codes | Meaning |
|---|---|
| 2xx | Success (200) |
| 3xx | Redirect (301 permanent, 304 not modified) |
| 4xx | Client error (401 not authenticated, 403 forbidden, 404 not found) |
| 5xx | Server error (500) |

**Non-persistent:** 2 round trips per object. **Persistent** (HTTP/1.1 default): one connection for many objects. HTTP/2 multiplexes on one TCP connection; HTTP/3 runs on QUIC over UDP.

## DNS

**Start here.** You remember names; machines use numbers. DNS is the phone book, split over many servers.

```mermaid
sequenceDiagram
  participant H as Your computer
  participant L as Local server
  participant R as Root
  participant T as .com server
  participant A as example.com server
  H->>L: www.example.com?
  L->>R: ?
  R->>L: ask .com
  L->>T: ?
  T->>L: ask example.com
  L->>A: ?
  A->>L: 93.0.0.1 (sample)
  L->>H: 93.0.0.1
```

Your request to the local server is **recursive** ("give me the final answer"). The local server's requests are **iterative**. Answers are kept in a cache for their TTL.

| Record | Gives |
|---|---|
| A, AAAA | IPv4, IPv6 address |
| CNAME | Alias |
| **MX** | Mail server |
| NS | Name server |
| PTR | Name for an address |

DNS uses UDP port 53, and TCP for zone transfers and long answers.

## E-mail

```mermaid
flowchart LR
  U1[Sender's program] -->|SMTP| M1[Sender's mail server]
  M1 -->|SMTP| M2[Receiver's mail server]
  M2 -->|POP3 or IMAP| U2[Receiver's program]
```

**SMTP pushes; POP3 and IMAP pull.** UA is the user agent, MTA the transfer agent.

| | POP3 | IMAP |
|---|---|---|
| Mail stays | Usually downloaded and deleted | On the server |
| Folders, several devices | No | Yes |
| Port | 110 (995 secure) | 143 (993 secure) |

**MIME** lets text-only mail carry pictures and other scripts. *Base64* turns 3 bytes into 4 characters, so files grow by a third.

## TELNET, FTP and ports

- **TELNET** (23): remote login in plain text. **SSH** (22) replaces it.
- **FTP** uses **two** connections: control on **21** (stays open), data on **20** in active mode (one for each file). In *passive* mode the client opens the data connection too, which helps with firewalls. TFTP (UDP 69) is a tiny version.

| Port | Service | Port | Service |
|---|---|---|---|
| 20, 21 | FTP | 80 | HTTP |
| 22 | SSH | 110 | POP3 |
| 23 | TELNET | 143 | IMAP |
| 25 | SMTP | 161 | SNMP |
| 53 | DNS | 443 | HTTPS |
| 67, 68 | DHCP | 3306 | MySQL |

## Security goals

**CIA:** confidentiality, integrity, availability. Also authentication and non-repudiation.

| | Passive attack | Active attack |
|---|---|---|
| Does | Listens | Changes, forges, blocks |
| Example | Traffic analysis | Replay, denial of service |
| Best defence | Prevent | Detect and recover |

**Malware** types are explained in [Unit 5](../unit-05/06-security-vm-linux-windows-distributed.md).

**Cryptography** hides the *meaning*. **Steganography** hides the *existence*, for example in the lowest bits of a picture.

## Secret-key cryptography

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

## Public-key cryptography

**Start here.** Give everybody an open padlock, and keep the only key. Anyone can lock a box for you; only you can open it.

| Aim | Use |
|---|---|
| Secrecy | Encrypt with the **receiver's public** key |
| Signature | Sign with the **sender's private** key |

### RSA

1. p = 3, q = 11. n = 33. φ = 2 × 10 = 20.
2. Choose e = 3, with no common factor with 20.
3. d = 7, since 3 × 7 = 21 ≡ 1 (mod 20).
4. Encrypt M = 4: 4³ mod 33 = 64 mod 33 = **31**.
5. Decrypt: 31⁷ mod 33 = **4**.

Its safety rests on the difficulty of *factoring* n.

### Diffie-Hellman

Both agree on a secret over an open line. p = 23, g = 5; secrets a = 6, b = 15. A sends 5⁶ mod 23 = 8. B sends 5¹⁵ mod 23 = 19. Shared: 19⁶ mod 23 = 8¹⁵ mod 23 = **2**. It rests on the *discrete logarithm*. Without authentication, a **man in the middle** can deceive both. Elliptic curves give the same safety with shorter keys.

**In practice:** a public key method agrees on a session key, then AES does the work. TLS is an example.

## Hash and signature

A hash gives a fixed-size fingerprint: *one-way*, and hard to find two inputs with the same value. MD5 (128 bits) and SHA-1 (160) are broken for this use. SHA-256 is good. By the *birthday* effect, an n-bit hash needs about 2^(n/2) tries for a collision.

```mermaid
flowchart LR
  M[Message] --> H[Hash] -->|sender's private key| S[Signature]
  S -->|sender's public key| V[Hash inside]
  M --> H2[Hash again] --> C{Equal?}
  V --> C
```

A signature gives integrity, authentication and **non-repudiation**; it does **not** give secrecy. A **MAC** uses a shared key, so it cannot give non-repudiation. A **certificate** (X.509), signed by an authority, ties a public key to its owner.

## VPN and firewall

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

## Check yourself

1. RSA with p = 5, q = 11, e = 3. Find d.
2. How many secret keys do 20 people need for pairwise secrecy?
3. Which protocol moves mail between two mail servers?
4. A signature is checked with whose key?

<details>
<summary>Show answers</summary>

1. **27**. 3 × 27 = 81 ≡ 1 (mod 40).
2. **190**.
3. **SMTP**.
4. The **sender's public** key.

</details>
