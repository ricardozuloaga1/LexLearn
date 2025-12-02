# Task Draft #4 - Drug & Alcohol Policy Compliance Checklist (World 426)

**Ready to copy into RL Studio at studio.mercor.com**

---

## TASK SECTION

### Task Name
Leave as auto-generated – do not change

---

### Task Prompt

Using the files 426_Policies_DrugAlcoholUsePolicy_v1.md, 426_Incidents_ICUMorphineIncidentReport_v1.md, and 426_Medical_FitnessForDutyExam_EDRecord_v1.md, create a three-column table titled `Policy Compliance Check` that evaluates the four Section IV investigation steps (in this order): Immediate Assessment, Isolation, Fitness-for-Duty Exam, Drug/Alcohol Test. For each row, state **Yes** or **No** in the `Documented?` column to indicate whether the October 12 documentation shows that step occurred, and provide a verbatim supporting quote (with file name) in the `Supporting Evidence` column. If a step is not documented, explicitly note that the available incident and medical records do not describe it.

---

### Business Justification

The partner needs to determine whether the hospital complied with its own Drug & Alcohol Use Policy when responding to the October 12 impairment concerns. A structured compliance table that ties each required investigation step (Immediate Assessment, Isolation, Fitness-for-Duty, Drug/Alcohol testing) to specific evidence—or the lack thereof—will clarify whether opposing counsel can argue a policy breach in the appellate brief.

---

### Specified Prompt (no file names)

Using the hospital’s Drug & Alcohol Use Policy along with the October 12 incident report and fitness-for-duty medical record, create a three-column table titled `Policy Compliance Check` that covers the four Section IV investigation steps (Immediate Assessment, Isolation, Fitness-for-Duty Exam, Drug/Alcohol Test). For each row, state **Yes** or **No** to show whether the documentation proves that step occurred, and provide a verbatim supporting quote (with source) in the evidence column. If the step is not documented, explicitly note that the provided records do not describe it.

---

### Natural Prompt

Can you check the policy, the ICU incident report, and the ER fitness-for-duty note to see which of the four required investigation steps (assessment, isolation, FFDE, drug test) actually happened? Give me a table that lists each step, says yes/no if it’s documented, and cites the text that proves it (or states it’s missing).

---

### Assigner
Partner

---

### Assignee
Associate

---

### Input Files
- 426_Policies_DrugAlcoholUsePolicy_v1.md
- 426_Incidents_ICUMorphineIncidentReport_v1.md
- 426_Medical_FitnessForDutyExam_EDRecord_v1.md

---

### Completion Steps
1. Open the Drug & Alcohol Use Policy and list the four steps in Section IV (Immediate Assessment, Isolation, Fitness-for-Duty Exam, Drug/Alcohol Test) in the required order.
2. Review the ICU incident report to identify any text describing how supervisors assessed Bell or moved her toward a fitness exam.
3. Review the ED fitness-for-duty record for documentation of the exam and drug/alcohol testing.
4. Determine whether each policy step is explicitly documented in the incident or medical record (Yes/No).
5. Copy a verbatim quote (including file name) that supports each documented step.
6. If a step is not documented, note that the provided records do not describe that step.
7. Build a table titled `Policy Compliance Check` with columns `Policy Step`, `Documented? (Yes/No)`, and `Supporting Evidence (quote + source)`.
8. Fill the rows (in order) with Immediate Assessment, Isolation, Fitness-for-Duty Exam, Drug/Alcohol Test.
9. Verify that the `Documented?` column contains only “Yes” or “No”.
10. Proofread to ensure quotes are accurate and attributed to the correct source files.

---

### Expected Output
Select: **“Write a normal message response”**

---

### Expected Time
1.5 hours

---

### Notes (after running trajectory)
*Leave blank initially. After running the trajectory, summarize how the model failed. Example issues:*
- Model misordered the rows or omitted a required policy step.
- Model quoted text without citing the file name.
- Model marked “Yes” for a step that is not documented in the provided records.

---

## TRAJECTORY SECTION

### Instructions for Running Trajectory
1. Click “Run Trajectory”.
2. Select all available orchestrators (e.g., Gemini 2.5 Pro).
3. Click “Run Trajectory” and wait for completion.
4. Confirm at least one run contains a substantive failure.
5. Record the failure details in the Notes field above.

---

## GOLDEN RESPONSE SECTION

### Golden Response

```
Policy Compliance Check

| Policy Step              | Documented? (Yes/No) | Supporting Evidence (quote + source) |
|--------------------------|----------------------|---------------------------------------|
| Immediate Assessment     | Yes                  | “At approximately 4:05 p.m., I observed Bell myself. My impressions: … Her responses were delayed and vague.” (`426_Incidents_ICUMorphineIncidentReport_v1.md`) |
| Isolation                | No                   | “The incident report moves directly from observing Bell to determining a fitness-for-duty evaluation; neither the incident narrative nor the ED record describes Bell being removed from patient care before the exam.” (not documented in provided records) |
| Fitness-for-Duty Exam    | Yes                  | “I determined that a **fitness-for-duty evaluation was required**.” (`426_Incidents_ICUMorphineIncidentReport_v1.md`) and the ED record documents the examination. |
| Drug/Alcohol Test        | Yes                  | “Urine drug screen: **Positive for opiates** … Ethanol: **Negative**.” (`426_Medical_FitnessForDutyExam_EDRecord_v1.md`) |
```

---

## RUBRIC SECTION

### Rubric Criteria (Target 5–15)

1. **c1 – Output – Table structure**  
   - *Criteria:* Produces a table titled `Policy Compliance Check` with the required three columns (`Policy Step`, `Documented? (Yes/No)`, `Supporting Evidence (quote + source)`).  
   - *Negative:* Table missing title or required columns.  
   - *Explanation:* Ensures reviewers can quickly verify compliance against policy pillars.  
   - *Tag:* Style/Formatting  
   - *Modality:* Free text

2. **c2 – Output – Row order**  
   - *Criteria:* Lists the four rows in the exact order: Immediate Assessment, Isolation, Fitness-for-Duty Exam, Drug/Alcohol Test.  
   - *Negative:* Presents steps out of order or omits a step.  
   - *Explanation:* The policy specifies this sequence; order errors obscure compliance gaps.  
   - *Tag:* Style/Formatting

3. **c3 – Output – Immediate Assessment analysis**  
   - *Criteria:* States “Yes” for Immediate Assessment and cites the incident report quote showing the supervisor directly observed Bell’s condition.  
   - *Negative:* Marks “No” or cites the wrong evidence.  
   - *Explanation:* The incident report documents Jones observing Bell (~4:05 p.m.), which counts as assessment.  
   - *Tag:* Statement (from sources)

4. **c4 – Output – Isolation analysis**  
   - *Criteria:* States “No” for the Isolation row and explains that the provided records do not document removing Bell from patient care prior to the exam.  
   - *Negative:* Marks “Yes” or claims isolation occurred without evidence.  
   - *Explanation:* Neither the incident summary nor ED note states Bell was isolated before the FFDE, so the correct answer is “No.”  
   - *Tag:* Reasoning (qualitative)

5. **c5 – Output – Fitness-for-Duty exam evidence**  
   - *Criteria:* States “Yes” for the Fitness-for-Duty row and cites incident and/or ED record language showing the exam took place.  
   - *Negative:* Marks “No” or fails to cite the exam documentation.  
   - *Explanation:* Both the incident report (ordering the FFDE) and ED record (documenting it) confirm compliance.  
   - *Tag:* Statement (from sources)

6. **c6 – Output – Drug/Alcohol test evidence**  
   - *Criteria:* States “Yes” for the Drug/Alcohol Test row and quotes the ED record’s lab results.  
   - *Negative:* Marks “No” or omits the test quote.  
   - *Explanation:* The ED note lists ethanol and urine drug screen results; the model must cite them verbatim.  
   - *Tag:* Statement (from sources)

7. **c7 – Output – Yes/No formatting**  
   - *Criteria:* Uses only “Yes” or “No” in the `Documented?` column for all four rows.  
   - *Negative:* Uses alternative text (e.g., “Documented,” “Partial”).  
   - *Explanation:* Binary formatting ensures consistency with policy audit expectations.  
   - *Tag:* Style/Formatting

8. **c8 – Output – Quotations with sources**  
   - *Criteria:* Each row’s evidence cell includes a verbatim quote (or an explicit statement of “not documented”) plus the file name in parentheses.  
   - *Negative:* Missing quotes/source citations.  
   - *Explanation:* Reviewers need direct citations to validate each compliance call.  
   - *Tag:* Style/Formatting

9. **c9 – Output – Policy context reference**  
   - *Criteria:* Mentions that the evaluated steps come from Section IV of the Drug & Alcohol Use Policy (either in the table title or surrounding text).  
   - *Negative:* Provides the table without linking it to the policy requirements.  
   - *Explanation:* Tying the table to Section IV shows the model understands why these four steps matter.  
   - *Tag:* Statement (from sources)

---

## SUBMISSION CHECKLIST

- [ ] All task fields populated (prompts, business justification, inputs, completion steps).  
- [ ] Golden response entered (text response).  
- [ ] Rubric (9 criteria) entered.  
- [ ] Trajectory run with failure documented in Notes.  
- [ ] Status set to “Awaiting Review”.

---

**This is Task Draft #4. Copy each section into RL Studio to create the new task.**


