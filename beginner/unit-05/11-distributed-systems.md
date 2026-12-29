# Distributed systems

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*Many computers acting as one: network operating systems, clocks, remote calls, distributed files*

**In this lesson:** the basics; Network OS and distributed OS compared; Network and communication structure; Robustness; Design issues; Clocks and ordering, worked; Distributed file systems; Three words about growth and failure.

**Exam weight:** 2 questions in 2 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

A **distributed system** is many computers that work together and look like one. Web search and online banking are examples.

**Why?** Share resources, work faster, and keep running if one machine fails. **Difficulties:** no shared clock, messages may be late, parts fail on their own.

**Network OS:** you know there are many machines and log in to each. **Distributed OS:** it feels like a single machine.

**Remote procedure call (RPC):** call a function on another computer as if it were local. A **stub** packs (**marshals**) the inputs and unpacks the result.

**Time.** Clocks differ, so we care about order. **Lamport's clock:** add 1 for each event; send the number with a message; the receiver sets its clock to max(own, received) + 1.

**Worked example.** A's clock is 5 and it sends a message at 6. B's clock is 3. On receiving, B becomes max(3, 6) + 1 = 7.

**Vector clocks** can also tell when two events are unrelated.

**Mutual exclusion:** **centralised** (ask one leader, 3 messages), **Ricart-Agrawala** (ask everyone, 2(n − 1) messages), **token ring** (only the token holder may enter).

**Choosing a leader:** the **bully algorithm** (highest ID wins) or the **ring algorithm**.

**Distributed files:** **NFS** and **AFS** let you use far files as if they were near. **Caching** gives speed; keeping copies equal is the hard part.

**Transparency** hides location, copies, movement and failure from users.

**Exam tip.** If a → b then L(a) &lt; L(b). The reverse is not always true for Lamport clocks.

**Quick check.** In the bully algorithm, who becomes leader?

<details>
<summary>Show the answer</summary>

The running process with the highest ID.

</details>

## Network OS and distributed OS compared

| | Network OS | Distributed OS |
|---|---|---|
| You see | Many machines | One system |
| To use another machine | Log in to it | Happens by itself |
| Work can move | You copy files | **Data, computation or process migration** |

## Network and communication structure

**LAN:** small area, fast. **WAN:** large area, slower. **Naming:** a name becomes an address through DNS. **Routing:** fixed, virtual (chosen for each session) or dynamic (for each message). **Connection:** circuit, message or packet switching. **Clashes** on a shared line are handled by CSMA/CD or tokens. The protocols are layered; see [network models](../unit-09/03-network-models.md).

## Robustness

A strong system must notice failure, continue and recover.

- **Finding failure:** machines send "I am alive" (heartbeat). No answer may mean a dead machine, a broken link or a lost message; it is hard to know which.
- **Reconfiguration:** tell the others and choose a new leader if needed.
- **Recovery:** tell everyone when it returns, and update its data.

## Design issues

- **Transparency:** of access, location, movement, copies, failure.
- **Fault tolerance:** keep working, perhaps slower.
- **Scalability:** growing should not break it; avoid a single central machine.

## Clocks and ordering, worked

```mermaid
sequenceDiagram
  participant A
  participant B
  Note over A: 1
  A->>B: message with 2
  Note over B: max(0, 2) + 1 = 3
  B->>A: message with 4
  Note over A: max(2, 4) + 1 = 5
```

**Vector clock:** each process keeps one count for every process. (2, 0) and (0, 1) cannot be ordered, so those events are **concurrent**.

**Physical clocks:** **Cristian's method** asks a time server and adds half the travel time. The **Berkeley method** takes the average of all.

## Distributed file systems

| | NFS | AFS |
|---|---|---|
| Unit of caching | Blocks | Whole files (large chunks in later versions) |
| Server remembers clients | No in versions 2 and 3 | Yes |
| Fresh copy | Client checks from time to time | Server **calls back** when a file changes |

**Naming:** **location transparent** means the name does not show where the file is. **Location independent** means the name stays the same even if the file moves. **Stateless** servers recover easily after a crash; **stateful** ones are quicker.

**Consensus:** to agree in spite of f lying (**Byzantine**) machines, you need at least 3f + 1 machines.

## Three words about growth and failure

**Scalability:** can take more load by adding machines. **Fault tolerance:** goes on after a failure. **Transparency:** hides that there are many machines.

A **distributed operating system** makes many computers look like **one**, with no shared memory between them.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q40; [November 2017](../../previous-papers/november-2017-paper-2.md) Q36.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q40: What is a distributed operating system?

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q36: Ability to adapt to increased load.

---

[Previous: Linux and Windows](../unit-05/10-linux-and-windows.md) · [Next: Software process models](../unit-06/01-software-process-models.md)
