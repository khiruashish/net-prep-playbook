# Planning, language and multi-agent systems

[Back to Unit 10](../10-artificial-intelligence.md)

**Syllabus covered:** components of a planning system; linear and non-linear planning; goal stack; hierarchical planning; STRIPS; partial order planning; grammar and language; parsing; semantic analysis; pragmatics; agents and objects; agents and expert systems; multi-agent systems; semantic web; agent communication; ontologies; development tools.

## Planning

**Start here.** To make tea you must boil water before you pour it, but it does not matter whether you take the cup or the sugar first. A planner finds the needed actions and only the needed order.

**Components:** choose a rule, apply it, detect a solution, detect a dead end, repair an almost correct plan.

### STRIPS

An action has three lists. For the blocks world:

| Action | Preconditions | Add | Delete |
|---|---|---|---|
| STACK(x, y) | HOLDING(x), CLEAR(y) | ON(x, y), HANDEMPTY, CLEAR(x) | HOLDING(x), CLEAR(y) |
| UNSTACK(x, y) | ON(x, y), CLEAR(x), HANDEMPTY | HOLDING(x), CLEAR(y) | ON(x, y), HANDEMPTY, CLEAR(x) |
| PICKUP(x) | ONTABLE(x), CLEAR(x), HANDEMPTY | HOLDING(x) | ONTABLE(x), HANDEMPTY, CLEAR(x) |
| PUTDOWN(x) | HOLDING(x) | ONTABLE(x), HANDEMPTY, CLEAR(x) | HOLDING(x) |

All that is not mentioned stays the same. This is how STRIPS answers the **frame problem**. PDDL is the modern language.

**Worked example.** Start: B on A, both blocks alone. Goal: A on B.

UNSTACK(B, A) → PUTDOWN(B) → PICKUP(A) → STACK(A, B): **4** actions.

### Kinds of planning

| | Idea |
|---|---|
| **Goal stack** (linear) | Finish one goal, then the next |
| **Non-linear** | Mix the steps of several goals |
| **Partial order** | Fix an order only where needed (*least commitment*) |
| Hierarchical | First the big steps, then the details (ABSTRIPS, HTN) |
| Reactive | No plan: respond to the situation |

**Sussman anomaly.** C is on A; B is on the table. Goal: A on B *and* B on C. If you finish either goal first, you must destroy it for the other. The right plan mixes them: UNSTACK C from A, put C down, B on C, A on B. So *linear planning is not enough*.

**Partial order plan:** actions, order constraints, *causal links* (A gives p to B), open preconditions. A **threat** is an action that deletes p between A and B; move it before A (*demotion*) or after B (*promotion*).

```mermaid
flowchart LR
  S[Start] --> LS[Left sock] --> LH[Left shoe] --> F[Finish]
  S --> RS[Right sock] --> RH[Right shoe] --> F
```

This one plan stands for **6** total orders.

## Natural language processing

```mermaid
flowchart LR
  P[Phonology: sounds] --> M[Morphology: word parts] --> S[Syntax: sentence] --> Se[Semantics: meaning] --> D[Discourse: several sentences] --> Pr[Pragmatics: purpose]
```

| Level | Ambiguity |
|---|---|
| Word | "Bank" of a river or of money |
| Structure | "Old men and women" |
| Reference | "Ravi told Sen that *he* won" |
| Pragmatic | "Can you pass the salt?" is a request, not a question |

**Grammar:** S → NP VP; NP → Det N; VP → V NP.

```mermaid
flowchart TD
  S --> NP1[NP]
  S --> VP
  NP1 --> D1[The]
  NP1 --> N1[student]
  VP --> V[reads]
  VP --> NP2[NP]
  NP2 --> D2[a]
  NP2 --> N2[book]
```

| Parsing | Point |
|---|---|
| Top-down, bottom-up | As in compilers |
| Chart (Earley, CYK) | Keeps partial results; O(n³) |
| ATN (augmented transition network) | A network with registers and tests |
| Probabilistic | Picks the likeliest tree |
| Dependency | Links words directly |

**Semantic analysis:** *semantic grammar* (rules use meaning, such as SHIP), *case grammar* (agent, object, instrument; Fillmore), conceptual dependency.

**Preparation of text:** tokenise; remove stop words; **stemming** cuts endings (studies → studi); **lemmatisation** gives the dictionary word (studies → study); tag parts of speech; find names.

**n-gram model:** P(word given the word before) = count(pair)/count(first word). **TF-IDF** = frequency in this document × log(documents ÷ documents that have the word). A word in every document gets **0**.

**Modern systems:** word vectors (word2vec), then *transformers* with *attention*, the base of today's large language models.

## Multi-agent systems

**Agent properties** (Wooldridge and Jennings): **autonomy, reactivity, pro-activeness, social ability**.

| | Object | Agent | Expert system |
|---|---|---|---|
| Control | Must run when called | Decides itself: may refuse | Answers when asked |
| Environment | – | Senses and acts | Usually only the user |
| Social | Method calls | Messages, negotiation | No |

*"Objects do it for free; agents do it because they want to."*

**Architectures:** deliberative (plans with symbols), reactive (Brooks's subsumption), hybrid, **BDI**: *beliefs* (what I know), *desires* (what I would like), *intentions* (what I have decided).

**Why many agents?** The knowledge or control is spread out, the work is parallel, failures can be tolerated.

**Cooperation: contract net.** Announce a task → bids → award → result. It is like a tender. Others: auction (*Vickrey*: the highest bidder pays the second price), voting, negotiation, blackboard.

### Communication

Messages are **speech acts**: inform, request, promise.

| Language | Verbs |
|---|---|
| **KQML** | ask-one, tell, achieve |
| **FIPA-ACL** | inform, request, cfp, propose: 22 acts |

KIF is a language for the *content*. Both sides must share an **ontology**, or "price" may include tax for one and not for the other.

**Semantic web:** pages with meaning for machines.

| Layer, bottom to top | Job |
|---|---|
| URI, Unicode | Names |
| XML | Syntax |
| **RDF** | Triples: subject, predicate, object |
| RDF Schema, **OWL** | Classes and relations |
| SPARQL | Queries |
| Logic, proof, trust | Reasoning |

**Tools:** JADE (Java, follows FIPA), JACK, Jason, NetLogo, Repast.

## Check yourself

1. Which problem shows that linear planning is not enough?
2. Which acts does the contract net begin and end with?
3. What does BDI stand for?
4. "Can you open the window?" At which level is it understood as a request?

<details>
<summary>Show answers</summary>

1. The **Sussman anomaly**.
2. Task **announcement**; **result** (after the award).
3. **Belief, desire, intention**.
4. **Pragmatics**.

</details>
