# Natural language processing

[Back to Unit 10 lessons](../unit-10.md) · [Detailed notes for this unit](../../paper-2/10-artificial-intelligence.md)

*Working with human language: grammar, parsing, meaning*

**In this lesson:** the basics; Steps of understanding a sentence; Grammar and parse tree, worked; Parsing techniques; Semantic analysis; Pragmatics and discourse; Language models, worked; Order of the language pipeline; FASTUS: pulling facts out of text.

**Exam weight:** 4 questions in 3 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

**Natural language processing (NLP)** helps computers work with human language: translation, chatbots, voice assistants. **NLU** is understanding, **NLG** is producing.

**It is hard because of ambiguity.** "I saw the man with the telescope": who has the telescope?

**Levels:**

- **Phonology:** sounds.
- **Morphology:** parts of words: un + happy + ness.
- **Lexical:** word meaning and type (noun, verb).
- **Syntactic:** grammar and sentence structure.
- **Semantic:** meaning of the sentence.
- **Discourse:** links between sentences. In "Ravi came. He sat", who is he?
- **Pragmatic:** real intention. "Can you pass the salt?" is a request.

**Grammar for language:** S → NP VP, NP → Det N, VP → V NP. A **parser** builds the tree.

**Worked example.** "The boy ate the apple": NP (the boy) + VP (ate + NP (the apple)).

**Common steps:** **tokenization** (split into words), **stop-word removal** (the, is), **stemming** (studies → studi) or **lemmatization** (studies → study), **part-of-speech tagging**, **named entity recognition**.

**Kinds of grammar and parsing:** context-free, **transition networks (ATN)**, **case grammar** (who did what to whom), top-down and bottom-up, **chart parsing** (stores partial results).

**Language model:** guesses the next word. A **bigram** looks at one word before: P(tea | drink) = count(drink tea) ÷ count(drink).

**Worked example.** "drink" appears 20 times and "drink tea" 8 times: P = 0.4.

**TF-IDF** marks words that are frequent in one document but rare in others.

**Exam tip.** Bank (river or money) is lexical ambiguity. The telescope sentence is syntactic ambiguity.

**Quick check.** Deciding that "Can you open the window?" is a request belongs to which level?

<details>
<summary>Show the answer</summary>

Pragmatic.

</details>

## Steps of understanding a sentence

```mermaid
flowchart LR
  A[Words: morphology] --> B[Structure: syntax] --> C[Meaning: semantics] --> D[Links between sentences: discourse] --> E[Intention: pragmatics]
```

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q43.

## Grammar and parse tree, worked

```text
S  → NP VP
NP → Det N | Det Adj N | Name
VP → V | V NP | V NP PP
PP → P NP
```

"The girl saw a bird":

```mermaid
flowchart TD
  S --> NP1[NP]
  S --> VP
  NP1 --> D1[The]
  NP1 --> N1[girl]
  VP --> V[saw]
  VP --> NP2[NP]
  NP2 --> D2[a]
  NP2 --> N2[bird]
```

## Parsing techniques

- **Top-down:** begin with S and guess. It may loop on left recursion.
- **Bottom-up:** begin with words and join. It may build useless parts.
- **Chart parsing (Earley, CYK):** store parts, never repeat work: O(n³).
- **Transition networks:** **RTN** is a flowchart that can call itself. **ATN** adds registers and tests, for example that "he" goes with "runs".
- **Probabilistic grammar:** gives each rule a chance and picks the likeliest tree.

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q64.

## Semantic analysis

Find the meaning of words in their place. **Word sense disambiguation:** "bank" near "river" or "money". **Case grammar (Fillmore)** finds roles: in "Asha cut the cake with a knife", Asha is the **agent**, cake the **object**, knife the **instrument**. "The cake was cut by Asha" gives the same roles.

**Reference:** in "The dog chased the cat because it was hungry", what is "it"?

**Word vectors** put similar words near each other: king − man + woman ≈ queen.

## Pragmatics and discourse

**Speech acts (Austin, Searle):** saying can be doing: "I promise". **Indirect:** "It is cold here" may mean "close the window". **Grice's maxims:** say enough, say the truth, be relevant, be clear. We guess hidden meaning when one is broken.

## Language models, worked

Text: "I like tea. I like milk. I drink tea."

P(like given I) = 2/3. P(tea given like) = 1/2. So P("I like tea" after I) = 2/3 × 1/2 = 1/3.

If a pair never appeared, its chance would be 0 and spoil everything. **Laplace smoothing** adds 1 to each count.

**Perplexity:** lower is better; how surprised the model is. Modern systems use **transformers** with **attention**, which look at all words together.

## Order of the language pipeline

Morphology (word parts) → syntax (structure) → semantics (meaning) → pragmatics (intention). **CYK** parses with a table for every part of the sentence.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q127.

## FASTUS: pulling facts out of text

FASTUS reads news with a **chain of finite automata**:

1. Tokenise (cut into words).
2. Complex words, such as "set up" or "New Delhi".
3. Basic groups: noun groups and verb groups.
4. Complex phrases.
5. Merge structures that speak about the same event.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q126.

---

[Previous: Planning](../unit-10/04-planning.md) · [Next: Multi-agent systems](../unit-10/06-multi-agent-systems.md)
