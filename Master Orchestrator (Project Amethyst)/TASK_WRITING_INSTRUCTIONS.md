# Task Writing Instructions for RL Studio

## Overview
This document provides instructions on how to prepare the writing phase of the assignment in RL Studio.

## Getting Started

### Main Interface
When you open RL Studio, you'll see the main homepage with all the worlds. You can click on a specific world (e.g., Consulting World 112) to see all the documents that have been uploaded.

### Creating a Task
1. Navigate to "Writing Tasks" → "Start Writing a Task"
2. Select your world from the dropdown
3. Create a new task

## Task Interface Components

### Task Name
- Auto-generated random set of numbers and letters
- **No need to change this** - leave the generated titles as they are
- These are just anonymized indicators

### Task Prompt
This is where you write your actual prompt. Key requirements:

#### Prompt Simplicity
- **Prompts should be simpler and shorter** - it's okay for a prompt to be 1-2 sentences if it provides all needed information
- Prompts should look like actual ChatGPT asks (though with more specification)
- Avoid contrived, unrealistic lists of questions designed to trick models
- Still must induce model failure, but don't need to be extremely lengthy

#### Critical Requirements for Prompts
1. **Cannot be open-ended** - Must have a verifiable outcome
   - You must be able to say with confidence: "Did the agent model complete this task correctly? Yes or no."
   - There must be **one possible correct answer** to your prompt
   - Avoid subjective requests
   - Avoid overly broad tasks

2. **Must be difficult enough to induce model failure**
   - The task should be challenging enough that at least one model run will fail with a critical error

3. **Must be highly specific**
   - Explicitly include document names and file extensions
   - Example: "Use the Seercode deck from May (Seercode_CO_v3_2025.pptx) and this other doc to do the analysis"
   - Don't use vague references like "the deck" - use the actual filename

4. **Must rely on in-world information**
   - The prompt must be related to the project scenario
   - It must actually rely on files in the world
   - The agent should need to search through the world to find the right files

#### Common Mistakes to Avoid
- **Too broad/vague**: "Summarize the interview and write three recommendations" - this has many possible correct answers
- **Not specific enough**: Not including exact document titles
- **Not using in-world files**: Prompts that don't require the agent to search through uploaded documents

### D-Specified Prompt
- Copy your main prompt and paste it here
- **Remove the specificity** - remove exact document names
- Example: Instead of "Use COV1.pptx", say "Use the first version of your code deck"
- If specificity isn't important, you might just say "Execute this prompt" or "Do this task"
- The value: This allows testing whether the model struggles with locating information vs. doing the analysis

### Assigner/Assignee
- In real life, who would assign this task and who would complete it?
- Example: A partner assigns it to an associate

### Input Files
- List any in-world files that your prompt relies on
- List them by their titles here

### Completion Steps
- Write a bulleted overview of how you would approach this task
- Focus on **specific mechanical steps** you would go through
- Example:
  - Copy the sheet to remove company A3
  - Redo average calculation
  - Update [specific field]
- This is about the actual actions you take, not the analytical/reasoning steps
- Similar to scaffolding, but more focused on mechanical actions

### Expected Outcome
- Choose from the dropdown what you expect the agent to do
- Options include: edit an existing sheet, write a normal message response, etc.

### Expected Time
- How long you expect this would take if you were to do this task
- Example: "2 hours"

### Notes Field
- Write details about how the agent failed (if it did)
- Document what errors occurred
- This helps your reviewer verify that the agent's response was incorrect

## Running the Agent

1. Fill in all the fields above
2. Click "Run Trajectory"
3. **Select all three orchestrators** (select all three models)
4. Press "Run Trajectory"
5. Wait for all three runs to finish
6. You can click into any run to see what's happening

### Success Criteria
- **At least one of the three runs must have a critical error**
- This indicates that the model has failed
- Read the response to identify the critical mistake

### What Counts as a Critical Mistake
- **DOES count**: Failures in reasoning, execution, or logic
- **DOES NOT count**: 
  - Style/formatting issues (e.g., asked for bullets but got paragraphs)
  - Minor word count issues (e.g., asked for <500 words, got 550)
  - We're looking for issues with execution and reasoning, not style

## Golden Response

The golden response should be a **perfect response to your prompt** - exactly what you expect the model to output, exactly how you or a colleague would do it.

### How to Create Golden Response
- **If you asked for a new sheet**: Upload the new sheet (Add Files → Upload)
- **If you asked for a text response**: Type it in the text field
- **If you asked for docs/slides**: Upload the new or edited file
- **Naming**: If you say "create a new doc titled X", your golden response should be titled the same thing

### Important Note on Intermediate Steps
- We are looking to assess **final outputs only**
- If your question is "Should the company do A or B?" and it takes 10 intermediate steps, the golden response and rubric should only be related to the final output
- **However**, if you want to see intermediate steps, make it explicit in your prompt:
  - Example: "The company wants to know if it should do A or B. Please perform the analysis to decide. Include in your final response: the modified Excel model AND a conclusive recommendation on A or B."
- Then reflect those intermediate steps in the rubric as well

## Rubric Writing

### High-Level Principles

1. **Perfect one-to-one match with prompt**
   - Everything asked for in your prompt should be covered in your rubric
   - Your rubric should NOT cover anything not outlined in your prompt
   - They need to be a perfect matchup
   - Only assess final outputs (unless intermediate steps are explicitly requested in the prompt)

2. **Number of criteria**
   - **Target range: 5-15 criteria (preferred)**
   - Hard minimum: 1 criterion
   - Hard maximum: 25 criteria
   - Minimum criteria requirement has been eliminated
   - If you're having trouble staying in range, touch base with reviewers

3. **Scope your prompt accordingly**
   - Consider the 5-15 criteria target range when writing your prompt
   - Simpler prompts with shorter rubrics are encouraged
   - If you're asking questions that require 8 sub-questions (8 criteria each), limit how many of those you include

4. **One final output only**
   - You can only ask for one final output (one document, one sheet, etc.)

### Rubric Academy Principles (Still Apply)
- Criterion descriptions are descriptive statements that can be assessed as pass or fail
- All criteria are specific, precise, not stacked
- All criteria are self-contained

### Specific Field Guidelines

#### Criterion Description
- Similar to rubric academy
- Descriptive statement that can be assessed as pass/fail

#### Tag (What is being assessed)
Choose what is being assessed by this criterion:
- **Statement**: Just stating a fact (e.g., "States that Company X's primary product is Y")
- **Numerical Reasoning**: Doing some kind of calculation, decision based on numbers
- **Qualitative Reasoning**: Other types of reasoning
- **Style/Formatting**: Creates a new document titled X, lists results in bulleted list, output is less than 500 words, etc.
- **Editing an Existing File**: Assessing whether the agent made direct edits to a file (e.g., "adds column C" or "updates the value in column B")

*Note: These may be condensed in the coming days, likely all "Statement" types will be combined.*

#### Criteria Explanation
- **Optional field** - add reasoning behind the criterion if necessary
- Primarily to help your reviewer
- Should NOT contain essential information
- Examples: the formula used, the calculation, legal background of why something is correct
- Just helpful context for the review team

#### Modality
- **Don't change this** - always "Free Text"
- The model can only take in text and only ask for text-based outputs
- **Note:** The agent can now see images! You may create tasks that rely on information within images in your worlds (think graphs, images in docs and slides, etc.)

#### Negative Criterion
- **New field for this project**
- Idea: It is worse for the model to do something incorrectly than to not do it at all
- Include a "mirrored negative" to penalize the model for getting something wrong

**Important Rules:**
- **Only apply for calculations and value-based answers**
- Example: 
  - Positive: "States that the growth rate for the company in 2025 was 2%"
  - Negative: "States that the growth rate for the company is a value other than 2%"
- This is a positively phrased criterion that the model will lose points for doing
- Should be for doing the wrong behavior
- **Never use**: "Does not do X", "Fails to do Y", etc. - these are not allowed

#### Reference Files
- **Trickiest field** - use carefully
- **When to use**: When you cannot grade a criterion without referencing another file
- Usually when you are updating/editing a document or copying information from a document

**Example of correct use:**
- Prompt: "Copy the 2024 revenue spreadsheet and add a new column with these values and calculate the average"
- Criterion: "Makes a copy of the 2024 revenue spreadsheet"
- Reference file: "2024 revenue spreadsheet" - because the only way to know if it copied the original file is to compare it to the original file

**When NOT to use:**
- **Don't use to escape self-containment**: If you say "States the average value of Company 5", you should state that value within the criteria itself - don't reference a file
- **Don't treat as source file**: This is not about where information came from
- **Only use to compare**: Agent's output to an original file to verify that something has been done

#### Dependencies
- Pretty similar from rubric academy
- Any dependent criteria - any criteria on which the original is dependent
- If getting #1 wrong means you can't get #2 right, then #2 is dependent on #1
- **Only list immediately preceding dependency**
  - If #3 depends on #2, and #2 depends on #1, for #3 you only list #2 (not #2 and #1)

#### Primary Objective
- This field will be eliminated
- All criteria should be related to the primary objective because they should all respond to things explicitly requested in the prompt

### Specific Writing Guidelines

1. **No numerical ranges**
   - If you have a calculation, put the final answer (the only answer)
   - Include rounding instructions in your prompt if needed
   - Example in prompt: "Do not round intermediate steps. Round final outputs to the hundredths place (two decimal points)"
   - This ensures there is only one possible answer

2. **Avoid opinionated phrases**
   - Don't use: "correctly", "properly", etc.
   - Instead of: "Calculates correctly that the average is 18.5"
   - Use: "States that the average is 18.5"
   - Make sure your copy editing is correct

## Running Models and Understanding Failures

### Which Prompt Does the Agent Get?
- The agent **only gets your original (specific) prompt**
- It does NOT get the d-specified prompt
- The d-specified prompt is for research purposes to understand what the model struggles with

### Understanding Why It Failed
- If the model fails, you can scroll through the trajectory to see why
- If it fails because it can't locate a file you asked it to find:
  - Go into the world within RL Studio
  - Verify that the file is actually there
  - If the file is there, that is a valid case of failure

## Summary Checklist

Before submitting a task, ensure:
- [ ] Task prompt is specific, not open-ended, and has one correct answer
- [ ] Prompt is difficult enough to induce model failure
- [ ] Prompt explicitly references in-world files by name
- [ ] D-specified prompt removes specificity appropriately
- [ ] Assigner/Assignee filled in
- [ ] Input files listed
- [ ] Completion steps written (mechanical actions)
- [ ] Expected outcome selected
- [ ] Expected time filled in
- [ ] All three orchestrators run
- [ ] At least one run has a critical error (failure in reasoning/execution)
- [ ] Golden response uploaded/created (perfect example)
- [ ] Rubric has 5-15 criteria (preferred), minimum 1, maximum 25
- [ ] Rubric perfectly matches prompt (one-to-one)
- [ ] All criteria are self-contained and specific
- [ ] Negative criteria included for all calculations
- [ ] Reference files only used when comparing to original files
- [ ] No numerical ranges in criteria
- [ ] No opinionated phrases ("correctly", etc.)

## Questions?

If you have questions, feel free to follow up with reviewers or the team.

