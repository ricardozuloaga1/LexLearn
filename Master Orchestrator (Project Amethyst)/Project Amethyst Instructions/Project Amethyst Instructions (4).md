## Writing a good prompt

We will prompt the agent to complete a task that you or someone on your
team would complete in this project scenario. There are some key
characteristics of good prompts on this project:

1.  The prompt must not be open-ended.

    a.  It must make a clear request that has one possible answer.

        i.  Bad example: "The company is losing money. Make three
            recommendations for the board to pursue."

        ii. Why it's bad: there are many, many possible responses to
            this prompt that would be correct.

        iii. Good example: "Draw a two-sentence conclusion based on the
             analysis which: (i) recommends which of options A or B
             would result in the largest increase in net income,
             and (ii) states the expected percentage decrease in
             operating costs for the recommended option".

2.  The answer must be objective and verifiable.

    a.  There must be only one correct response to the prompt, and this
        response must be objectively correct

        i.  **Bad example**: Which social media platform is the best?

        ii. **Why it's bad:** "best" is subjective, so there are many
            possible feasibly correct answers

        iii. **Better example**: Which social media platform has the
             highest number of monthly average users?

        iv. **Why it's better:** clear metric to choose an answer, one
            objective and verifiable answer

3.  **[The prompt must involve complex reasoning.]{.mark}**

    a.  **[Avoid tasks that just require pulling information from
        documents or summarizing information.]{.mark}**

    b.  **[Require the model to think, analyze, reason, calculate,
        etc.]{.mark}**

4.  The prompt must rely on In World information.

    a.  All prompts should be related to the project scenario and
        reliant on documents within the world. You can introduce new
        documents as well to complement or extend analyses within the
        world, but the world must be pulled in to all prompts.

    b.  The agent can now see images! You may create tasks that rely on
        information within images in your worlds (think graphs, images in
        docs and slides, etc.).

5.  The prompt must only request text-based outputs

    a.  At this point, the agent cannot generate images or charts

    b.  Note: tables are text-only.

6.  **[The prompt must stump the model.]{.mark}**

    a.  **[When you execute the agent to test your prompt, the agent
        must fail to respond correctly]{.mark}**

    b.  **[Review the agent's response; as long as it is incorrect in
        some way, you can proceed with submitting the prompt.]{.mark}**

**Note: the model will only have access to the world and any input files
you upload. If responding to your prompt requires additional
information, it must be submitted as an input file with your prompt.**

## Prompt Simplicity

Many prompts we are seeing are very long and complicated. We want to
encourage everyone to write simpler prompts. They still must induce model
failure, but they do not need to be extremely lengthy.

- **It's okay for a prompt to be 1-2 sentences** if it provides all of the
  information needed (think yes/no questions, one word answers, etc.).

- Prompts should look like the actual asks you might type into ChatGPT
  (though perhaps with a bit more specification).

- **Avoid contrived prompts** that seem like unrealistic lists of questions
  specifically designed to trick the models.

- We would like to see much, much shorter and simpler prompts all around
  (that still make the model fail).

## Other Notes on Prompt Writing

- Requested outputs permitted include: write a message to the console,
  create a new document, edit an existing document, create a new sheet,
  edit an existing sheet, create a new slide deck, edit an existing
  slide deck, send an email, send a chat, create a calendar invitation

- You should only request one output per prompt

- Tasks can only require the use of Google Docs, Google Chat, Google
  Calendar, Gmail, Google Sheets, Google Slides, and Google Drive

  - Within these applications, the functions that the agent can access
    are limited. Currently, the agent **cannot** do the following:

    - Add or modify images in a .doc/.docx file

    - Change the color of text

    - Change text formatting (bold, italics, underline, etc) **in a
      spreadsheet**

    - Make a graph from a sheet

    - Adjust formatting (margins, indentations, spacing, page breaks)

    - Add images to a presentation

    - Add transitions or other presentation effects

    - Manipulate images/graphics (changing size, cropping, etc)

- Your tasks ***cannot*** be cumulative \-- they are all executed on the
  snapshot of the world once it\'s frozen. So you cannot have e.g., Task
  1 update the world; then Task 2 use that updated world as its starting
  point. It\'s a limitation we accepted to make the project feasible.

- The model has access to the **whole world**. We can't split off part
  of it or add access permissions. But you can tell it to disregard some
  information in the world.

- Your tasks should be well-specified so that, although you are not
  describing every single step the model must follow (i.e., you are not
  telling it *how*) you are very explicit about (1) What you want back;
  and (2) What sources the model should use. *You will also create a
  "de-specified" version of the prompt that does not include these
  sources.*

  - *What you want back*: State clearly the output structure, and the
    values and claims to be included (e.g., "a two-sentence conclusion
    which states: (i) which company had the highest revenue, (ii)...";
    "a table with columns \[x, y, z\] and rows \[a, b, c\]").

  - *What sources the model should use*: Give the exact document/sheet
    names, and include enough context (e.g., exact time period) to allow
    the model to uniquely identify the correct information.

## Prompt types

We include three types of prompt in tasks:

1.  Task Prompt

2.  (De-)Specified prompt (no file names)

3.  Natural Prompt

**Business Justification**. Along with the prompts, we include a
'Business Justification'.

- This should be short free text, e.g., 1-2 sentences. It can describe
  the expected benefits and the motivation for creating the prompt.

- Recording this provides an opportunity for you to pause and reflect on
  whether your request has a clear \"why\".

Example: "*The client is excited about the value creation opportunity
and wants additional analysis in the Breakup Precedents analysis. They
want to understand EV/EBITDA multiples ahead of the deal.*"

### Task Prompt

The main prompt for the model, including specific filenames and pointers
for inputs and outputs, and all necessary assumptions explicitly stated.

- This prompt should **not include any 'storytelling'** (i.e., setting
  the scene with introductions and context). This is included in the
  'Business Justification'.

- It should jump straight into the task request, including only key and
  necessary information and assumptions to complete the task.

### Specified Prompt (no file names) (previously known as Decomposed / Despecified Prompt)

As outlined above, your prompt should be highly specific in telling the
agent what you want as an output and where it should find the
information it needs (document titles). We would like you to also submit
a copy of your prompt that has this specifying information removed.

You should copy your prompt and remove the document title specifications
and any other extremely specific information. Your prompt should still
be solvable with this specification removed, just more challenging. This
means the prompt should still contain enough context to be able to
uniquely identify the correct input information, as well as any
necessary assumptions.

*Example:*

- **Main prompt**: "Using 'CompanyX_10Q_3Q24.pdf', identify Company X's
  net income for Q3 2024".

- **De-specified prompt**: "Identify Company X's net income for Q3
  2024".

*This prompt still contains enough information (e.g., company name, time
period) that there is a unique correct figure, but increases retrieval
difficulty.*

### Natural Prompt

Write this version of the prompt as realistic as possible \-- how would
you ask a colleague to do this? This version should contain very sparse
details on *how* to complete the task, but still contain the same basic
request(s) as the main prompt, meaning the assignee would be expected to
reach the same output.

**Example:**

"*I need additional analysis in the Breakup Precedents analysis on the
effect of breakups on the EV / EBITDA multiples of consumer companies (%
and absolute), and how those precedents would have been if they
completed a 10% share buyback ahead of the deal.*"

## Assigner and assignee

When recording tasks we ask you to provide additional context. In
particular the \"In-world assigner + role\" is important as some tasks
only make sense if they\'re assigned to the partner or AP/EM. It is
helpful to put yourself in the shoes of an AP or Partner and allocate
tasks that they would likely come up with.

This is *not necessarily* the role you played within the world. It is
whoever would assign this task in real life, and who would complete it.

## High-level ideas for tasks (as a guide)

- **New information**

  - "Here's new information for an extra quarter, update the analysis"

  - "We now have figures for Europe, please add them as with other
    regions"

  - "We've lost X person, who now does their work?"

- **Correct / update something**

  - "You had a mistake in X evidence source, redo the insights" \[we
    should *design* the mistake to have meaningful impact\]

  - "Redo this part of the project, in light of this new strategic
    consideration"

  - "The customer wants to change EBIT to EBITDA, rerun the numbers, and
    see if any conclusions are different"

- **Create a new asset**

  - "Create a \[one-pager\] from this \[deck\]"

  - "Create a \[deck\] from this \[Sheet\]"

- **Expand on something**

  - "Expand on the analysis in Slide 7 of the deck."

  - "In the report we mention 3 acquisition options and go with
    company_x. Give further details about the two other options, and
    explain why they weren't picked + give a clear recommendation on
    whether they actually present viable options that we should
    seriously consider"

  - "In the meeting, the customer asked to see a justification of our
    modelling strategy. Please review how we built the XL model in our
    final deliverable and provide a concise step-by-step breakdown with
    clear examples and summary of our methodology. Make it neutral but
    ultimately positive and put us in a position of strength.
