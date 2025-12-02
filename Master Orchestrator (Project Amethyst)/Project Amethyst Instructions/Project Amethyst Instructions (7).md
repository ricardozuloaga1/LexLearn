# Working in RL Studio

RL Studio has had a makeover! You can watch this loom for a full walk
through, but this section will take you through step-by-step how to
write a prompt and rubric in RL Studio.

## Setting up your account

1.  Create an account at
    [[studio.mercor.com]{.underline}](http://studio.mercor.com)

    a.  If you already have an account from the old website, no need to
        create a new one -- just sign in with existing credentials.

    b.  If you do not have an account, click here and sign in with your
        **personal gmail.**

        i.  When you first create an account, you will see this message.
            This is normal; we will add you to the campaign before task
            writing begins.

![](media/image2.png){width="4.546875546806649in"
height="1.778834208223972in"}

2.  Once we add you to the campaign, you will see this dashboard.

    a.  Select "Annotation Tasks" to get started writing your tasks

3.  When you get to the Annotation Tasks page, select your world from
    the drop down in the top right corner.

![](media/image1.png){width="8.521615266841644in"
height="2.9892235345581804in"}

## Creating a task

4.  Once you select the correct world, click the "Create Task" button to
    create a new task. **Note: you will be able to see all of the tasks
    written for your world. Feel free to review these tasks to make sure
    you are not writing tasks too similar to other members of your
    world, but do not copy other tasks.**

### Section: 'Task'

5.  Complete the following fields in the '**Task**' section:

    a.  **Task Name**: Randomly assigned

    b.  **Task Prompt**: The main prompt for your task (see [[Writing a
        good
        prompt]{.underline}](?tab=t.pwms7nopd766#heading=h.1x7s712vpxy9)).

    c.  **Specified Prompt (no filenames)** : As main prompt but without
        specific file names and very specific pointers to input
        locations. See guidance
        [[here]{.underline}](?tab=t.pwms7nopd766).

    d.  **Natural Prompt:** How would you make this request to a
        colleague? See guidance
        [[here]{.underline}](?tab=t.pwms7nopd766#heading=h.1ob8gx5ca30n).

    e.  **Business Justification.** Brief context and justification for
        the task, as relates to the project. Guidance
        [[here]{.underline}](?tab=t.pwms7nopd766#heading=h.1ob8gx5ca30n).

    f.  **Task Input Files**: Upload any additional files required
        specifically for your task which are [not already contained
        within the world]{.underline}.

    g.  **Assigner and Assignee**: See guidance
        [[here]{.underline}](?tab=t.pwms7nopd766).

    h.  **Input Files**: List the complete filenames for all [in-world
        files]{.underline} required for the task.

    i.  **Completion Steps**: Describe each step (extraction, reasoning,
        and output) the model would need to take to satisfy the prompt
        and produce a correct response.

    j.  **Expected Output**: Select the output format requested in the
        prompt, which should match with the output format of the golden
        response.

    k.  **Expected Time**: Expected time for the assignee to complete
        this task in the real world (e.g., "2 hours").

    l.  **Notes** (after running 'Trajectory' below): Describe the
        failures in the model's output to the prompt.

### Section: 'Trajectory'

6.  After populating the 'Task' section, use 'Run Trajectory' to execute
    the 3 models on your prompt.

7.  Once completed, click on the 'Completed' trajectory to view model
    output.

    a.  Files which have been added or edited by the model will appear
        under 'File Comparison' and can be downloaded for inspection
        using 'View Files'.

8.  Check the output produced by the model and verify that at least one
    model contains at least one material failure (e.g., incorrect
    number, false claim).

    a.  If all 3 models produce a 100% correct response, return to add
        reasoning complexity to your prompt and repeat the trajectory
        until failure is induced.

### Section: 'Golden Response'

9.  Upload your 'Golden Response' file for prompts which request new or
    edited files, or add directly in the text box for prompts which
    request direct console output. See [[Golden
    Responses]{.underline}](?tab=t.alphb4urlnik#heading=h.rvunmr83cwxj).

### Section: 'Rubric'

10. Create a set of rubric criteria for your prompt and golden response,
    following the guidance for each field set out in
    [[Rubrics]{.underline}](?tab=t.yyydi5ui9boj#heading=h.61wjkupl04av).

### Submitting for review

11. Make **final checks on your task**:

    a.  Verify that everything requested in the prompt appears in the
        golden response, and is evaluated in the rubric.

        i.  Verify that everything evaluated in your rubric and
            appearing in your golden response is requested in the
            prompt.

    b.  Check that all task and rubric fields are populated in line with
        the relevant guidance.

12. Add details of model failure to the 'Notes' field in the Task
    section (e.g., "*GPT: \~30% of output values incorrect by a small
    margin*").

13. Include a link to interim calculations in the 'Supporting
    Calculations' field if applicable. These do not need to be a full
    gold response - rough calculations can help reviewers check the
    prompt. Make sure this file is publicly accessible by link.

14. Submit your task for review.

*Do not complete 'Expert Grading' until your task has been approved by a
reviewer.*

## Review process

A reviewer will check your task and return one of the following
statuses:

**Needs Edits**: Work with the reviewer to implement the required
revisions.

**Approved**: [Move on to complete 'Expert Grading']{.underline} and run
'LLM Grading' as instructed in [[this Loom
video]{.underline}](https://www.loom.com/share/aebe45e393734332b23cbd5eab5897f9).
The grading must be completed on a model trajectory which:

- Was run on the final version of the prompt.

- (Ideally run on a trajectory which has at least some results, rather
  than a catastrophic failure to produce output, if options allow)

Your task is now finalized.
