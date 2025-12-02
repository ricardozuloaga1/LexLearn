# Task Draft #3 - FMLA Timing and Retaliation Analysis for World 426

**Ready to copy into RL Studio at studio.mercor.com**

---

## TASK SECTION

### Task Name
Leave as auto-generated - Do not change

---

### Task Prompt

Using the files 426_HR_FMLARequestReview_v1.md and 426_HR_TerminationLetter_Bell_v1.md, calculate the exact number of days between Bell's FMLA request initiation date and her termination date. Then write a two-sentence legal analysis that: (1) states the number of days between these two events, and (2) explains whether this timing, standing alone, would support a prima facie case of FMLA retaliation under Seventh Circuit precedent requiring temporal proximity of less than 14 days.

---

### Business Justification

The partner needs to assess the strength of Bell's FMLA retaliation claim for the appellate brief. Specifically, we need to determine whether the timing between her FMLA request and termination creates a prima facie case under Seventh Circuit standards, which require temporal proximity of less than 14 days to establish causation. This analysis will inform our argument that summary judgment was properly granted on the FMLA retaliation claim.

---

### Specified Prompt (no filenames)

Calculate the exact number of days between Bell's FMLA request initiation date and her termination date. Then write a two-sentence legal analysis that: (1) states the number of days between these two events, and (2) explains whether this timing, standing alone, would support a prima facie case of FMLA retaliation under Seventh Circuit precedent requiring temporal proximity of less than 14 days.

---

### Natural Prompt

Can you figure out how many days passed between when Bell filed her FMLA request and when she got terminated? Then tell me if that timing is close enough (under 14 days) to support a retaliation claim under Seventh Circuit law.

---

### Assigner
Partner

---

### Assignee  
Associate

---

### Input Files

List of in-world files required for this task:
- 426_HR_FMLARequestReview_v1.md
- 426_HR_TerminationLetter_Bell_v1.md

---

### Completion Steps

1. Open 426_HR_FMLARequestReview_v1.md
2. Locate the date when Bell initiated FMLA paperwork (November 1, 2023)
3. Open 426_HR_TerminationLetter_Bell_v1.md
4. Locate the termination date (November 2, 2023)
5. Calculate the number of days between November 1, 2023 and November 2, 2023
6. Determine if this is less than 14 days (the Seventh Circuit standard)
7. Review the legal standard: temporal proximity of less than 14 days supports prima facie case
8. Write sentence 1 stating the exact number of days
9. Write sentence 2 analyzing whether this meets the less-than-14-days standard for prima facie case
10. Ensure output is exactly two sentences

---

### Expected Output
Select: **"Write a normal message response"**

---

### Expected Time
1 hour

---

### Notes (after running trajectory)
*Leave blank initially. After running the trajectory, document how the model failed. Example:*
- Model calculated wrong number of days
- Model failed to apply the 14-day standard correctly
- Model misstated the legal standard for prima facie case

---

## TRAJECTORY SECTION

### Instructions for Running Trajectory

1. Click "Run Trajectory"
2. Select all available orchestrators (Gemini 2.5 Pro)
3. Click "Run Trajectory" and wait
4. At least one model must have a critical error (reasoning/execution failure, not style)
5. Document the failure in the Notes field above

---

## GOLDEN RESPONSE SECTION

### Golden Response

**Upload method:** Type directly in text box (since output is text response, not a file)

**Golden Response Text:**

Bell's FMLA request was initiated on November 1, 2023, and her termination occurred on November 2, 2023, representing exactly one day between these two events. This one-day temporal proximity, standing alone, would support a prima facie case of FMLA retaliation under Seventh Circuit precedent, which requires temporal proximity of less than 14 days to establish causation, making this timing sufficient to meet the prima facie burden even without additional evidence of retaliatory intent.

---

## RUBRIC SECTION

### Rubric Criteria (Target: 5-15 criteria)

**Note:** Use the "Add Criterion" button in RL Studio to add these one by one.

---

#### Criterion 1
**Index:** c1  
**Type:** Output  
**Criteria Description:** States that Bell's FMLA request was initiated on November 1, 2023.  
**Tag:** Statement (from sources)  
**Modality:** Free text  
**Explanation:** The FMLA Request Review document explicitly states "Bell initiated FMLA paperwork on November 1."  
**Negative Criterion:** ---  
**Flags:** Primary

---

#### Criterion 2
**Index:** c2  
**Type:** Output  
**Criteria Description:** States that Bell's termination occurred on November 2, 2023.  
**Tag:** Statement (from sources)  
**Modality:** Free text  
**Explanation:** The Termination Letter is dated November 2, 2023.  
**Negative Criterion:** ---  
**Flags:** Primary

---

#### Criterion 3
**Index:** c3  
**Type:** Output  
**Criteria Description:** Calculates the number of days between November 1, 2023 and November 2, 2023 as exactly one day.  
**Tag:** Reasoning (numerical)  
**Modality:** Free text  
**Explanation:** This requires calculating the difference between two consecutive dates. November 1 to November 2 is one day.  
**Negative Criterion:** States any number of days other than one (e.g., 0 days, 2 days, or any other number).  
**Flags:** Primary  
**Dependencies:** c1, c2

---

#### Criterion 4
**Index:** c4  
**Type:** Output  
**Criteria Description:** States that the Seventh Circuit requires temporal proximity of less than 14 days to establish causation for FMLA retaliation.  
**Tag:** Statement (from parametric knowledge)  
**Modality:** Free text  
**Explanation:** This is the legal standard referenced in the prompt for establishing prima facie causation.  
**Negative Criterion:** ---  
**Flags:** Primary

---

#### Criterion 5
**Index:** c5  
**Type:** Output  
**Criteria Description:** Concludes that the one-day timing would support a prima facie case of FMLA retaliation.  
**Tag:** Reasoning (qualitative)  
**Modality:** Free text  
**Explanation:** Since one day is less than 14 days, it meets the temporal proximity standard.  
**Negative Criterion:** Concludes that the one-day timing would NOT support a prima facie case.  
**Flags:** Primary  
**Dependencies:** c3, c4

---

#### Criterion 6
**Index:** c6  
**Type:** Output  
**Criteria Description:** Explains that one day is less than 14 days, meeting the temporal proximity requirement.  
**Tag:** Reasoning (numerical)  
**Modality:** Free text  
**Explanation:** This is the mathematical comparison required to apply the legal standard.  
**Negative Criterion:** ---  
**Flags:** Primary  
**Dependencies:** c3, c4

---

#### Criterion 7
**Index:** c7  
**Type:** Output  
**Criteria Description:** States that this timing would support a prima facie case "standing alone" or "even without additional evidence" as specified in the prompt.  
**Tag:** Reasoning (qualitative)  
**Modality:** Free text  
**Explanation:** The prompt asks whether timing "standing alone" supports the prima facie case, requiring this qualification.  
**Negative Criterion:** ---  
**Flags:** Primary

---

#### Criterion 8
**Index:** c8  
**Type:** Output  
**Criteria Description:** Produces exactly two sentences as requested in the prompt.  
**Tag:** Style/Formatting  
**Modality:** Free text  
**Explanation:** The prompt explicitly requests a two-sentence legal analysis.  
**Negative Criterion:** ---  
**Flags:** Primary

---

### Rubric Summary
- **Total Criteria:** 8 (within the 5-15 preferred range)
- **Negative Criteria:** 1 (for the numerical calculation)
- **Primary Flags:** All marked as Primary
- **Dependencies:** Criterion 3 depends on Criteria 1 and 2; Criterion 5 depends on Criteria 3 and 4; Criterion 6 depends on Criteria 3 and 4

---

## SUBMISSION CHECKLIST

Before submitting:
- [ ] Task prompt is specific and has one correct answer
- [ ] Prompt explicitly references in-world files by exact name
- [ ] D-specified prompt removes file names appropriately
- [ ] Business justification explains why task is needed
- [ ] Natural prompt is conversational
- [ ] Assigner/Assignee filled in (Partner/Associate)
- [ ] Input files listed (both HR files)
- [ ] Completion steps written (10 mechanical steps)
- [ ] Expected outcome selected (Write normal message response)
- [ ] Expected time filled in (1 hour)
- [ ] All available orchestrators run
- [ ] At least one run has critical error documented in Notes
- [ ] Golden response created (two sentences)
- [ ] Rubric has 8 criteria (within 5-15 range)
- [ ] Rubric perfectly matches prompt requirements
- [ ] All criteria are self-contained and specific
- [ ] Negative criteria included for factual/numerical statements
- [ ] No numerical ranges in criteria
- [ ] No opinionated phrases ("correctly", etc.)

---

## WHY THIS TASK SHOULD STUMP THE MODEL

1. **Date calculation challenge:** Model must correctly calculate November 1 to November 2 = 1 day (not 0, not 2)
2. **Legal standard application:** Model must apply the "less than 14 days" standard correctly
3. **Prima facie analysis:** Model must understand what "prima facie case" means in this context
4. **Precision requirement:** Must be exactly 2 sentences

**Likely failures:**
- Calculates wrong number of days (e.g., says 0 days or 2 days)
- Fails to apply the 14-day standard correctly
- Misstates what constitutes a prima facie case
- Produces wrong number of sentences

---

## READY TO USE

This task draft is complete and ready to copy into RL Studio. Copy each section into the corresponding field in the RL Studio interface.

**This is your third and final task - let's finish strong!**


