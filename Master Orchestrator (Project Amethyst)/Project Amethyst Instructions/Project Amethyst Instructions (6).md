---
title: "[]{#_j9a4m5kjbkdv .anchor}Phase 2: writing strong rubric
  criteria"
---

### *The following is adapted from the Rubric Bootcamp Training.You can watch the video training module here:* 

### [*[Writing Strong Criterion Descriptionsmp4]{.underline}*](https://drive.google.com/file/d/1GEu1ob_scRaXyKolf2OrGXxvY-PtUULL/view?usp=drive_link)

## **Writing Strong Criterion Descriptions**

A **criterion description** is a single, precise statement that breaks
down a part of the ideal golden response into a **true-or-false,
self-contained check**. Instead of evaluating a model's output as one
big, subjective whole, we split it into small, atomic pieces -- each
criterion covering exactly one fact, calculation, or requirement. For
example, if a golden response includes three specific financial metrics,
those would become three separate criteria, each written clearly enough
that a reviewer can look at the model's answer and decide "yes, this is
correct" or "no, it is not."

Criterion descriptions are the **heart of every rubric** because they
make evaluation fair, consistent, and actionable. They ensure that
models are judged against objective standards rather than vague
impressions, and they prevent partial credit from being hidden inside
stacked requirements. Strong criteria also make it possible to track
exactly *where* a model's reasoning fails. By turning expert knowledge
into clear, checkable statements, criterion descriptions allow Mercor
projects to generate training data that reliably improves AI reasoning
over time.

## Target Criteria Count

To align with the goal of simpler prompts, we have eliminated the minimum
criteria count requirement. Going forward, our **target criteria range
will be 5-15**, with a **hard minimum of 1 criterion** and a **hard
maximum of 25 criteria**. This allows for simpler prompts with shorter
rubrics while still maintaining comprehensive evaluation.

Here are the components of a strong criterion:

#### **1. Gradable as true or false:**

A strong criterion description must always be **gradable as true or
false** -- there can be no middle ground or guesswork. This means the
statement should be written so that a reviewer, looking only at the
model's response, can confidently say "yes, the model met this
requirement" or "no, it did not." If the language is vague ("provides a
complete analysis" or "offers a strong argument"), it leaves too much
room for interpretation and risks inconsistent scoring between
evaluators. Instead, the criterion should spell out exactly what counts
as correct. Binary, falsifiable criteria are the foundation of fair
evaluation, because they make sure every model is judged against the
same objective standards rather than subjective opinion.

**Weak Example ❌**

**Description:** Provides a thorough analysis of future global demand
for PET plastic bottles.

- **Why this is weak:** The phrase *"provides a thorough analysis"* is
  vague and subjective. What counts as "thorough"? One evaluator might
  think three data points are enough, another might expect detailed
  calculations. This leaves room for inconsistent scoring.

**Strong Example ✅**

**Description:** Calculates the global annual demand for PET plastic
bottles in 2024 as **3,781,861 metric tons**.

- **Why this is strong:** The criterion is precise, binary, and
  verifiable. Looking at the model's response, a reviewer can
  immediately check: does the output include this exact number (rounded
  correctly)? Yes or no. There's no ambiguity, and every evaluator would
  reach the same conclusion.

#### **2. Clear and unambiguous:**

A criterion description also needs to be **clear and unambiguous**,
meaning that any qualified reviewer should interpret it in the same way.
Ambiguity creates confusion, inconsistency, and disagreement about
whether the model's answer is correct. Phrases like "provides a thorough
explanation" or "includes relevant details" are problematic because what
counts as "thorough" or "relevant" could vary from person to person.
Instead, a clear criterion spells out exactly what is expected, such as:
"Explains that increased market share is the key driver of revenue
growth." By removing subjective interpretation and making the
expectations explicit, clear and unambiguous criteria ensure consistent
scoring and make it easier to pinpoint where a model succeeded or
failed.

**Weak Example ❌**

**Description:** Explains how world population growth impacts plastic
bottle consumption with sufficient detail.

- **Why this is weak:** The phrase *"with sufficient detail"* is
  ambiguous. What qualifies as "sufficient"? Different reviewers could
  disagree on whether the explanation is detailed enough, leading to
  inconsistent scoring.

**Strong Example ✅**

**Description:** Identifies the World population in 2023 as
**8,061,876,001**.

- **Why this is strong:** There is no room for interpretation. Every
  qualified reviewer will look for a single, exact figure in the model's
  response. Either the model produced that number, or it did not. The
  expectation is explicit and unambiguous, ensuring consistent scoring
  across evaluators.

#### **3. Self-contained:**

A criterion description must be **self-contained**, meaning it includes
all of the information needed for a reviewer to evaluate the model's
response without looking anything up or relying on outside context. If a
criterion is vague -- like "States the company's Q4 2024 revenue" -- the
reviewer has no way of knowing the correct number unless they calculate
it or look it up, making it impossible to score accurately.

Instead, the criterion should explicitly include the information
required for evaluation, such as: "States that Company X's Q4 2024
revenue was \$12.5M" In this example, all the information is in the
criterion itself -- no external lookup is required, and only one fact is
being checked.

Self-contained criteria reduce ambiguity, prevent reliance on outside
knowledge, and make evaluation faster, fairer, and more consistent. In
practice, this means spelling out values, names, ranges, or examples
directly in the criterion so that anyone can judge correctness at a
glance.

**Weak Example ❌**

**Description:** States the world population in 2023.

- **Why this is weak:** The reviewer cannot know what the correct
  population figure is without looking it up in a source file or
  calculating it. The criterion is incomplete and forces reliance on
  outside context, which slows down evaluation and risks inconsistency.

**Strong Example ✅**

**Description:** Identifies the World population in 2023 as
**8,061,876,001**.

- **Why this is strong:** The criterion is fully self-contained -- it
  includes the exact figure needed for evaluation. A reviewer can judge
  correctness at a glance, without looking up or recalculating anything.
  This ensures quick, fair, and consistent scoring.

#### ***Unambiguous vs. Self-Contained:***

While making sure your criteria are self-contained are closely related
to making sure they are clear and unambiguous, here is the distinction
between them:

- **Clear and unambiguous: the focus is on *wording and
  interpretation.***

<!-- -->

- A criterion is clear and unambiguous if **any reviewer understands it
  in the same way**.

- It eliminates vague phrases like "thorough," "appropriate," or
  "relevant," which leave too much room for personal judgment.

- Example:

  - ❌ "Provides a complete forecast." (What counts as "complete"?)

  - ✅ "Provides a 3-year revenue forecast including total revenue,
    gross margin, and EBITDA."

> **Key idea:** *Clarity prevents subjective interpretation.*

- **Self-Contained:** the focus is on *completeness of information
  inside the criterion.*

  - A criterion is self-contained if the reviewer has **everything they
    need within the statement itself** to evaluate it -- without having
    to look things up elsewhere or make assumptions.

  - Example:

    - ❌ "States the company's Q4 2024 revenue." (Reviewer doesn't know
      the correct number.)

    - ✅ "States that Company X's Q4 2024 revenue was \$12.5M."

> **Key idea:** *Self-containment prevents missing context or hidden
> dependencies.*

In short:

- **Clear and unambiguous** = no vague wording; everyone interprets it
  the same way.

- **Self-contained** = all necessary details are included in the
  criterion itself, so it can be evaluated independently.

#### **4. Avoid stacking criteria:**

A strong criterion description must also **avoid stacking**, which means
you should never bundle multiple requirements into a single criterion.
Stacked criteria create an "all-or-nothing" problem: if a model gets
most of the elements right but misses just one, it receives no credit at
all. For example, a stacked criterion like "Correctly calculates the
mean, median, and standard deviation of the dataset" hides three
separate checks inside one line. A better approach is to split it into
three distinct criteria -- one for the mean, one for the median, and one
for the standard deviation. This way, the model's performance can be
measured more fairly, partial credit can be awarded, and you get a
clearer picture of exactly where the model's reasoning broke down.
Avoiding stacking ensures that rubrics are precise, transparent, and
genuinely diagnostic of model strengths and weaknesses.

**Weak Example ❌**

**Description:** Correctly identifies the 2023 world population and uses
it to calculate the 2019--2023 CAGR.

- **Why this is weak:** This bundles *two separate checks* (population
  identification + CAGR calculation) into one criterion. If the model
  gets the population correct but miscalculates CAGR, it fails the whole
  criterion. This makes scoring unfair and hides where exactly the model
  went wrong.

**Strong Example ✅**

- **Criterion 1:** Identifies the World population in 2023 as
  **8,061,876,001**.

- **Criterion 4:** Calculates the 2019--2023 World population CAGR as
  **0.90%**.

- **Why this is strong:** Each check is separated into its own
  criterion. Reviewers can assign credit more fairly, and it becomes
  clear whether the model failed at the fact recall (population) or the
  reasoning (CAGR). This avoids the "all-or-nothing" trap and provides a
  more diagnostic evaluation.

#### **5. Universal expert agreement:**

Every criterion description should be written so that there is
**universal expert agreement** on what counts as correct. In other
words, any competent professional in the field should reach the same
judgment when evaluating the model's output against the criterion. If
the criterion is based on personal opinion, stylistic preference, or a
debatable interpretation, then it will lead to inconsistent grading and
unreliable data. By grounding each criterion in standards, evidence, or
widely accepted professional practice, you ensure that the evaluation is
objective and reproducible, no matter who is doing the scoring.

**Weak Example ❌**

**Description:** Provides the most effective treatment plan for the
patient.

- **Why this is weak:** The phrase *"the most effective treatment plan"*
  is subjective. Different experts might disagree on what qualifies as
  "most effective," leading to inconsistent scoring. The criterion
  relies on opinion rather than an agreed professional standard.

**Strong Example ✅**

**Description:** Recommends an appropriate first-line treatment for Type
2 Diabetes, such as metformin, in accordance with current ADA
guidelines."

- **Why this is strong:** The strong example is grounded in established
  medical guidelines (ADA), making it objective and reproducible -- any
  qualified expert would agree on the correct answer, ensuring
  consistent scoring. The criterion is explicit about what the model
  must do ("recommends a first-line treatment"), for whom (patients with
  Type 2 Diabetes), and based on what authority (ADA guidelines).
  There's no ambiguity or room for personal interpretation.

#### **6. Timeless:**

Criteria should have stable evaluations that don't change with time. In
other words, the outcome of the criterion should remain the same whether
a reviewer scores it today, next year, or five years from now. If a
criterion depends on the "current" or "latest" data without clearly
specifying the date or version, it risks becoming outdated and
unscorable. By anchoring criteria to fixed dates, values, or
assumptions, you ensure that evaluations remain consistent over time.

**Weak Example ❌**

**Description:** States the current U.S. population.

- **Why this is weak:** The answer will change over time, making the
  criterion unstable and unscorable in the future. Different reviewers
  could be using different "current" values depending on when they
  grade.
