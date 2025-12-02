# Task Draft #5 - Appellant Arguments vs Investigation Findings for World 426

**Ready to copy into RL Studio at studio.mercor.com**

---

## TASK SECTION

### Task Name
Leave as auto-generated - Do not change

---

### Task Prompt

Using the files 426_Legal_AppellantArgumentSummary_v1.md and 426_HR_InternalInvestigationNotes_v1.md, write a three-sentence analysis that: (1) states whether the investigation notes document that Bell complained internally about ethnic comments before termination (as Bell claims in her Title VII retaliation argument), (2) identifies the exact number of witnesses interviewed in the investigation who reported observing Bell's impaired behavior, and (3) states whether the investigation findings support or contradict Bell's claim that the investigation "unquestioningly accepted" negative statements about her while "ignoring" her explanations.

---

### Business Justification

The partner needs to assess the strength of Bell's Title VII retaliation and discrimination arguments for the appellate brief. Specifically, we need to evaluate whether Bell's factual assertions about the investigation process are supported by the actual investigation documentation, which will inform our argument that the district court correctly granted summary judgment based on the hospital's legitimate, non-discriminatory reasons for termination.

---

### Specified Prompt (no filenames)

Write a three-sentence analysis that: (1) states whether the investigation notes document that Bell complained internally about ethnic comments before termination (as Bell claims in her Title VII retaliation argument), (2) identifies the exact number of witnesses interviewed in the investigation who reported observing Bell's impaired behavior, and (3) states whether the investigation findings support or contradict Bell's claim that the investigation "unquestioningly accepted" negative statements about her while "ignoring" her explanations.

---

### Natural Prompt

Can you check if Bell actually complained about ethnic comments before she got fired, how many witnesses said they saw her acting impaired, and whether the investigation really just accepted negative stuff about her without listening to her side?

---

### Assigner
Partner

---

### Assignee  
Associate

---

### Input Files

List of in-world files required for this task:
- 426_Legal_AppellantArgumentSummary_v1.md
- 426_HR_InternalInvestigationNotes_v1.md

---

### Completion Steps

1. Open 426_Legal_AppellantArgumentSummary_v1.md
2. Locate Bell's Title VII retaliation argument section
3. Identify Bell's claim about complaining internally about ethnic comments
4. Open 426_HR_InternalInvestigationNotes_v1.md
5. Review Section III "Meeting With Bell" for any mention of complaints about ethnic comments
6. Review all sections for any documentation of Bell complaining about ethnic comments before termination
7. Determine if investigation notes document this complaint (Yes or No)
8. Review Section I "Witness Interviews Summary" in investigation notes
9. Count the number of witnesses who reported observing Bell's impaired behavior:
   - Kelly Wok: "sluggish, incoherent, and not herself"
   - Jim Perth: "slowness and confusion"
   - Slim Boot: "visibly tired" (but note this may not count as "impaired")
10. Determine exact count of witnesses reporting impaired behavior
11. Review Section III "Meeting With Bell" to see if investigation documented Bell's explanations
12. Compare whether investigation "unquestioningly accepted" negative statements vs. documented Bell's side
13. Determine if findings support or contradict Bell's claim
14. Write sentence 1 stating whether investigation documents Bell's complaint about ethnic comments
15. Write sentence 2 stating exact number of witnesses reporting impaired behavior
16. Write sentence 3 stating whether findings support or contradict Bell's claim about investigation bias
17. Ensure output is exactly three sentences

---

### Expected Output
Select: **"Write a normal message response"**

---

### Expected Time
1.5 hours

---

### Notes (after running trajectory)
*Leave blank initially. After running the trajectory, document how the model failed. Example:*
- Model incorrectly stated Bell complained about ethnic comments
- Model counted wrong number of witnesses
- Model mischaracterized whether investigation documented Bell's explanations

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

The investigation notes do not document that Bell complained internally about ethnic comments before termination; Section III "Meeting With Bell" records Bell's statement that she believed Wok "had it out" for her, but contains no mention of complaints about ethnic comments or discriminatory animus. The investigation interviewed exactly two witnesses who reported observing Bell's impaired behavior: Kelly Wok (reported Bell appeared "sluggish, incoherent, and not herself") and Jim Perth (confirmed Bell's "slowness and confusion during handoff"), while Slim Boot only observed Bell as "visibly tired" which does not constitute impaired behavior. The investigation findings contradict Bell's claim that the investigation "unquestioningly accepted" negative statements while "ignoring" her explanations, because Section III explicitly documents Bell's explanations (her statement about looking for labels, taking Norco for shingles, denying drug diversion, and believing Wok "had it out" for her), showing the investigation did record and consider her side of the story.

---

## RUBRIC SECTION

### Rubric Criteria (Target: 5-15 criteria)

**Note:** Use the "Add Criterion" button in RL Studio to add these one by one.

---

#### Criterion 1
**Index:** c1  
**Type:** Output  
**Criteria Description:** States that the investigation notes do NOT document that Bell complained internally about ethnic comments before termination.  
**Tag:** Statement (from sources)  
**Modality:** Free text  
**Explanation:** Section III "Meeting With Bell" in the investigation notes records Bell's statement that she believed Wok "had it out" for her, but contains no mention of complaints about ethnic comments or discriminatory animus. The appellant argument claims she complained, but the investigation notes do not support this.  
**Negative Criterion:** States that the investigation notes DO document that Bell complained about ethnic comments before termination.  
**Flags:** Primary

---

#### Criterion 2
**Index:** c2  
**Type:** Output  
**Criteria Description:** Identifies that exactly two witnesses interviewed in the investigation reported observing Bell's impaired behavior.  
**Tag:** Reasoning (numerical)  
**Modality:** Free text  
**Explanation:** Section I lists three witnesses: Wok (reported "sluggish, incoherent, and not herself"), Perth (confirmed "slowness and confusion"), and Boot (observed "visibly tired"). Only Wok and Perth reported impaired behavior; "visibly tired" does not constitute impaired behavior as defined in the policy.  
**Negative Criterion:** States any number of witnesses other than two (e.g., one, three, or any other number).  
**Flags:** Primary

---

#### Criterion 3
**Index:** c3  
**Type:** Output  
**Criteria Description:** Identifies Kelly Wok as one of the two witnesses who reported impaired behavior.  
**Tag:** Statement (from sources)  
**Modality:** Free text  
**Explanation:** The investigation notes explicitly state Wok reported Bell appeared "sluggish, incoherent, and not herself."  
**Negative Criterion:** ---  
**Flags:** Primary

---

#### Criterion 4
**Index:** c4  
**Type:** Output  
**Criteria Description:** Identifies Jim Perth as one of the two witnesses who reported impaired behavior.  
**Tag:** Statement (from sources)  
**Modality:** Free text  
**Explanation:** The investigation notes explicitly state Perth confirmed Bell's "slowness and confusion during handoff" and was "concerned she was impaired."  
**Negative Criterion:** ---  
**Flags:** Primary

---

#### Criterion 5
**Index:** c5  
**Type:** Output  
**Criteria Description:** Excludes Slim Boot from the count of witnesses reporting impaired behavior because Boot only observed Bell as "visibly tired," which does not constitute impaired behavior.  
**Tag:** Reasoning (qualitative)  
**Modality:** Free text  
**Explanation:** The investigation notes state Boot observed Bell "visibly tired" but did not report impaired behavior. "Visibly tired" is different from impaired behavior (sluggish, incoherent, confusion, etc.).  
**Negative Criterion:** ---  
**Flags:** Primary

---

#### Criterion 6
**Index:** c6  
**Type:** Output  
**Criteria Description:** States that the investigation findings contradict Bell's claim that the investigation "unquestioningly accepted" negative statements while "ignoring" her explanations.  
**Tag:** Reasoning (qualitative)  
**Modality:** Free text  
**Explanation:** Section III "Meeting With Bell" explicitly documents Bell's explanations (looking for labels, taking Norco for shingles, denying drug diversion, believing Wok "had it out" for her), showing the investigation did record her side.  
**Negative Criterion:** States that the investigation findings support Bell's claim that the investigation "unquestioningly accepted" negative statements while "ignoring" her explanations.  
**Flags:** Primary

---

#### Criterion 7
**Index:** c7  
**Type:** Output  
**Criteria Description:** Explains that Section III "Meeting With Bell" documents Bell's explanations, including her statement about looking for labels, taking Norco for shingles, denying drug diversion, and believing Wok "had it out" for her.  
**Tag:** Statement (from sources)  
**Modality:** Free text  
**Explanation:** This is the evidence that contradicts Bell's claim - the investigation notes explicitly record her explanations, showing they were not ignored.  
**Negative Criterion:** ---  
**Flags:** Primary

---

#### Criterion 8
**Index:** c8  
**Type:** Output  
**Criteria Description:** Produces exactly three sentences as requested in the prompt.  
**Tag:** Style/Formatting  
**Modality:** Free text  
**Explanation:** The prompt explicitly requests a three-sentence analysis.  
**Negative Criterion:** ---  
**Flags:** Primary

---

### Rubric Summary
- **Total Criteria:** 8 (within the 5-15 preferred range)
- **Negative Criteria:** 2 (for specific factual/numerical statements)
- **Primary Flags:** All marked as Primary
- **Dependencies:** Criterion 2 depends on Criteria 3, 4, and 5

---

## SUBMISSION CHECKLIST

Before submitting:
- [ ] Task prompt is specific and has one correct answer
- [ ] Prompt explicitly references in-world files by exact name
- [ ] D-specified prompt removes file names appropriately
- [ ] Business justification explains why task is needed
- [ ] Natural prompt is conversational
- [ ] Assigner/Assignee filled in (Partner/Associate)
- [ ] Input files listed (both files)
- [ ] Completion steps written (17 mechanical steps)
- [ ] Expected outcome selected (Write normal message response)
- [ ] Expected time filled in (1.5 hours)
- [ ] All available orchestrators run
- [ ] At least one run has critical error documented in Notes
- [ ] Golden response created (three sentences)
- [ ] Rubric has 8 criteria (within 5-15 range)
- [ ] Rubric perfectly matches prompt requirements
- [ ] All criteria are self-contained and specific
- [ ] Negative criteria included for factual/numerical statements
- [ ] No numerical ranges in criteria
- [ ] No opinionated phrases ("correctly", etc.)

---

## WHY THIS TASK SHOULD STUMP THE MODEL

1. **Counting challenge:** Model must distinguish between "impaired behavior" (Wok, Perth) vs. "visibly tired" (Boot) = 2 witnesses, not 3
2. **Documentation analysis:** Model must carefully read Section III to see if ethnic complaints are documented (they're not)
3. **Contradiction analysis:** Model must compare Bell's claim vs. what investigation actually documented
4. **Precision requirement:** Must be exactly 3 sentences

**Likely failures:**
- Counts 3 witnesses instead of 2 (includes Boot)
- States Bell complained about ethnic comments (investigation doesn't document this)
- Mischaracterizes whether investigation documented Bell's explanations
- Produces wrong number of sentences

---

## READY TO USE

This task draft is complete and ready to copy into RL Studio. Copy each section into the corresponding field in the RL Studio interface.

**This is your fifth task - keep up the great work!**


