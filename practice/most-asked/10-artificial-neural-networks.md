# Practice: Artificial neural networks

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-10/09-artificial-neural-networks.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Net input.* Inputs 2, −1, 3; weights 0.5, 1, 0.2; bias 0.4. What is the net input?

- (A) 0.6
- (B) 3.0
- (C) 1.0
- (D) 1.4

<details><summary>Show answer</summary>

**(C)** 1.0

1.0 − 1.0 + 0.6 + 0.4 = 1.0.

</details>

**Q2.** *XOR.* Why can one perceptron not learn XOR?

- (A) No single straight line separates the two classes
- (B) XOR has too many inputs
- (C) XOR needs negative inputs
- (D) The learning rate is too small

<details><summary>Show answer</summary>

**(A)** No single straight line separates the two classes

(0,1) and (1,0) are on one side, (0,0) and (1,1) on the other. One hidden layer solves it.

</details>

**Q3.** *Perceptron update.* Weight 0.3, learning rate 0.1, input 2, wanted output 1, given output 0. What is the new weight?

- (A) 0.32
- (B) 0.1
- (C) 0.5
- (D) 0.4

<details><summary>Show answer</summary>

**(C)** 0.5

New = old + rate × (wanted − given) × input = 0.3 + 0.1 × 1 × 2 = 0.5.

</details>

**Q4.** *Counting weights.* Layers have 5, 4 and 2 neurons, all fully connected, and each non-input neuron has a bias. How many values are learned?

- (A) 34
- (B) 11
- (C) 28
- (D) 40

<details><summary>Show answer</summary>

**(A)** 34

5 × 4 + 4 × 2 = 28 weights and 4 + 2 = 6 biases.

</details>

**Q5.** *Networks.* Match each network with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Self-organising map | **I** | Small filters slide over a picture |
| **B** | Hopfield | **II** | Fully joined, recalls stored patterns |
| **C** | Multi-layer perceptron | **III** | Learns by backpropagation |
| **D** | Convolutional | **IV** | Similar inputs light up neighbouring units |

Options:

- (A) A-III, B-II, C-I, D-IV
- (B) A-IV, B-II, C-III, D-I
- (C) A-IV, B-III, C-II, D-I
- (D) A-I, B-IV, C-III, D-II

<details><summary>Show answer</summary>

**(B)** A-IV, B-II, C-III, D-I

The self-organising map learns without labels.

</details>

**Q6.** *Kinds of learning.* Match.

| | List I | | List II |
|---|---|---|---|
| **A** | Supervised | **I** | Examples with the right answers |
| **B** | Unsupervised | **II** | Finds groups without answers |
| **C** | Reinforcement | **III** | Units active together get a stronger link |
| **D** | Hebbian | **IV** | Rewards and penalties for actions |

Options:

- (A) A-IV, B-I, C-II, D-III
- (B) A-III, B-II, C-IV, D-I
- (C) A-II, B-I, C-IV, D-III
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(D)** A-I, B-II, C-IV, D-III

Hebb's idea is often said as "what fires together, wires together".

</details>

**Q7.** *One training round.* Put the steps of backpropagation in order.

- **A.** Change the weights
- **B.** Send the input forward
- **C.** Send the error backward
- **D.** Compare the output with the target

Options:

- (A) C, B, D, A
- (B) B, A, D, C
- (C) B, D, C, A
- (D) A, B, C, D

<details><summary>Show answer</summary>

**(C)** B, D, C, A

The four steps repeat for all examples, many times.

</details>

**Q8.** *Learning rate.* Read the assertion and the reason, then choose.

- **Assertion A:** A very large learning rate can stop a network from settling.
- **Reason R:** The learning rate is chosen before training starts.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true for plain backpropagation. The reason for A is that big steps jump over the lowest point of the error again and again.

</details>

---

[Next set: Lexical and syntax analysis](08-lexical-and-syntax-analysis.md)
