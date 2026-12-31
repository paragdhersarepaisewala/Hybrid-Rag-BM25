# Northstar Analytics — Employee Handbook & Company Policies

**Document ID:** `HR-POL-2026-V4`
**Effective Date:** January 1, 2026
**Applies To:** All full-time employees, part-time staff, interns, contractors, and executives at Northstar Analytics Pvt. Ltd. ("Northstar")
**Policy Owner:** People Operations & Information Security

---

## 1. Work Model, Remote Work, and Core Hours

1.1 **Hybrid Default:** Engineering, Product, and Design teams operate on a hybrid model requiring **2 in-office days per week** (Tuesday and Thursday by default). Fully remote designations require written VP approval and are reviewed annually.

1.2 **Core Collaboration Hours:** All employees regardless of location must maintain overlapping availability between **10:30 AM and 4:00 PM IST** for standups, code reviews, and incident handoffs.

1.3 **Work-From-Anywhere Allowance:** Full-time employees who have completed probation may work from another city or country for up to **20 business days per calendar year**, provided:
- Manager approval is submitted in Workday at least **15 business days** in advance.
- The destination is not on Northstar's export-restricted or high-risk travel list.
- Employees confirm stable broadband (minimum 50 Mbps down / 10 Mbps up) and VPN compliance.
- Tax and immigration implications for stays exceeding 14 days outside India are cleared by Finance.

1.4 **Home Office Stipend (`BEN-WFA-01`):** Eligible employees receive a one-time reimbursement of **INR 35,000** (or **USD 450** outside India) for an ergonomic chair, external monitor, desk, or headset. Submitting fake or altered receipts triggers immediate disciplinary review.

---

## 2. Leave, PTO, and Holiday Policy

2.1 **Annual Earned Leave (EL):** Full-time employees accrue **18 days of Earned Leave per calendar year** (1.5 days/month). Up to **10 unused days** carry forward into the next calendar year; excess days lapse automatically on December 31 unless encashed during exit settlement.

2.2 **Sick & Wellness Leave:** Employees receive **12 days of paid Sick Leave** annually, credited upfront on January 1. Unused sick leave does not carry over or encash. A medical certificate from a registered practitioner is required for absences exceeding **3 consecutive working days**.

2.3 **Casual / Personal Leave:** **6 days per year**, maximum **2 consecutive days** per request without HR exception.

2.4 **Parental Leave:**
- Primary caregivers: **26 weeks** of paid leave (consistent with India's Maternity Benefit Act, and matched globally as a company floor).
- Secondary caregivers / adoption: **4 weeks** of paid leave, usable within 12 months of birth or placement.

2.5 **Bereavement Leave:** **5 consecutive working days** paid leave for immediate family (spouse, parent, child, sibling, grandparent, parent-in-law).

2.6 **Sabbatical Leave (`HR-SAB-07`):** Employees completing **5 continuous years** of full-time service may take a **4-week paid sabbatical** once every five years, scheduled at least **90 days** in advance with VP sign-off.

2.7 **No-Call / No-Show:** Three consecutive unexcused absent workdays without notifying a manager or HR may be treated as voluntary job abandonment after documented outreach attempts.

---

## 3. Expense Reimbursement and Travel Policy

3.1 **Submission Window:** All business expenses must be submitted in the expense portal within **30 calendar days** of the transaction date. Claims submitted after **60 days** are automatically declined unless a CFO exception is attached.

3.2 **Receipts Requirement:** Itemized GST/tax invoices are mandatory for any single expense above **INR 500** (or **USD 10**). Credit card slips without itemized receipts are rejected.

3.3 **Approval Thresholds:**
- Up to INR 15,000 (`EXP-DOM-01`): Direct Manager approval.
- INR 15,001 to INR 100,000 (`EXP-DOM-02`): Department Head approval.
- Above INR 100,000 or any international travel (`EXP-INTL-04`): VP + Finance Controller pre-approval **before booking**.

3.4 **Daily Meal Per Diem (Business Travel):**
- Domestic India Tier-1 cities: **INR 1,800/day**
- Domestic India other cities: **INR 1,200/day**
- International (North America / EU / UK / Singapore): **USD 85/day**
- Alcohol, tobacco, minibar snacks, and personal spa/streaming charges are **strictly non-reimbursable** unless hosting an approved client dinner (`EXP-CLIENT-09`).

3.5 **Hotel Caps:** Maximum INR 8,500/night (domestic Tier-1), INR 5,500/night (other domestic), or USD 250/night (international), excluding taxes.

3.6 **Payout Cycle:** Approved expenses submitted by the 20th of a month are reimbursed with that month's payroll run on the last working day.

---

## 4. Information Security, Acceptable Use, and AI Tools Policy

4.1 **Authentication & MFA:** Hardware security keys (FIDO2/WebAuthn) or authenticator apps are mandatory on all corporate accounts (email, GitHub, cloud consoles, VPN, payroll). SMS-based OTP is prohibited as a sole second factor for production systems.

4.2 **Password Standards:** Minimum **14 characters**, stored exclusively in the company password manager (1Password Business). Password reuse across personal and work accounts is forbidden.

4.3 **Endpoint Protection & Disk Encryption:** All laptops must run full-disk encryption (BitLocker on Windows, FileVault on macOS), automatic screen lock after **5 minutes** of inactivity, and managed endpoint detection software. Removable USB flash drives are blocked by default; exceptions require code `SEC-USB-EXC-12` approved by the CISO.

4.4 **Prohibited External AI Tool Usage (`SEC-AI-03`):**
- Employees **must NOT** paste customer data, source code from private repositories, unreleased financial figures, credentials, or confidential legal contracts into unapproved public generative AI tools or consumer chatbots.
- Approved enterprise AI assistants (with zero-training/DPA guarantees) and locally hosted inference servers (e.g., local LM Studio / air-gapped models) may be used for internal engineering tasks, provided outputs are reviewed by a human before shipping or sending externally.
- Committing hardcoded API keys (`.env`, Gemini keys, cloud tokens) to any public or private Git repository triggers an automatic rotation and mandatory security coaching.

4.5 **Clean Desk & Public Spaces:** Printed confidential documents must be shredded after use. Privacy screen filters are required when working in airports, trains, or cafés.

---

## 5. Data Classification and Retention Schedule

| Classification | Examples | Storage Requirement | External Sharing | Default Retention |
| :--- | :--- | :--- | :--- | :--- |
| **Public** | Marketing pages, public docs, open-source code | Any approved repo | Unrestricted | Indefinite |
| **Internal** | Team roadmaps, meeting notes, HR FAQ | Corporate SSO workspace | Prohibited without manager approval | 3 years |
| **Confidential** | Customer lists, source code, financial drafts, vendor MSAs | Encrypted stores, RBAC limited | NDA required + encrypted link | 5 years after termination |
| **Restricted** | Production secrets, PII/KYC, health records, payment data, signing keys | Vault / HSM / isolated encrypted DB | CISO + Legal approval only | Minimum required by law (max 180 days for transient logs) |

5.1 **Deletion Requests:** Backups containing deleted customer data expire automatically on the **35-day rolling backup cycle**. Immutable security audit logs are retained for **365 days** (or **7 years** for financial ledgers to satisfy statutory audits).

5.2 **Vector Embeddings & RAG Indexes:** Embeddings generated from customer documents carry the **same classification** as the source documents. Local developer Chroma DB folders (`.chroma/`) containing test copies of customer files must be wiped immediately after debugging and are banned from cloud-synced folders (Google Drive, Dropbox, OneDrive).

---

## 6. Incident Response and Breach Reporting

6.1 **Duty to Report Immediately:** Suspected phishing clicks, lost/stolen laptops, accidentally exposed secrets, or unauthorized access must be reported to `security@northstar.internal` or `#sec-incident` within **1 hour** of discovery (never attempt to hide or quietly undo a mistake).

6.2 **No-Blame Postmortems:** SEV-1 and SEV-2 operational incidents require a written blameless postmortem published within **5 business days**, containing timeline, root cause, customer impact, and tracked preventive action items with owners and due dates.

6.3 **Lost Device Protocol:** Report lost devices immediately so IT can issue a remote wipe within **30 minutes**.

---

## 7. Onboarding, Probation, Performance, and Offboarding

7.1 **Probation Period:** All new full-time hires undergo a **90-day probation period**. Notice period during probation is **15 calendar days** from either side.

7.2 **Notice Period (Post-Confirmation):** Standard notice period is **60 calendar days** for Individual Contributors and **90 calendar days** for Managers, Directors, and key security holders. Garden leave may be invoked at Northstar's discretion for sensitive roles.

7.3 **Performance Improvement Plan (PIP):** Employees placed on a formal PIP receive a written **60-day improvement plan** with measurable goals and bi-weekly manager check-ins.

7.4 **Offboarding Checklist:** All laptops, access badges, YubiKeys, and local confidential copies (including `.env` files and local vector databases) must be returned or cryptographically erased on or before the last working day. Access to GitHub, cloud consoles, and email is revoked within **2 hours** of exit confirmation.

---

## 8. Code of Conduct, Anti-Harassment, and Whistleblower Policy

8.1 **Zero Tolerance:** Harassment, discrimination, bullying, or retaliation based on gender, race, caste, religion, age, disability, nationality, or sexual orientation is strictly prohibited under Northstar's POSH-compliant workplace policy.

8.2 **Reporting Channels:** Concerns may be reported directly to HR, the Internal Complaints Committee (ICC), or anonymously via the Ethics Portal (`ethics@northstar.internal`).

8.3 **Non-Retaliation Guarantee:** Good-faith whistleblowers reporting fraud, bribery, safety violations, or legal breaches are protected against termination, demotion, or harassment. Any retaliation is itself a terminable offense.

8.4 **Conflicts of Interest & Gifts:** Employees must disclose outside consulting, board seats, or equity exceeding **5%** in any vendor/competitor. Gifts from vendors or clients exceeding **INR 3,000** (or **USD 40**) per occasion must be declined or surrendered to the HR charity pool. Cash gifts of any value are strictly prohibited.

---

## 9. Bring Your Own Device (BYOD) Rules

9.1 Personal phones may access corporate email and Slack only via enrolled Mobile Device Management (MDM) work profiles with biometric lock enabled.
9.2 Personal laptops are **not permitted** to clone private production repositories or store Restricted data unless explicitly issued a temporary contractor exception (`BYOD-CTR-05`) valid for a maximum of **30 days**.
9.3 Northstar reserves the right to wipe **only the corporate work profile container** (never personal photos or personal apps) upon employee exit or device loss.

---

## 10. Policy Exceptions and Version Control

Any exception to this handbook must be documented with an expiration date (maximum **12 months**), risk justification, and approval from the policy owner plus Legal/CISO where applicable. Verbal exceptions are invalid. Northstar reviews and republishes this handbook annually each January.
