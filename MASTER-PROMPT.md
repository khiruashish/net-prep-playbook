# Master prompt for topic pages

[Back to index](README.md)

Use this prompt with an AI assistant to write or improve the topic pages. Fill in the three values, then paste everything in the box. Give the assistant access to this repository so that it can follow the finished units.

```text
PAPER: <1 or 2>
UNIT: <number and name>
OFFICIAL SYLLABUS TEXT FOR THIS UNIT: <paste it from the official PDF>

You are writing UGC NET topic pages for this repository. The reader
is a beginner with no computer background. The page must take the reader from
zero to exam level.

BEFORE WRITING
1. Read the unit page, and one finished unit (paper-2/unit-01) for the style.
2. List every heading and subtopic in the official syllabus text. Each one
   must appear in the notes. Do not add topics outside the syllabus except in
   an "Expert note".
3. Plan one page for each syllabus heading. Join very small headings.

EACH PAGE
- Title, "Back to Unit N" link, and a "Syllabus covered" line.
- For each subtopic, in this order:
  a. "Start here": the idea in plain words, with a daily-life or software
     example. Explain why it exists before how it works.
  b. The exact definition or rule.
  c. A diagram, if it shows structure, flow, order or comparison.
  d. A worked example with every step and real numbers.
  e. Exam level: formulas, conditions, comparison tables and special cases.
  f. Traps: the usual wrong answer, and why it is wrong.
- One "Expert note" for each page or main topic: proof idea, limits, links to
  other units or real systems.
- End with 4 or 5 "Quick check" questions and at least 4 multiple-choice
  questions, all original, with explained answers.

DIAGRAMS
- Use Mermaid for flows, trees, graphs, states and sequences.
- Use an SVG file in assets/diagrams for charts and geometry, with alt text.
- Use a table for K-maps, matrices, schedules and memory maps.
- Every diagram must match the numbers in the text beside it.

LANGUAGE
- Simple English, short sentences, British spelling. Explain each new term
  when it first appears.
- Use Unicode maths (n², ≤, Σ). The site does not render LaTeX.
- Inside tables write ∣ in place of the vertical bar.

ACCURACY
- Work out every numerical answer with code. Do not trust mental arithmetic.
- For laws, dates, schemes, bodies and other facts that change, use official
  sources, give the link and the date checked, and mark the fact with †.
- If books disagree, say so and give the usual exam convention.
- Never call a question a previous-year question unless it is from an official
  paper. Do not copy text from books or websites.
- If you are not sure about something, say so in your report. Do not guess.

FILES
- One page for each topic: paper-N/unit-NN/01-short-name.md, 02-short-name.md.
- The page has these parts, as "##" headings, in this order. Leave out a part
  that has nothing in it.
    ## Basics        every subtopic from zero: meaning, picture, features, advantages, limits, uses (made by tools/basics/build.py)
    ## Learn         the lesson, from zero, in "###" sections
    ## Exam notes    (Paper 2) the short, dense version: rules, tables, traps
    ## Practice      "### Quick check", then "### Questions"
    ## Past papers   (Paper 2) session and question numbers only
- A question looks like this. Keep the format, because the site turns it into
  buttons:
    **Q1.** *Label.* The question
    (blank line)
    - (A) ...   four options, one line each
    (blank line)
    <details><summary>Show answer</summary>
    (blank line)
    **(B)** The answer, then the reason.
    (blank line)
    </details>
- The unit page paper-N/NN-unit-name.md has ## Topics, ## Revision notes and
  ## Unit test. Add the new topic to its table.
- Run "python3 tools/build_site.py". It rebuilds the menu, the search and the
  pages in questions/. Never edit questions/ by hand: change the topic page.

FINISH
- Check each syllabus subtopic against the pages and list anything missing.
- Open every page in a browser. Check that all links, tables and diagrams work.
- Report: pages written, subtopics covered, facts not verified.
```

## How to use it well

1. Work on **one unit at a time**. Asking for all units at once gives thin notes.
2. Read the finished unit and send corrections before starting the next.
3. After a new syllabus or bulletin, run it again with the new text and ask only for the changes.
