**Security Access Log Analysis Report**

**Folder:** In-World/Security

**Prepared By:** James Corcoran, Security Operations Lead

**Date:** October 13, 2023

**Subject:** Analysis of Badge Access Logs and Pyxis Dispense Logs — October 12, 2023 (RN Nancy Bell Medication Diversion Investigation)

---

## I. Assignment

At the request of HR and Nursing Administration, the Security Department conducted an analysis of badge access logs and Pyxis MedStation dispense logs for October 12, 2023, specifically correlating RN Nancy Bell's access patterns with the medication diversion incidents involving missing morphine and fentanyl.

---

## II. System Configuration Note

**Critical:** The security system clock is **1-2 minutes ahead** of the Pyxis MedStation system clock. This timing difference must be accounted for when correlating badge access entries with medication withdrawal timestamps.

---

## III. Analysis of RN Nancy Bell's Badge Access Entries

### **A. Access Entry #1: 3:21:45 PM (Morphine Incident)**

**Badge Access:**
- **Time (Security Clock):** 3:21:45 PM
- **Badge Holder:** Bell, Nancy
- **Access Result:** Granted
- **Location:** ICU Medication Room

**Corresponding Pyxis Activity:**
- **Time (Pyxis Clock):** 3:21:20 PM
- **User Login:** Wok, Kelly
- **Medication:** Morphine (1 unit)
- **Status:** Disputed — Wok denies removing morphine

**Analysis:**
- Bell's badge access at 3:21:45 PM (security clock) corresponds to approximately 3:19:45-3:20:45 PM on Pyxis clock
- Disputed morphine withdrawal occurred at 3:21:20 PM (Pyxis clock)
- **Conclusion:** Bell entered the medication room immediately before or during the disputed morphine withdrawal
- Bell was the only individual with badge access to the medication room in the minutes immediately preceding the morphine withdrawal

### **B. Access Entry #2: 7:42:08 PM (Fentanyl Incident)**

**Badge Access:**
- **Time (Security Clock):** 7:42:08 PM
- **Badge Holder:** Bell, Nancy
- **Access Result:** Granted
- **Location:** ICU Medication Room

**Corresponding Pyxis Activity:**
- **Time (Pyxis Clock):** 7:41:44 PM
- **User Login:** Sheen, Rick
- **Medication:** Fentanyl (1 unit)
- **Status:** Disputed — Sheen denies removing fentanyl

**Analysis:**
- Bell's badge access at 7:42:08 PM (security clock) corresponds to approximately 7:40:08-7:41:08 PM on Pyxis clock
- Disputed fentanyl withdrawal occurred at 7:41:44 PM (Pyxis clock)
- **Conclusion:** Bell entered the medication room immediately before or during the disputed fentanyl withdrawal
- Bell was the only individual with badge access to the medication room in the minutes immediately preceding the fentanyl withdrawal

### **C. Additional Access Entries (No Corresponding Medication Withdrawals)**

**Access Entry #3: 8:12:55 AM**
- **Time (Security Clock):** 8:12:55 AM
- **Badge Holder:** Bell, Nancy
- **Access Result:** Granted
- **Pyxis Activity:** No corresponding medication withdrawal
- **Note:** Bell later stated she was "looking for labels" during some equipment room entries

**Access Entry #4: 11:42:09 AM**
- **Time (Security Clock):** 11:42:09 AM
- **Badge Holder:** Bell, Nancy
- **Access Result:** Granted
- **Pyxis Activity:** No documented patient medication withdrawal
- **Note:** No corresponding medication order found in patient records

**Access Entry #5: 1:40:23 PM**
- **Time (Security Clock):** 1:40:23 PM
- **Badge Holder:** Bell, Nancy
- **Access Result:** Granted
- **Pyxis Activity:** Inventory access for labels at 1:40:38 PM (Pyxis clock); no medications withdrawn
- **Note:** Bell's stated reason for access ("looking for labels") matches this entry

**Access Entry #6: 7:02:45 AM**
- **Time (Security Clock):** 7:02:45 AM
- **Badge Holder:** Bell, Nancy
- **Access Result:** Granted
- **Pyxis Activity:** Saline flush withdrawal at 7:03:31 AM (Pyxis clock) — legitimate patient care

---

## IV. Correlation Analysis

### **Pattern Analysis:**

1. **Multiple Accesses Without Corresponding Medication Orders:**
   - Bell accessed the medication room 6 times on October 12, 2023
   - Only 2 accesses (7:02:45 AM and 1:40:23 PM) had corresponding legitimate Pyxis activity
   - 2 accesses (3:21:45 PM and 7:42:08 PM) align precisely with disputed medication withdrawals
   - 2 accesses (8:12:55 AM and 11:42:09 AM) had no corresponding medication orders or documented patient need

2. **Timing Correlation:**
   - Bell's badge access entries align closely with both disputed medication withdrawals
   - For morphine incident: Bell accessed room at 3:21:45 PM (security clock), morphine withdrawn at 3:21:20 PM (Pyxis clock)
   - For fentanyl incident: Bell accessed room at 7:42:08 PM (security clock), fentanyl withdrawn at 7:41:44 PM (Pyxis clock)
   - Accounting for 1-2 minute clock difference, Bell was in the medication room at the time of both withdrawals

3. **Access Pattern Anomalies:**
   - Bell had multiple accesses to the medication room without corresponding patient medication needs
   - The pattern suggests Bell may have been waiting for opportunities to access medications when other nurses' Pyxis sessions were open
   - Pyxis user sessions remain open for approximately two minutes if user does not log out, allowing access by any person physically present

---

## V. Security Assessment

### **Findings:**

1. **Physical Access Evidence:**
   - Bell's badge access logs confirm she was physically present in the medication room immediately before or during both disputed medication withdrawals
   - No other individuals had badge access to the medication room in the critical time windows

2. **Circumstantial Evidence:**
   - Bell's access pattern shows multiple entries without corresponding medication orders
   - Timing correlation between badge access and medication withdrawals is highly suspicious
   - Pattern is consistent with medication diversion behavior

3. **System Vulnerabilities Identified:**
   - Pyxis user sessions remain open for two minutes after login, creating opportunity for unauthorized access
   - Clock synchronization issue between security and Pyxis systems creates potential for timing discrepancies (though accounted for in this analysis)

### **Security Recommendations:**

1. Review Pyxis session timeout settings to reduce window for unauthorized access
2. Implement additional access controls or monitoring for medication room during high-risk periods
3. Consider requiring dual authentication for controlled substance withdrawals
4. Address clock synchronization between security and Pyxis systems

---

## VI. Conclusion

Based on my analysis of the badge access logs and Pyxis dispense logs for October 12, 2023:

1. **RN Nancy Bell's badge access entries align closely with both disputed medication withdrawals (morphine at 3:21 PM and fentanyl at 7:42 PM)**

2. **Bell had multiple accesses to the medication room without corresponding medication orders or documented patient needs**

3. **The timing correlation, combined with Bell's access pattern, provides strong circumstantial evidence supporting the medication diversion allegations**

4. **Bell was the only individual with badge access to the medication room in the critical time windows immediately preceding both disputed withdrawals**

This analysis supports the conclusion that RN Nancy Bell was involved in the diversion of controlled substances (morphine and fentanyl) on October 12, 2023.

---

**Prepared By:**

*James Corcoran*

Security Operations Lead

Belle View Memorial Hospital

---

**Supporting Documents Referenced:**
- Badge Access Log (October 12, 2023)
- Pyxis Dispense Log (October 12, 2023)
- Security Access Review Memo (October 16, 2023)








