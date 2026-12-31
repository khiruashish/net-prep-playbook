# UGC NET Playbook: Paper 1 and Paper 2 (Computer Science)

A workbook for UGC NET **Paper 1** and **Paper 2, Computer Science and Applications (code 87)**. Read it as a website: **https://khiruashish.github.io/net-prep-playbook/**

- **127 topic pages.** Each one holds the lesson and its practice questions. Paper 2 topics also have exam notes and the past-paper questions on the topic. Paper 2 starts from zero, so no computer background is needed.
- **20 unit pages.** Each one has the topic list, short revision notes and a 25-question test.
- **834 practice questions** inside the topics, 500 in the unit tests, and three mock tests.

## Paper 1

| Unit | Topics | Practice questions |
|---|---|---|
| [1. Teaching Aptitude](paper-1/01-teaching-aptitude.md) | 4 | 19 |
| [2. Research Aptitude](paper-1/02-research-aptitude.md) | 4 | 17 |
| [3. Comprehension](paper-1/03-comprehension.md) | 2 | 10 |
| [4. Communication](paper-1/04-communication.md) | 3 | 13 |
| [5. Mathematical Reasoning and Aptitude](paper-1/05-mathematical-reasoning-aptitude.md) | 4 | 19 |
| [6. Logical Reasoning](paper-1/06-logical-reasoning.md) | 4 | 16 |
| [7. Data Interpretation](paper-1/07-data-interpretation.md) | 3 | 15 |
| [8. Information and Communication Technology (ICT)](paper-1/08-ict.md) | 3 | 18 |
| [9. People, Development and Environment](paper-1/09-people-development-environment.md) | 4 | 18 |
| [10. Higher Education System](paper-1/10-higher-education-system.md) | 4 | 16 |

## Paper 2: Computer Science and Applications

| Unit | Topics | Practice questions |
|---|---|---|
| [1. Discrete Structures and Optimization](paper-2/01-discrete-structures-optimization.md) | 8 | 54 |
| [2. Computer System Architecture](paper-2/02-computer-system-architecture.md) | 13 | 147 |
| [3. Programming Languages and Computer Graphics](paper-2/03-programming-languages-graphics.md) | 9 | 50 |
| [4. Database Management Systems](paper-2/04-database-management-systems.md) | 9 | 58 |
| [5. System Software and Operating System](paper-2/05-system-software-operating-system.md) | 11 | 66 |
| [6. Software Engineering](paper-2/06-software-engineering.md) | 7 | 50 |
| [7. Data Structures and Algorithms](paper-2/07-data-structures-algorithms.md) | 9 | 54 |
| [8. Theory of Computation and Compilers](paper-2/08-theory-of-computation-compilers.md) | 9 | 62 |
| [9. Data Communication and Computer Networks](paper-2/09-data-communication-networks.md) | 8 | 58 |
| [10. Artificial Intelligence](paper-2/10-artificial-intelligence.md) | 9 | 58 |

## Tests, past papers and revision

| Page | Use |
|---|---|
| [Videos for both papers](videos/README.md) | One lesson for each unit: every subtopic from zero, with pictures, captions and your device's voice |
| [Worked examples](examples.md) | Sets of 20 examples with hidden working |
| [Questions by unit](questions/README.md) | Every practice question, topic by topic |
| [Class questions](class-questions.md) | 57 questions on digital logic, registers and memory, with slide numbers |
| [Tests](mock-tests/README.md) | Unit tests and mock tests |
| [Past papers](previous-papers/README.md) | Year by year, 2016 to 2026: the topic of every question, official papers with explained answers, and a practice paper for each session |
| [Formula sheet](revision/formula-sheet.md) and [important facts](revision/important-facts.md) | Daily in the last month |
| [Exam guide](exam-guide.md) | Pattern, who qualifies, how to study |
| [Study plan](study-plan.md) and [tracker](progress-tracker.md) | 90-day and 30-day plans |
| [Syllabus](syllabus/README.md) | All 20 units on one page |

## Editing the site

The **Design** button offers six looks; each reader's browser remembers the choice. To change the look that new visitors see, edit the word in `window.DESIGN = 'sheet'` in `index.html` (`sheet`, `docs`, `material`, `book`, `cards` or `night`). To share a link in one look, add `?design=book` before the `#`. The styles are in `assets/designs.css`.

The pages are plain Markdown. After you add, rename or change a page, run `python3 tools/build_site.py`. It rebuilds the menu, the search and the pages in `questions/`. The **Basics** part of a page is made by `python3 tools/basics/build.py` from the text files in `tools/basics/`, so change those files and not the page. The **Examples** part of a page is made by `python3 tools/examples/build.py` (needs Python with networkx, GCC and Node.js), so change the sets there and not in the page. The video lessons use the same Basics text: `python3 tools/videos/script.py` writes them to `videos/data/`, `assets/lesson.js` plays them, and the reader's own device speaks the words. `say.txt` holds the readings of hard lines and `pictures.txt` the drawings that are shown. The rules for new pages are in the [master prompt](MASTER-PROMPT.md).
