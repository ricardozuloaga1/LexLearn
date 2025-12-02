# Agent Prompt: Create Missing Phase 1 Legal Documents for World 426

**Purpose:** You are helping Ricardo (World Lead for World 426) create three missing legal documents required for Phase 1 completion. These documents are checkpoints in RL Studio that need to be completed.

**Context:** World 426 is a Seventh Circuit employment discrimination appeal case. The hospital (Belle View Memorial Hospital) terminated ICU nurse Nancy Bell following medication diversion incidents, impairment observations, and policy violations. Bell appealed the district court's summary judgment ruling. You are creating documents from the perspective of the hospital's defense counsel.

---

## YOUR TASK

Create **three legal documents** using ONLY the evidence and context provided below. Each document must be:
- Professional, lawyerly tone
- Grounded entirely in existing in-world evidence (no new facts)
- Properly formatted as legal documents
- Saved with correct naming convention: `426_Legal_DocumentName_v1.docx`

### Documents to Create:

1. **Outline of Oral Argument** (1-2 pages)
2. **Annotation of Cited Case Law** (3-5 pages)
3. **Outline of Seventh Circuit Brief** (verify if `BRIEF OUTLINE FOR DEFENDANTS.docx` exists; if not, create it)

---

## ESSENTIAL CONTEXT FILES (READ THESE FIRST)

### 1. Case Background & World Definition
**File:** `426_CaseBackground_Consolidated.md`
- Complete case narrative, timeline, legal issues, and world constraints
- Defines what evidence exists and what does not
- Establishes tone and style requirements

### 2. Complete Document Index
**File:** `426_DocumentIndex_Reference.md`
- Comprehensive list of ALL in-world evidence documents
- Descriptions of each document's content and purpose
- Use this to understand what evidence you can reference

### 3. Appellant's Arguments
**File:** `426_Legal_AppellantArgumentSummary_v1.docx` (or markdown version if available)
- Bell's six claims: Title VII discrimination, Title VII retaliation, ADA discrimination, ADA failure to accommodate, FMLA interference, FMLA retaliation
- Her core themes: investigative bias, lack of direct evidence, procedural irregularities, temporal proximity
- Use this to understand what you're responding to

### 4. Existing Legal Documents (Reference These)
- `TABLE OF AUTHORITIES.docx` - Lists all case law cited
- `BRIEF OUTLINE FOR DEFENDANTS.docx` - May already exist; check first
- `Associate Memo to Partner.docx` - Contains legal analysis and strategy

---

## KEY EVIDENCE TO REFERENCE

### HR Documents:
- `426_HR_TerminationLetter_Bell_v1.docx` - Five termination grounds
- `426_HR_InternalInvestigationNotes_v1.docx` - Investigation findings
- `426_HR_FMLARequestReview_v1.docx` - FMLA request timing and sufficiency
- `426_HR_EAP_PolicyExcerpt_v1.docx` - Accommodation attempt

### Medical Evidence:
- `426_Medical_FitnessForDutyExam_EDRecord_v1.docx` - Impairment observations, positive drug screen
- `426_Medical_InternalToxicologyNote_v1.docx` - Toxicology analysis

### Security Evidence:
- `426_Security_AccessLogBadge_v1.docx` - Badge access logs
- `426_Security_PyxisDispenseLog_v1.docx` - Medication dispense logs
- `426_Security_AccessReviewMemo_v1.docx` - Security analysis

### Incident Reports:
- `426_Incidents_ICUMorphineIncidentReport_v1.docx` - First medication incident
- `426_Incidents_ICUFentanylIncidentReport_v1.docx` - Second medication incident

### Witness Statements:
- `426_Witness_PerthStatement_v1.docx` - Impairment observations

### Policies:
- `426_Policies_DrugAlcoholUsePolicy_v1.docx` - Hospital policy violations

### Case Law Available:
- McDonnell Douglas Corp. v. Green (burden-shifting framework)
- Reeves v. Sanderson Plumbing (pretext standard)
- Burlington Industries v. Ellerth (Title VII framework)
- Harris v. Forklift Systems (hostile work environment)
- Abrego v. Wilkie, Brant v. Schneider, Cuff v. Trans State, Kotaska v. FedEx, Kurtzhals v. County of Dunn, Sandefur v. Thomas J. Dart (Seventh Circuit cases)

---

## DOCUMENT SPECIFICATIONS

### 1. OUTLINE OF ORAL ARGUMENT

**Format:** Structured outline (1-2 pages)
**Purpose:** Framework for appellee's oral argument before Seventh Circuit

**Required Sections:**
- Opening statement (30 seconds)
- Standard of review
- Response to each of Bell's six claims:
  - Title VII discrimination (color/national origin)
  - Title VII retaliation
  - ADA discrimination
  - ADA failure to accommodate
  - FMLA interference
  - FMLA retaliation
- Key evidence to emphasize (badge logs, drug screen, witness statements)
- Rebuttal points to appellant's themes
- Closing statement

**Style:** Bullet points with time allocations, key phrases, and evidence citations

---

### 2. ANNOTATION OF CITED CASE LAW

**Format:** Annotated case summaries (3-5 pages)
**Purpose:** For each major case cited, provide: holding, relevance to Bell case, how it supports hospital's position

**Required Cases to Annotate:**
- McDonnell Douglas Corp. v. Green
- Reeves v. Sanderson Plumbing Products, Inc.
- Burlington Industries v. Ellerth
- Harris v. Forklift Systems, Inc.
- At least 3-4 Seventh Circuit cases (Abrego, Brant, Cuff, Kotaska, Kurtzhals, Sandefur)

**For Each Case, Include:**
- Case name and citation
- Court and year
- Holding/rule of law
- Key facts (brief)
- How it applies to Bell's claims
- How it supports hospital's defense
- Distinguishing factors (if applicable)

**Style:** Professional legal annotations, similar to case briefs

---

### 3. OUTLINE OF SEVENTH CIRCUIT BRIEF

**Format:** Detailed structured outline (2-3 pages)
**Purpose:** Complete framework for appellee's response brief

**First, Check:** Does `BRIEF OUTLINE FOR DEFENDANTS.docx` already exist? If yes, review it and enhance/update if needed. If no, create from scratch.

**Required Sections:**
- Table of Contents structure
- Statement of the Case
- Statement of Facts (with evidence citations)
- Summary of Argument
- Argument sections for each claim:
  - I. Title VII Discrimination (color/national origin)
  - II. Title VII Retaliation
  - III. ADA Discrimination
  - IV. ADA Failure to Accommodate
  - V. FMLA Interference
  - VI. FMLA Retaliation
- Standard of Review
- Conclusion

**For Each Argument Section, Include:**
- Sub-arguments (A, B, C)
- Key case law citations
- Evidence references (specific document names)
- Legal reasoning structure

**Style:** Hierarchical outline with roman numerals, letters, and numbers

---

## CONSTRAINTS & RULES

1. **NO NEW FACTS:** Only reference evidence that exists in the document index. Do not invent new witnesses, documents, or events.

2. **TONE:** Professional, lawyerly, internal firm communications. No emotional language.

3. **CITATIONS:** Reference specific in-world documents by their exact names (e.g., "426_HR_TerminationLetter_Bell_v1.docx").

4. **LEGAL STANDARDS:** Apply correct Seventh Circuit and federal employment law standards. Use McDonnell Douglas framework for discrimination claims.

5. **EVIDENCE-BASED:** Every argument must be supported by specific evidence from the document index.

6. **NAMING:** Save files as:
   - `426_Legal_OralArgumentOutline_v1.docx`
   - `426_Legal_CaseLawAnnotations_v1.docx`
   - `426_Legal_BriefOutline_v1.docx` (or update existing `BRIEF OUTLINE FOR DEFENDANTS.docx`)

---

## WORKFLOW

1. **Read all context files** listed above
2. **Review the document index** to understand available evidence
3. **Create Document 1:** Outline of Oral Argument
4. **Create Document 2:** Annotation of Cited Case Law
5. **Check for Document 3:** See if brief outline exists; create or enhance as needed
6. **Save all documents** with proper naming convention
7. **Verify:** Each document references specific in-world evidence by name

---

## OUTPUT FORMAT

For each document, provide:
1. The complete document text (formatted appropriately)
2. A brief summary of what you created
3. List of specific in-world documents you referenced

---

**Begin by reading the context files, then create the three documents in order.**








