# Paper 1, Unit 2: Research Aptitude

[Back to index](../README.md)

## 1. Syllabus checklist

- [ ] Research: meaning, types, characteristics; positivism and post-positivism
- [ ] Methods: experimental, descriptive, historical, qualitative, quantitative
- [ ] Steps of research
- [ ] Thesis and article writing: format and styles of referencing
- [ ] Application of ICT in research
- [ ] Research ethics

Compared with the official UGC NET syllabus PDF (code 00) on 26 December 2026. It says that five questions are set from each unit.

## 2. Concept notes

This section is the short version for revision. For step-by-step explanations with diagrams, read the detailed notes:

- [Research: meaning, types and approaches](unit-02/01-research-meaning-and-types.md)
- [Methods of research](unit-02/02-research-methods.md)
- [Steps of research, sampling and testing](unit-02/03-steps-sampling-statistics.md)
- [Thesis writing, ICT in research and ethics](unit-02/04-writing-ict-ethics.md)

### 2.1 Meaning and characteristics

Research is a systematic, controlled and critical search for new knowledge or for a better answer to a problem. It is **systematic** (ordered steps), **empirical** (based on evidence), **objective**, **replicable** (others can repeat it), **logical**, and **cumulative** (builds on earlier work).

**Method vs methodology:** a method is a technique (survey). Methodology is the reasoning about why particular methods are suitable.

### 2.2 Philosophical approaches

| Point | Positivism | Post-positivism | Interpretivism / constructivism |
|---|---|---|---|
| Reality | One, objective, knowable | One, but known only imperfectly | Multiple, socially constructed |
| Researcher | Detached | Tries to be objective, admits bias | Involved |
| Typical method | Experiment, survey | Mainly quantitative plus triangulation | Interview, observation |
| Aim | Verify laws | Try to **falsify** hypotheses | Understand meaning |
| Names | Auguste Comte | Karl Popper, Thomas Kuhn (critics of positivism) | Max Weber |

*Ontology* asks what reality is. *Epistemology* asks how we know. *Axiology* asks what role values play.

### 2.3 Types of research

| Basis | Types |
|---|---|
| Purpose | **Basic/fundamental** (theory), **applied** (practical problem), **action** (improve one's own local practice) |
| Objective | **Exploratory** (new area, forms hypotheses), **descriptive** (what is), **explanatory/causal** (why), **evaluative** |
| Data | **Quantitative** (numbers), **qualitative** (words, meaning), **mixed** |
| Time | **Cross-sectional** (one time), **longitudinal** (repeated over time) |
| Logic | **Deductive** (theory to data), **inductive** (data to theory) |

**Action research** cycle: plan, act, observe, reflect. It is linked with Kurt Lewin and, in education, Stephen Corey.

### 2.4 Methods

**Experimental:** the researcher *manipulates* an independent variable, *controls* others and observes the dependent variable. Random assignment separates a **true experiment** from a **quasi-experiment**. It is the strongest method for showing cause and effect.

- *Independent variable:* the supposed cause.
- *Dependent variable:* the measured effect.
- *Extraneous variable:* another influence. If it varies along with the independent variable, it is a *confounding* variable.
- *Moderator:* changes the strength or direction of a relationship.
- *Mediator:* explains how the relationship happens.

**Ex post facto (causal-comparative):** the cause has already occurred and cannot be manipulated, such as smoking and lung disease.

**Descriptive/survey:** describes present conditions. **Correlational:** measures association; correlation alone does not prove causation.

**Historical:** studies the past. **Primary source:** direct record (diary, original letter). **Secondary source:** account based on others (textbook). *External criticism* checks that a document is genuine; *internal criticism* checks that its contents are credible. Do them in that order.

**Qualitative designs**

| Design | Studies |
|---|---|
| Ethnography | A culture or group, through long fieldwork |
| Phenomenology | Lived experience of a phenomenon |
| Grounded theory (Glaser and Strauss) | Builds theory from data |
| Case study | One bounded case in depth |
| Narrative | Life stories |
| Content analysis | Texts or media (may also be quantitative) |

| Quantitative | Qualitative |
|---|---|
| Tests hypotheses | Develops understanding |
| Large, often random sample | Small, purposive sample |
| Structured tool | Flexible, open-ended |
| Statistics | Themes, codes |
| Generalisation | Depth and transferability |

**Triangulation** uses several methods, sources, investigators or theories to check a finding.

### 2.5 Steps of research

```mermaid
flowchart TD
  A[Identify problem] --> B[Review literature]
  B --> C[Objectives and hypotheses]
  C --> D[Research design and sampling]
  D --> E[Collect data]
  E --> F[Analyse data]
  F --> G[Test hypothesis and interpret]
  G --> H[Report]
```

Real research moves back and forth, but exam sequences follow this order.

**Hypothesis:** a testable tentative statement about variables. The **null hypothesis (H0)** states no difference or no relation. The **alternative (H1)** states that there is one. It may be directional ("higher than") or non-directional ("different from").

| Decision | H0 is actually true | H0 is actually false |
|---|---|---|
| Reject H0 | **Type I error (α)** | Correct (power = 1 − β) |
| Do not reject H0 | Correct | **Type II error (β)** |

The **significance level** α is the chosen risk of a Type I error, often 0.05. Reject H0 if p ≤ α.

### 2.6 Sampling

*Population* is the whole group; *sampling frame* is the list; *sample* is the selected part. A **statistic** describes a sample; a **parameter** describes a population.

| Probability (known chance) | Non-probability |
|---|---|
| **Simple random:** equal chance | **Convenience:** easily available |
| **Systematic:** every k-th unit | **Purposive/judgement:** selected for a reason |
| **Stratified:** random sample from each homogeneous stratum | **Quota:** fixed numbers per category, not random |
| **Cluster:** choose whole natural groups at random | **Snowball:** participants refer others (hidden groups) |

*Strata* are similar **within** and different **between**. *Clusters* should each be a mini-population: mixed **within** and similar **between**.

**Sampling error** falls as sample size rises. **Non-sampling error** (bad questions, recording mistakes) may not.

### 2.7 Scales and statistics

| Scale | Property | Example | Suitable average |
|---|---|---|---|
| Nominal | Names only | Blood group | Mode |
| Ordinal | Order | Rank | Median |
| Interval | Equal gaps, no true zero | Celsius, calendar year | Mean |
| Ratio | True zero | Weight, income | Mean, geometric mean |

| Purpose | Parametric test | Non-parametric alternative |
|---|---|---|
| Two independent groups | Independent t-test | Mann-Whitney U |
| Two related groups | Paired t-test | Wilcoxon signed-rank |
| Three or more groups | ANOVA (F-test) | Kruskal-Wallis H |
| Relationship | Pearson r | Spearman ρ |
| Association of categories | | Chi-square |

**Tools:** questionnaire (written, self-completed), schedule (filled by the investigator), interview, observation, test. Attitude scales: **Likert** (summated ratings), **Thurstone** (equal-appearing intervals), **Guttman** (cumulative), **Osgood's semantic differential** (bipolar adjectives).

**Normal curve:** mean = median = mode; about 68%, 95% and 99.7% lie within 1, 2 and 3 standard deviations.

### 2.8 Thesis, article and referencing

**Thesis order:** title page, declaration/certificate, acknowledgement, contents, list of tables, introduction, literature review, methodology, results, discussion, conclusion, references, appendices. **IMRaD** for articles: Introduction, Methods, Results and Discussion.

| Style | Common in | In-text form |
|---|---|---|
| APA | Psychology, education, social sciences | (Rao, 2020) |
| MLA | Literature, humanities | (Rao 45) |
| Chicago | History, publishing | Footnotes or author-date |
| Vancouver | Medicine | Number |
| IEEE | Engineering, computing | [1] |

- **References** list works cited. A **bibliography** may also list works consulted.
- *ibid.* = same source as just cited. *op. cit.* = work cited earlier. *et al.* = and others.
- An **abstract** is a short summary of the entire paper.
- **Seminar:** academic discussion around a presented paper. **Workshop:** hands-on. **Conference:** larger meeting on a theme. **Symposium:** several experts speak on aspects of one topic.

### 2.9 ICT in research

| Task | Tools |
|---|---|
| Search | Google Scholar, Scopus, Web of Science, PubMed |
| Theses | **Shodhganga** (submitted Indian theses), **Shodhgangotri** (synopses of ongoing research) |
| References | Zotero, Mendeley, EndNote |
| Quantitative analysis | SPSS, R, Python, SAS |
| Qualitative analysis | NVivo, ATLAS.ti |
| Similarity checking | Turnitin, iThenticate, DrillBit |
| Writing | LaTeX |

**Metrics:** the **h-index** is h when h papers each have at least h citations. The **i10-index** counts papers with at least 10 citations. The **journal impact factor** for year Y is citations in Y to items from the previous two years, divided by the number of citable items in those two years. **DOI** identifies a document, **ISSN** a serial, **ISBN** a book, **ORCID** a researcher.

### 2.10 Ethics

- Informed consent, confidentiality, anonymity, avoiding harm, honest reporting, disclosure of conflicts of interest.
- **Fabrication:** inventing data. **Falsification:** changing data. **Plagiarism:** using others' words or ideas without credit. Together: **FFP**.
- **Salami slicing:** splitting one study into several minimal papers. **Duplicate publication:** publishing the same work twice. **Gift authorship:** listing someone who did not contribute.

**UGC plagiarism regulations, 2018** (for theses and dissertations):

| Level | Similarity | Consequence |
|---|---|---|
| 0 | Up to 10% | No penalty |
| 1 | Above 10% to 40% | Submit a revised script within a period up to 6 months |
| 2 | Above 40% to 60% | Debarred from submitting a revised script for 1 year |
| 3 | Above 60% | Registration cancelled |

## 3. Comparison to remember

| Reliability | Validity |
|---|---|
| Consistency | Accuracy of what is measured |
| Test-retest, split-half, Cronbach's alpha | Content, criterion, construct |

**Internal validity:** the effect is truly due to the treatment. **External validity:** the result can be generalised.

## 4. Formulas

| Quantity | Formula | Use |
|---|---|---|
| Mean | Σx / n | Average of numerical data |
| Variance (population) | Σ(x − mean)² / N | Spread; use n − 1 for a sample estimate |
| z-score | (x − μ) / σ | Position in SD units |
| Standard error of the mean | σ / √n | Uncertainty of a sample mean |
| Sampling interval | k = N / n | Systematic sampling |
| Chi-square | Σ(O − E)² / E | Observed vs expected counts |
| Contingency df | (r − 1)(c − 1) | Chi-square table |

## 5. Solved examples

**Example 1 (systematic sampling).** N = 1200, n = 60. k = 1200/60 = **20**. If the random start is 7, the sample is 7, 27, 47, ...

**Example 2 (proportional stratified sampling).** 600 UG and 400 PG students, sample 100. UG = 100 × 600/1000 = **60**, PG = **40**.

**Example 3 (h-index).** Citations: 15, 9, 6, 5, 3, 1. The 4th paper has 5 ≥ 4, but the 5th has 3 < 5. **h = 4**.

**Example 4 (standard error).** σ = 12, n = 36. SE = 12/6 = **2**. To halve it to 1, n must be 144, four times as large.

**Example 5 (z-score).** Score 78, mean 70, SD 4. z = 8/4 = **+2**.

**Example 6 (impact factor).** In 2025, a journal's 2023 and 2024 items (40 + 60) received 250 citations. IF = 250/100 = **2.5**.

**Example 7 (degrees of freedom).** A 3 × 4 table has (3 − 1)(4 − 1) = **6**.

## 6. Common traps

- "Fail to reject H0" does not mean "H0 is proved".
- Lowering α reduces Type I error but, other things equal, raises Type II error.
- Stratified takes some from *every* group; cluster takes *whole selected* groups.
- Quota sampling looks like stratified sampling but is not random.
- Zero degrees Celsius is not "no temperature", so Celsius is interval, not ratio.
- Ex post facto research does not manipulate the independent variable.

## 7. Memory aids

- Scales from weak to strong: **NOIR** (Nominal, Ordinal, Interval, Ratio).
- Type **I**: **I**nnocent convicted (true H0 rejected). Type II: guilty freed.

## 8. Quick revision

- Research is systematic, empirical, replicable.
- Positivism: Comte. Falsification: Popper.
- Basic adds theory; applied solves problems; action improves local practice.
- Experiments manipulate; surveys describe.
- External criticism comes before internal criticism.
- Snowball sampling reaches hidden populations.
- t-test for 2 means, ANOVA for 3 or more, chi-square for categories.
- Shodhganga: theses. Shodhgangotri: synopses.
- FFP is serious misconduct.

## 9. Practice MCQs

Original NET-style questions. Try all 25 in 30 minutes before opening the key.

**Q1.** A teacher studies why students in her own class miss deadlines, tries a reminder system and reflects on the result. This is

- (A) Fundamental research
- (B) Ethnographic research
- (C) Historical research
- (D) Action research

**Q2.** Rejecting a null hypothesis that is actually true is

- (A) Type II error
- (B) Sampling error
- (C) Type I error
- (D) Standard error

**Q3.** A researcher asks members of a hidden group to refer others they know. The technique is

- (A) Quota sampling
- (B) Snowball sampling
- (C) Systematic sampling
- (D) Cluster sampling

**Q4.** Match the scale with the example.<br>
I. Nominal, II. Ordinal, III. Interval, IV. Ratio<br>
a. Temperature in Celsius, b. Weight, c. Religion, d. Position in a race

- (A) I-d, II-c, III-a, IV-b
- (B) I-c, II-d, III-a, IV-b
- (C) I-c, II-d, III-b, IV-a
- (D) I-c, II-a, III-d, IV-b

**Q5.** Arrange the steps of research.<br>
A. Data collection, B. Literature review, C. Formulating hypothesis, D. Identifying problem, E. Data analysis

- (A) D, C, B, A, E
- (B) D, B, A, C, E
- (C) D, B, C, A, E
- (D) B, D, C, A, E

**Q6.** **Assertion (A):** Correlation alone cannot establish causation.<br>
**Reason (R):** A third variable may influence both correlated variables.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

**Q7.** **Assertion (A):** Stratified sampling is a non-probability technique.<br>
**Reason (R):** Stratified sampling divides the population into homogeneous groups.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

**Q8.** A population of 900 is sampled systematically to get 45 units. The sampling interval is

- (A) 20
- (B) 18
- (C) 45
- (D) 25

**Q9.** An author's papers have 22, 14, 8, 7, 5, 5 and 2 citations. The h-index is

- (A) 4
- (B) 6
- (C) 5
- (D) 7

**Q10.** Which test compares the means of three independent, normally distributed groups?

- (A) Mann-Whitney U test
- (B) Chi-square test
- (C) One-way ANOVA
- (D) Paired t-test

**Q11.** Building a theory directly from systematically collected data is the aim of

- (A) Census survey
- (B) Ex post facto design
- (C) Experimental design
- (D) Grounded theory

**Q12.** Checking whether an old manuscript is genuine is called

- (A) Triangulation
- (B) Peer review
- (C) External criticism
- (D) Internal criticism

**Q13.** Which statements are correct?<br>
I. A parameter describes a population.<br>
II. A statistic describes a sample.<br>
III. Non-sampling error always disappears with a larger sample.

- (A) II and III only
- (B) I and III only
- (C) I and II only
- (D) I, II and III

**Q14.** Changing some observed values so that the result becomes significant is

- (A) Falsification
- (B) Triangulation
- (C) Salami slicing
- (D) Fabrication

**Q15.** In the UGC 2018 regulations, a thesis with 35% similarity falls under

- (A) Level 0
- (B) Level 2
- (C) Level 3
- (D) Level 1

**Q16.** The in-text form "(Sharma, 2021)" is typical of

- (A) MLA style
- (B) IEEE style
- (C) Vancouver style
- (D) APA style

**Q17.** Which platform stores synopses of approved or ongoing doctoral research in India?

- (A) Shodhganga
- (B) SWAYAM
- (C) e-ShodhSindhu
- (D) Shodhgangotri

**Q18.** The population SD is 20 and the sample size is 100. The standard error of the mean is

- (A) 0.2
- (B) 20
- (C) 5
- (D) 2

**Q19.** Karl Popper is associated with the idea that scientific statements should be

- (A) Free from testing
- (B) Falsifiable
- (C) Based on authority
- (D) Unquestionable

**Q20.** Studying the same group of students every year for ten years is

- (A) A historical study
- (B) A longitudinal study
- (C) A content analysis
- (D) A cross-sectional study

**Q21.** In an experiment on the effect of sleep on memory score, the memory score is the

- (A) Extraneous variable
- (B) Moderator variable
- (C) Dependent variable
- (D) Independent variable

**Q22.** Which one is a probability sampling technique?

- (A) Convenience sampling
- (B) Cluster sampling
- (C) Quota sampling
- (D) Purposive sampling

**Q23.** In which study is the independent variable NOT manipulated because it has already occurred?

- (A) Factorial experiment
- (B) Ex post facto study
- (C) True experiment
- (D) Laboratory experiment

**Q24.** Degrees of freedom for a chi-square test on a 4 × 5 table are

- (A) 19
- (B) 12
- (C) 20
- (D) 9

**Q25.** Post-positivism differs from positivism mainly because it holds that

- (A) Reality does not exist at all
- (B) Only numbers are real
- (C) Researchers never have bias
- (D) Reality exists, but can be known only imperfectly

## 10. Answer key with explanations

<details>
<summary>Show answers</summary>

1. **(D)** She is improving local practice through a cycle of action and reflection. Fundamental research seeks general theory.
2. **(C)** Type I is a false positive with probability alpha. Type II is failing to reject a false null.
3. **(B)** Referral chains define snowball sampling. Cluster and systematic sampling need a known frame; quota fixes category counts.
4. **(B)** Celsius has no true zero, so it is interval; weight has one, so it is ratio.
5. **(C)** The hypothesis follows the review and must precede data collection.
6. **(A)** A possible confounder is a direct reason why association is not proof of cause.
7. **(D)** It is a probability technique because units are randomly drawn in each stratum. R is true.
8. **(A)** k = 900/45 = 20. The number 45 is the sample size, not the interval.
9. **(C)** Five papers have at least 5 citations. The sixth has only 5, which is below 6.
10. **(C)** ANOVA handles three or more means. The paired t-test and Mann-Whitney U compare two sets; chi-square handles counts.
11. **(D)** Glaser and Strauss proposed grounded theory. The other designs do not primarily generate theory from coded data.
12. **(C)** External criticism checks authenticity. Internal criticism checks whether the content is trustworthy.
13. **(C)** Mistakes in questions or recording can continue in large samples, so III is false.
14. **(A)** Falsification alters real data. Fabrication invents data from nothing.
15. **(D)** Level 1 covers above 10% to 40%. Level 2 starts above 40%.
16. **(D)** APA uses author and year. MLA uses author and page; IEEE and Vancouver use numbers.
17. **(D)** Shodhganga stores completed theses. e-ShodhSindhu provides journal access and SWAYAM hosts courses.
18. **(D)** 20/√100 = 2. Dividing by 100 instead of its square root gives the wrong 0.2.
19. **(B)** Popper used falsifiability to separate science from non-science. The other options oppose critical testing.
20. **(B)** Repeated observation over time is longitudinal. A cross-sectional study collects data at one time.
21. **(C)** It is the measured outcome. Sleep is the manipulated independent variable.
22. **(B)** Clusters are selected at random. The other three depend on judgement or availability.
23. **(B)** "Ex post facto" means after the fact. All the other designs manipulate the variable.
24. **(B)** (4-1)(5-1) = 12. The value 20 counts cells.
25. **(D)** Post-positivists retain an objective reality but accept fallible observation. Denying researcher bias is closer to naive positivism.

</details>
