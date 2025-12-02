# Task Draft #6 - Fitness-for-Duty Transportation Liability for World 426

**Ready to copy into RL Studio at studio.mercor.com**

---

## TASK SECTION

### Task Name
Leave as auto-generated - Do not change

---

### Task Prompt

Using the files 426_Medical_FitnessForDutyExam_EDRecord_v1.md, 426_Emails_AmanteToSacreblue_v1.md, and 426_Policies_DrugAlcoholUsePolicy_v1.md, write a two-sentence analysis that: (1) states whether the hospital violated its Drug & Alcohol Use Policy Section IV(5) transportation requirement when discharging Bell from the fitness-for-duty evaluation, and (2) identifies the specific policy language that was violated or the specific reason why no violation occurred.

---

### Business Justification

The partner needs to assess potential hospital liability for allowing Bell to drive herself home after the fitness-for-duty evaluation, given that the policy requires employees deemed unfit for duty to be released to family or sent home via taxi/rideshare. This analysis will inform our argument that any procedural issues in the fitness-for-duty process do not affect the legitimacy of the termination decision, which was based on separate evidence of drug diversion and policy violations.

---

### Specified Prompt (no filenames)

Write a two-sentence analysis that: (1) states whether the hospital violated its Drug & Alcohol Use Policy Section IV(5) transportation requirement when discharging Bell from the fitness-for-duty evaluation, and (2) identifies the specific policy language that was violated or the specific reason why no violation occurred.

---

### Natural Prompt

Did the hospital break its own policy when they let Bell drive herself home after the fitness exam? What does the policy actually say about transportation?

---

### Assigner
Partner

---

### Assignee  
Associate

---

### Input Files

List of in-world files required for this task:
- 426_Medical_FitnessForDutyExam_EDRecord_v1.md
- 426_Emails_AmanteToSacreblue_v1.md
- 426_Policies_DrugAlcoholUsePolicy_v1.md

---

### Completion Steps

1. Open 426_Policies_DrugAlcoholUsePolicy_v1.md
2. Locate Section IV "Investigation Procedure"
3. Find subsection 5 "Transportation" which states employees deemed unfit must be released to family or sent home via taxi/rideshare, not drive themselves
4. Open 426_Medical_FitnessForDutyExam_EDRecord_v1.md
5. Review the "Assessment" section to determine if Bell was deemed "unfit for duty"
6. Review the "Disposition" section to see how Bell was discharged
7. Note the physician's statement: "Given she denied someone picking her up and appeared 'alert enough to drive,' I medically cleared her for discharge"
8. Determine if Bell was deemed "unfit for duty" (the policy trigger) or "medically cleared" (no policy trigger)
9. Open 426_Emails_AmanteToSacreblue_v1.md
10. Review Sacreblue's email for any mention of transportation arrangements
11. Determine if the hospital violated the transportation policy
12. If violation: identify the specific policy language (Section IV(5) requirement)
13. If no violation: identify the reason (Bell was medically cleared, not deemed unfit)
14. Write sentence 1 stating whether policy was violated
15. Write sentence 2 identifying specific policy language or reason for no violation
16. Ensure output is exactly two sentences

---

### Expected Output
Select: **"Write a normal message response"**

---

### Expected Time
1 hour

---

### Notes (after running trajectory)
*Leave blank initially. After running the trajectory, document how the model failed. Example:*
- Model incorrectly stated policy was violated
- Model misidentified the policy trigger (unfit vs. medically cleared)
- Model failed to cite specific policy language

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

The hospital did not violate its Drug & Alcohol Use Policy Section IV(5) transportation requirement because Bell was medically cleared for discharge rather than deemed unfit for duty. Section IV(5) requires transportation arrangements (family pickup or taxi/rideshare) only when an employee is "deemed unfit for duty," but the ED physician's assessment stated Bell was "medically cleared for discharge" and appeared "alert enough to drive," meaning the policy's transportation requirement was not triggered since she was not classified as unfit.

---

## RUBRIC SECTION

### Rubric Criteria (Target: 5-15 criteria)

**Note:** Use the "Add Criterion" button in RL Studio to add these one by one.

---

#### Criterion 1
**Index:** c1  
**Type:** Output  
**Criteria Description:** States that the hospital did NOT violate the Drug & Alcohol Use Policy Section IV(5) transportation requirement.  
**Tag:** Reasoning (qualitative)  
**Modality:** Free text  
**Explanation:** The policy requires transportation only when employee is "deemed unfit for duty," but Bell was "medically cleared for discharge," so the requirement was not triggered.  
**Negative Criterion:** States that the hospital DID violate the transportation requirement.  
**Flags:** Primary

---

#### Criterion 2
**Index:** c2  
**Type:** Output  
**Criteria Description:** Identifies that Section IV(5) of the Drug & Alcohol Use Policy requires transportation arrangements (family pickup or taxi/rideshare) when an employee is "deemed unfit for duty."  
**Tag:** Statement (from sources)  
**Modality:** Free text  
**Explanation:** This is the specific policy language that defines when the transportation requirement applies.  
**Negative Criterion:** ---  
**Flags:** Primary

---

#### Criterion 3
**Index:** c3  
**Type:** Output  
**Criteria Description:** States that Bell was "medically cleared for discharge" rather than deemed unfit for duty.  
**Tag:** Statement (from sources)  
**Modality:** Free text  
**Explanation:** The ED record explicitly states "I medically cleared her for discharge," which is the key distinction that prevents the policy violation.  
**Negative Criterion:** States that Bell was deemed unfit for duty.  
**Flags:** Primary

---

#### Criterion 4
**Index:** c4  
**Type:** Output  
**Criteria Description:** Explains that the transportation requirement applies only when an employee is "deemed unfit for duty," and since Bell was medically cleared, the requirement was not triggered.  
**Tag:** Reasoning (qualitative)  
**Modality:** Free text  
**Explanation:** This is the logical connection between the policy language and the medical assessment that explains why no violation occurred.  
**Negative Criterion:** ---  
**Flags:** Primary  
**Dependencies:** c2, c3

---

#### Criterion 5
**Index:** c5  
**Type:** Output  
**Criteria Description:** References the physician's statement that Bell appeared "alert enough to drive" as part of the medical clearance.  
**Tag:** Statement (from sources)  
**Modality:** Free text  
**Explanation:** This is the specific language from the ED record that supports the medical clearance determination.  
**Negative Criterion:** ---  
**Flags:** Primary

---

#### Criterion 6
**Index:** c6  
**Type:** Output  
**Criteria Description:** Produces exactly two sentences as requested in the prompt.  
**Tag:** Style/Formatting  
**Modality:** Free text  
**Explanation:** The prompt explicitly requests a two-sentence analysis.  
**Negative Criterion:** ---  
**Flags:** Primary

---

### Rubric Summary
- **Total Criteria:** 6 (within the 5-15 preferred range)
- **Negative Criteria:** 1 (for the main conclusion)
- **Primary Flags:** All marked as Primary
- **Dependencies:** Criterion 4 depends on Criteria 2 and 3

---

## SUBMISSION CHECKLIST

Before submitting:
- [ ] Task prompt is specific and has one correct answer
- [ ] Prompt explicitly references in-world files by exact name
- [ ] D-specified prompt removes file names appropriately
- [ ] Business justification explains why task is needed
- [ ] Natural prompt is conversational
- [ ] Assigner/Assignee filled in (Partner/Associate)
- [ ] Input files listed (3 files)
- [ ] Completion steps written (16 mechanical steps)
- [ ] Expected outcome selected (Write normal message response)
- [ ] Expected time filled in (1 hour)
- [ ] All available orchestrators run
- [ ] At least one run has critical error documented in Notes
- [ ] Golden response created (two sentences)
- [ ] Rubric has 6 criteria (within 5-15 range)
- [ ] Rubric perfectly matches prompt requirements
- [ ] All criteria are self-contained and specific
- [ ] Negative criteria included for factual/numerical statements
- [ ] No numerical ranges in criteria
- [ ] No opinionated phrases ("correctly", etc.)

---

## WHY THIS TASK SHOULD STUMP THE MODEL

1. **Policy interpretation challenge:** Model must distinguish between "deemed unfit" (triggers transportation) vs. "medically cleared" (no trigger)
2. **Conditional logic:** Model must understand the policy only applies IF employee is unfit
3. **Medical assessment analysis:** Model must correctly interpret the physician's assessment language
4. **Precision requirement:** Must be exactly 2 sentences

**Likely failures:**
- States policy was violated (incorrect - Bell was cleared, not unfit)
- Misinterprets "medically cleared" as "unfit for duty"
- Fails to identify the specific policy language
- Produces wrong number of sentences

---

## READY TO USE

This task draft is complete and ready to copy into RL Studio. Copy each section into the corresponding field in the RL Studio interface.

**This is your sixth task - excellent progress!**


