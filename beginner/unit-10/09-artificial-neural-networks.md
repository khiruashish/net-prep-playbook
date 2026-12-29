# Artificial neural networks

[Back to Unit 10 lessons](../unit-10.md) · [Detailed notes for this unit](../../paper-2/10-artificial-intelligence.md)

*Simple units that learn from examples: perceptron, layers, supervised and unsupervised learning*

**In this lesson:** the basics; Learning AND with a perceptron, worked; Why XOR needs a hidden layer; Backpropagation, one step worked; Supervised, unsupervised and reinforcement learning; Learning rules; Self-organising maps, worked; Hopfield network, worked; Deep networks in brief; Net input and networks by learning type; Training in order, sigmoid slope and rewards; What networks can learn; learning from rewards.

**Exam weight:** 34 questions in 11 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

An **artificial neural network (ANN)** is inspired by brain cells. It is made of simple units that learn from examples.

**One neuron:** multiply each input by a **weight** (importance), add them and a **bias**, then pass through an **activation function**.

**Worked example.** Inputs 1 and 0, weights 0.6 and 0.4, bias −0.5: total = 0.6 − 0.5 = 0.1. A step function gives 1, because 0.1 is above 0.

**Activation functions:** **step** (0 or 1), **sigmoid** 1/(1 + e⁻ˣ) (between 0 and 1), **tanh** (−1 to 1), **ReLU** (0 for negatives, otherwise x).

**Perceptron:** a single neuron. It can learn AND and OR, but **not XOR**, because one straight line cannot separate XOR's answers (it is not **linearly separable**).

**Worked example.** Perceptron rule: new w = old w + η × (target − output) × input. With w = 0.3, η = 0.1, target 1, output 0, input 1: new w = 0.4.

**Multilayer network:** input layer, **hidden** layers, output layer. It can learn XOR. It is trained by **backpropagation**: find the error at the output, send it backwards, and adjust the weights by **gradient descent**.

**Worked example.** Layers of 3, 4 and 2: weights = 3 × 4 + 4 × 2 = 20, biases = 4 + 2 = 6, total 26.

**Ways of learning:**

- **Supervised:** examples with answers.
- **Unsupervised:** no answers; find groups. **Kohonen's self-organising map**, competitive learning.
- **Reinforcement:** rewards and penalties.

**Hebbian learning:** units that fire together strengthen their link.

**Network kinds:** **feedforward**, **recurrent** (has loops and memory), **Hopfield** (stores patterns; symmetric weights), **CNN** (pictures).

**Overfitting:** learns the examples by heart and does badly on new ones. Use more data, stop early, or simplify the network.

**Exam tip.** A Hopfield network of n units reliably stores about 0.138 n patterns.

**Quick check.** Can a single-layer perceptron learn XOR?

<details>
<summary>Show the answer</summary>

No. It needs a hidden layer.

</details>

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q85; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q85; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q92, Q94, Q95; [December 2024](../../previous-papers/sessions/december-2024.md) Q42.

## Learning AND with a perceptron, worked

Output 1 if w₁x₁ + w₂x₂ + b > 0. Try w₁ = w₂ = 1 and b = −1.5.

| x₁ | x₂ | Sum | Output |
|---|---|---|---|
| 0 | 0 | −1.5 | 0 |
| 0 | 1 | −0.5 | 0 |
| 1 | 0 | −0.5 | 0 |
| 1 | 1 | 0.5 | 1 |

For **OR** use b = −0.5. The **perceptron convergence theorem:** if a straight line can separate the classes, the learning rule finds one in a finite number of steps.

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q36.

## Why XOR needs a hidden layer

Plot the four points: (0,1) and (1,0) are "1"; (0,0) and (1,1) are "0". They lie on opposite corners, so no single line separates them.

```mermaid
flowchart LR
  X1[x1] --> H1[OR]
  X2[x2] --> H1
  X1 --> H2[NAND]
  X2 --> H2
  H1 --> O[AND] --> Y[XOR]
  H2 --> O
```

Two hidden units draw two lines, and the output takes the area between them.

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q65; [December 2024](../../previous-papers/sessions/december-2024.md) Q85.

## Backpropagation, one step worked

One neuron, sigmoid. Input x = 1, weight w = 0.5, bias 0, target 1, rate η = 1.

1. **Forward:** z = 0.5, y = 1/(1 + e^(−0.5)) ≈ 0.622.
2. **Error term:** δ = (t − y) × y(1 − y) = 0.378 × 0.235 ≈ 0.089.
3. **Update:** w = 0.5 + 1 × 0.089 × 1 = **0.589**. The next output is nearer to 1.

For a hidden unit, δ = y(1 − y) × the sum of (δ of the next layer × weight).

**Learning rate:** too large jumps about; too small is slow. **Momentum** adds part of the last step. **Vanishing gradient:** in deep sigmoid networks the error fades; ReLU helps.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q90; [December 2023](../../previous-papers/sessions/december-2023.md) Q40; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q91.

## Supervised, unsupervised and reinforcement learning

| | Supervised | Unsupervised | Reinforcement |
|---|---|---|---|
| Given | Input + answer | Input only | Reward or penalty |
| Like | A teacher | Sorting coins without names | Training a dog |
| Used for | Spam, prices | Customer groups | Games, robots |
| Methods | Perceptron, backpropagation | k-means, SOM, Hebb | Q-learning |

**Q-learning, worked:** new Q = Q + α(reward + γ × best next Q − Q). Example: Q = 2, α = 0.5, reward 1, γ = 0.9, best next 4: 2 + 0.5 × (1 + 3.6 − 2) = **3.3**.

**Explore or exploit?** Try something new, or use what works? ε-greedy does a random action with a small chance ε.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q64, Q75; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q73; [December 2024](../../previous-papers/sessions/december-2024.md) Q15; [June 2026](../../previous-papers/sessions/june-2026.md) Q140.

## Learning rules

| Rule | Change of w | Type |
|---|---|---|
| Hebb | η × x × y | Unsupervised |
| Perceptron | η × (t − y) × x | Supervised |
| Delta (Widrow-Hoff, LMS) | η × (t − net) × x | Supervised |
| Competitive | η × (x − w), winner only | Unsupervised |

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q13.

## Self-organising maps, worked

A **Kohonen map** puts similar inputs near each other on a grid, with no teacher.

1. Find the unit whose weights are nearest to the input: the **winner**.
2. Move the winner and its neighbours a little towards the input.
3. Slowly make the neighbourhood and the rate smaller.

**Worked example.** Input (1, 0). Weights A (0.8, 0.2), B (0.3, 0.9). Squared distances: A 0.08, B 1.30. A wins. With η = 0.5, A becomes (0.9, 0.1).

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q98; [June 2025](../../previous-papers/sessions/june-2025.md) Q80.

## Hopfield network, worked

All units are joined to all others, with **equal weights both ways** and none to themselves. It remembers patterns and repairs damaged ones (**associative memory**).

**Worked example.** Store P = (1, −1, 1). Weight wᵢⱼ = pᵢpⱼ: w₁₂ = −1, w₁₃ = 1, w₂₃ = −1. Give a damaged (1, 1, 1). Unit 2: −1 × 1 + −1 × 1 = −2, so it becomes −1. Result (1, −1, 1): repaired.

Each change lowers the **energy**, so with one-at-a-time updates it always settles. It may settle in a false memory (**spurious state**).

## Deep networks in brief

**CNN:** small filters slide over a picture. Output size = (n − f + 2p)/s + 1. Example: Picture 32, filter 5, padding 0, step 1: 28. **RNN and LSTM:** remember earlier words. **Transformers:** attention, used in modern chatbots.

**Overfitting cures:** more data, **dropout**, early stopping, smaller weights (**regularisation**). Keep three data sets: training, validation, test.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q93.

## Net input and networks by learning type

**Worked example.** Inputs 0.5, 0.2, 0.8, weights 0.4, −0.5, 0.1, bias 0.3: net = 0.20 − 0.10 + 0.08 + 0.3 = **0.48**.

| Network | Learning |
|---|---|
| Perceptron, Adaline, backpropagation | Supervised |
| Radial basis function (RBF) | Mostly supervised; centres may be found by clustering |
| Kohonen map, ART | Unsupervised |
| Hopfield, associative memory | Weights fixed by the stored patterns |

**RBF units** answer strongly near their centre and weakly far away: e^(−distance²/2σ²).

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q72, Q73.

## Training in order, sigmoid slope and rewards

**One training round:** set weights (once) → forward pass → measure the loss → backpropagate → update weights.

**Sigmoid:** if y = 1/(1 + e⁻ˣ), its slope is **y(1 − y)**. Example: y = 0.5: 0.25, the largest possible.

**Threshold unit:** = inputs 1, 0.5, weights 0.6, 0.8, bias 0.2: net = 0.6 + 0.4 + 0.2 = 1.2. With threshold 1 the output is 1.

**Reinforcement learning** is usually described as a **Markov decision process**: states, actions, chances of moving, rewards. The next state depends only on the present one.

**Supervised** learning uses labelled data; **unsupervised** needs **no** labels and is used for exploring and summarising data.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q99, Q100; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q39; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q123, Q129; [June 2026](../../previous-papers/sessions/june-2026.md) Q136.

## What networks can learn; learning from rewards

**Universal approximation theorem:** a network with one hidden layer and enough neurons can come as close as you like to any **continuous** function on a closed range.

**Learning from rewards:**

| Method | Needs a model? | Idea |
|---|---|---|
| Adaptive dynamic programming | Learns one | Then solves the Markov decision process |
| Temporal difference | No | Corrects values after each step |
| Q-learning | No | Learns the value of each action |

**Gradient descent:** new weight = old weight − rate × slope of the error. The minus sign walks **downhill**.

**Worked example.** A linear neuron with factor 2, inputs 1, 3, weights 4, 5: 2 × (4 + 15) = 38.

**Expert systems:** diagnosis. **NLP:** text summaries. **Computer vision:** images.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q63; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q40; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q124, Q128, Q130.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q72: Net input of a neuron with three inputs.
- Q73: Which network uses supervised learning?

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/10-artificial-neural-networks.md), in the style of the exam.

---

[Previous: Genetic algorithms](../unit-10/08-genetic-algorithms.md)
