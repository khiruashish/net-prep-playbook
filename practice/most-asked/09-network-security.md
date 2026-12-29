# Practice: Network security

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-09/06-network-security.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *RSA keys.* p = 5, q = 11 and e = 3. What is the private exponent d?

- (A) 7
- (B) 27
- (C) 13
- (D) 37

<details><summary>Show answer</summary>

**(B)** 27

φ(n) = 4 × 10 = 40. 3 × 27 = 81 = 2 × 40 + 1, so 3 × 27 leaves the remainder 1.

</details>

**Q2.** *RSA coding.* With n = 55 and e = 3, the message 4 is coded as

- (A) 12
- (B) 64
- (C) 14
- (D) 9

<details><summary>Show answer</summary>

**(D)** 9

4³ = 64 and 64 mod 55 = 9.

</details>

**Q3.** *Number of keys.* 12 people want to talk secretly, each pair with its own secret key. How many keys are needed?

- (A) 12
- (B) 24
- (C) 66
- (D) 132

<details><summary>Show answer</summary>

**(C)** 66

12 × 11/2 = 66. With public-key methods 12 pairs of keys would be enough.

</details>

**Q4.** *Diffie-Hellman.* p = 13, g = 2. Asha's secret is 3 and Bala's secret is 5. What is their common key?

- (A) 8
- (B) 6
- (C) 2
- (D) 12

<details><summary>Show answer</summary>

**(A)** 8

Asha sends 2³ mod 13 = 8. Bala works out 8⁵ mod 13 = 8. The other way: 2⁵ mod 13 = 6 and 6³ mod 13 = 8.

</details>

**Q5.** *Goals of security.* Match each goal with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Confidentiality | **I** | The sender cannot deny it later |
| **B** | Integrity | **II** | The sender is really who he says |
| **C** | Authentication | **III** | Only the right people can read it |
| **D** | Non-repudiation | **IV** | Nobody has changed it on the way |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-II, B-IV, C-I, D-III
- (C) A-III, B-I, C-IV, D-II
- (D) A-I, B-IV, C-II, D-III

<details><summary>Show answer</summary>

**(A)** A-III, B-IV, C-II, D-I

A digital signature gives the last three, but it does not hide the message.

</details>

**Q6.** *Harmful programs.* Match each kind with its behaviour.

| | List I | | List II |
|---|---|---|---|
| **A** | Virus | **I** | Looks useful but does harm |
| **B** | Worm | **II** | Spreads by itself through the network |
| **C** | Trojan horse | **III** | Locks files and asks for money |
| **D** | Ransomware | **IV** | Hides in another file and spreads when it is run |

Options:

- (A) A-IV, B-III, C-I, D-II
- (B) A-I, B-II, C-IV, D-III
- (C) A-IV, B-I, C-II, D-III
- (D) A-IV, B-II, C-I, D-III

<details><summary>Show answer</summary>

**(D)** A-IV, B-II, C-I, D-III

A worm needs no host file and no click.

</details>

**Q7.** *Firewall.* By which of these can a packet-filtering firewall decide?

- **A.** Source address
- **B.** Destination port
- **C.** Protocol, such as TCP or UDP
- **D.** The meaning of an e-mail attachment

Options:

- (A) C only
- (B) A, B and C only
- (C) B only
- (D) All of them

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

---

[Next set: Knowledge representation](10-knowledge-representation.md)
