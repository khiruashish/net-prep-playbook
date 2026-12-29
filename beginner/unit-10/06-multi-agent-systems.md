# Multi-agent systems

[Back to Unit 10 lessons](../unit-10.md) · [Detailed notes for this unit](../../paper-2/10-artificial-intelligence.md)

*Several agents that talk, bargain and cooperate*

**In this lesson:** the basics; Agents, objects and expert systems; Generic structure of a multi-agent system; Agent communication; Contract net, worked; Semantic web and sharing knowledge; Agent development tools; Bargaining and game theory, worked; Agents in a multi-agent system, in exam words.

**Exam weight:** 2 questions in 2 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

A **multi-agent system** has several agents that each decide for themselves and work, or compete, in one place. Examples: delivery robots in a warehouse, or buyers and sellers in an online auction.

**An intelligent agent is:** **autonomous** (acts by itself), **reactive** (answers changes), **proactive** (follows goals) and **social** (talks to others).

**Why several?** The work is spread out, faster, and continues if one fails.

**Talking:** agents use a common language. **KQML** and **FIPA-ACL** have message types such as inform, request, propose, accept, refuse. An **ontology** gives shared meaning to the words, so both mean the same by "price".

**Working together:**

- **Contract net:** a manager announces a task, agents make offers, the best gets the work. Like calling for quotations.
- **Blackboard:** everyone writes and reads on one shared board.
- **Voting** and **coalitions.**

**Bargaining and competing:**

- **Auctions:** **English** (price rises), **Dutch** (price falls), **first-price sealed**, **Vickrey** (highest wins but pays the second price, so telling the truth is best).
- **Nash equilibrium:** nobody gains by changing alone.

**Worked example.** Vickrey auction with bids 100, 90, 70: the first bidder wins and pays 90.

**Worked example.** Prisoner's dilemma: both staying silent is better together, but each gains by confessing whatever the other does. So both confess, and that is the Nash equilibrium.

**Agent designs:** **deliberative** (thinks with a model), **reactive** (simple rules, no model), **hybrid**. **BDI** means beliefs (what I know), desires (what I want), intentions (what I decided to do).

**Semantic web:** web data with meaning for machines, using RDF and OWL.

**Exam tip.** Agents differ from objects: an object does what it is told; an agent may refuse.

**Quick check.** In BDI, "I have decided to take the 5 pm bus" is which part?

<details>
<summary>Show the answer</summary>

Intention.

</details>

## Agents, objects and expert systems

| | Object | Expert system | Agent |
|---|---|---|---|
| Acts by itself | No | No, it waits for questions | Yes |
| May refuse | No | | Yes |
| Senses surroundings | No | Usually through a person | Yes |
| Works with others | By calls | Rarely | By messages |

A saying: "Objects do it for free; agents do it because they want to."

## Generic structure of a multi-agent system

Agents, a shared environment, links between them, and rules of the society.

| Structure | Idea |
|---|---|
| Hierarchy | A boss gives work |
| Flat | All equal |
| Team | One shared goal |
| Market | Buyers and sellers |
| Federation | Groups with a spokesman (facilitator) |

**FIPA platform:** a **directory facilitator** (yellow pages: who offers what), an **agent management system** (white pages: who exists) and a **message transport**.

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q37.

## Agent communication

```text
(inform
   :sender    weather-agent
   :receiver  travel-agent
   :language  Prolog
   :ontology  weather
   :content   "rain(bengaluru, tomorrow)")
```

The first word is the **performative**: what kind of act it is. **KQML** came first; **FIPA-ACL** has a clearer meaning. **KIF** is a language for the content.

## Contract net, worked

```mermaid
sequenceDiagram
  Manager->>Agents: Deliver this parcel. Who can?
  Agent A->>Manager: 20 minutes
  Agent B->>Manager: 12 minutes
  Manager->>Agent B: You do it
  Agent B->>Manager: Done
```

## Semantic web and sharing knowledge

The web is written for people. The **semantic web** adds meaning for machines, in layers: URI → XML → **RDF** (subject, predicate, object) → RDFS → **OWL** → logic → trust. **SPARQL** asks questions.

**Worked example.** RDF triple: (Asha, teaches, Mathematics). With the rule "whoever teaches is a teacher", a machine finds that Asha is a teacher.

An **ontology** lets two agents agree: does "price" include tax?

## Agent development tools

**JADE** (Java, follows FIPA; the best known), **Jason** (BDI agents in AgentSpeak), **JACK**, **NetLogo** (simulations for learning), **Mesa** (Python). A tool gives message passing, a life cycle for agents and debugging.

## Bargaining and game theory, worked

| | B silent | B confesses |
|---|---|---|
| **A silent** | −1, −1 | −10, 0 |
| **A confesses** | 0, −10 | −5, −5 |

Whatever B does, A gains by confessing (0 > −1 and −5 > −10). The same is true for B. So (confess, confess) is the **Nash equilibrium**, although both silent would be better for both. An outcome is **Pareto optimal** if nobody can gain without someone losing.

## Agents in a multi-agent system, in exam words

They **are** autonomous, act on their own, and interact with each other and the environment. They **need not** be identical or share one goal, and are **not** controlled by one central boss.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q125.

---

[Previous: Natural language processing](../unit-10/05-natural-language-processing.md) · [Next: Fuzzy sets](../unit-10/07-fuzzy-sets.md)
