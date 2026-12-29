# Artificial neural networks

[Back to Unit 10](../10-artificial-intelligence.md)

**Syllabus covered:** supervised, unsupervised and reinforcement learning; single perceptron; multilayer perceptron; self-organising maps; Hopfield network.

## The artificial neuron

**Start here.** You decide to go to a film. The story matters a lot, the price a little. Add the points; if they pass a limit, you go. A neuron does the same.

> y = f(w₁x₁ + w₂x₂ + … + b)

```mermaid
flowchart LR
  X1[x₁] -->|w₁| S((Σ + b))
  X2[x₂] -->|w₂| S
  S --> F["f"] --> Y[y]
```

The *weights* show importance. The *bias* moves the limit.

| Activation | Formula | Range |
|---|---|---|
| Step | 1 if s ≥ 0, else 0 | {0, 1} |
| Sigmoid | 1/(1 + e⁻ˢ), slope y(1 − y) | (0, 1) |
| tanh | – | (−1, 1) |
| **ReLU** | max(0, s) | [0, ∞) |
| Softmax | eˢⁱ/Σeˢʲ | Probabilities, sum 1 |

Without a *non-linear* function, many layers are no better than one.

## Three ways to learn

| | Supervised | Unsupervised | Reinforcement |
|---|---|---|---|
| Gets | Examples **with answers** | Examples only | **Rewards** |
| Like | A teacher | Sorting mixed buttons | Training a dog |
| Tasks | Classification, regression | Clustering | Games, robots |
| Example | Perceptron, backpropagation | SOM, k-means | Q-learning |

**Q-learning:** Q(s, a) ← Q(s, a) + α[r + γ max Q(s′, a′) − Q(s, a)]. γ says how much the future counts.

**Rules:** *Hebb* ("fire together, wire together": Δw = ηxy); *perceptron*; *delta* (Widrow-Hoff); *competitive* (the winner learns).

## Single perceptron

**Learning rule:** w ← w + η(t − y)x, where t is the target.

**Worked example: AND.** Weights w₁ = w₂ = 1, bias −1.5:

| x₁ x₂ | Sum | Output |
|---|---|---|
| 0 0 | −1.5 | 0 |
| 0 1 | −0.5 | 0 |
| 1 0 | −0.5 | 0 |
| 1 1 | 0.5 | **1** |

For OR use the bias −0.5.

**One learning step.** w = (0, 0), b = 0, η = 1, input (0, 1), target 0. The sum is 0, so y = 1 and the error is −1. New w = (0, −1), b = −1.

**Limit.** A perceptron draws **one straight line**. AND and OR can be separated so; **XOR cannot** (Minsky and Papert, 1969).

![AND can be separated by one line, XOR cannot](../../assets/diagrams/and-xor.svg)

**Convergence theorem:** if the classes *can* be separated by a line, the rule finds one in a finite number of steps.

Of the 16 functions of two inputs, **14** can be separated; XOR and XNOR cannot.

## Multilayer perceptron

Hidden layers join several lines. XOR = (x₁ OR x₂) AND NOT (x₁ AND x₂): two hidden neurons are enough.

```mermaid
flowchart LR
  A[x₁] --> H1((OR))
  A --> H2((AND))
  B[x₂] --> H1
  B --> H2
  H1 -->|1| O((out))
  H2 -->|−1| O
```

**Counting weights.** Layers 4–5–3 with bias: (4 + 1) × 5 + (5 + 1) × 3 = 25 + 18 = **43**.

### Backpropagation

1. **Forward:** calculate the output.
2. **Error:** E = ½Σ(t − y)².
3. **Backward:** use the *chain rule* to find how much each weight is to blame.
4. **Update:** w ← w − η ∂E/∂w.

For a sigmoid output: δ = (t − y)·y(1 − y). For a hidden neuron: δ = y(1 − y)·Σ(δ of the next layer × weight). Then Δw = ηδx.

*Example.* t = 1, y = 0.8: δ = 0.2 × 0.8 × 0.2 = **0.032**.

| Problem | Help |
|---|---|
| Local minimum, slow | Momentum, Adam |
| Learning rate too large / small | Jumps about / very slow |
| **Vanishing gradient** (sigmoid slope ≤ 0.25) | ReLU, skip connections |
| Overfitting | More data, dropout, early stopping, regularisation |

**Universal approximation:** one hidden layer with enough neurons can come near any continuous function. It does not say how to find the weights.

**Epoch** = one pass over all data. *Batch*, *mini-batch* and *stochastic* descent update after all, some, or one example.

## Self-organising map (Kohonen)

**Start here.** Put many fruits on a table so that similar ones lie close together. Nobody tells you the names. A SOM does this: it draws high-dimensional data on a flat map and keeps neighbours together (*topology preserving*).

1. Show an input x.
2. Find the **best matching unit**: the neuron whose weights are nearest.
3. Move it **and its neighbours** towards x: w ← w + η·h·(x − w).
4. Make η and the neighbourhood smaller with time.

*Example.* x = (1, 0), winner w = (0.6, 0.4), η = 0.5: new w = **(0.8, 0.2)**.

It is *unsupervised* and *competitive*. **LVQ** is a supervised relative.

## Hopfield network

**Start here.** You hear three notes and remember the whole song. A Hopfield network is such an *associative memory*: from a damaged pattern it finds the stored one.

- One layer; each neuron is connected with all others.
- **Symmetric** weights: wᵢⱼ = wⱼᵢ. **No self-connection:** wᵢᵢ = 0.
- Values +1 and −1. Weights are set at once by Hebb's rule: W = Σ x xᵀ, with a zero diagonal.

**Worked example.** Store (1, −1, 1):

| W | | |
|---|---|---|
| 0 | −1 | 1 |
| −1 | 0 | −1 |
| 1 | −1 | 0 |

Show the damaged (1, 1, 1). Update neuron 2: −1 × 1 + (−1) × 1 = −2, so it becomes −1. The result is **(1, −1, 1)**.

**Energy** E = −½ΣΣwᵢⱼxᵢxⱼ never increases with one-at-a-time updates, so it always settles. It may settle in a false (*spurious*) memory. The opposite pattern (−1, 1, −1) is also stored.

**Capacity** ≈ **0.138 n**: 100 neurons keep about 14 patterns.

| | Perceptron, MLP | SOM | Hopfield |
|---|---|---|---|
| Connections | Forward only | Input to map | **Feedback** |
| Learning | Supervised | Unsupervised | Set by formula |
| Use | Classify | Cluster, show | Recall, optimise |

**Expert note: deep learning.** *Convolutional* networks share weights over an image; output size = (n − f + 2p)/s + 1. *Recurrent* networks and LSTM handle sequences. *Transformers* use attention and are the base of large language models. *Generative adversarial* networks train a forger against a detective.

## Check yourself

1. How many weights, with bias, has a 3–4–2 network?
2. Which gate cannot be made with one perceptron: NAND, NOR or XNOR?
3. How many patterns can a Hopfield network of 200 neurons keep (about)?
4. A 32 × 32 image, 5 × 5 filter, no padding, stride 1. What is the output size?

<details>
<summary>Show answers</summary>

1. **26**. 16 + 10.
2. **XNOR**.
3. About **28**.
4. **28 × 28**.

</details>
