# Northstar Analytics — Legal Terms, MSA Framework, and Compliance Guide

**Document ID:** `LEG-COMP-2026-11`
**Owner:** Legal, Privacy & Regulatory Affairs
**Disclaimer:** This document is a detailed fictional reference dataset created for software testing and RAG retrieval evaluation. It does not constitute formal legal advice.

---

## 1. Master Services Agreement (MSA) Core Provisions

### `CLAUSE-1.2` — Scope of Services and Authorized Users
Northstar grants Customer a non-exclusive, non-transferable, revocable right during the Subscription Term to access and use the Platform solely for Customer's internal business operations up to the contracted seat count and storage tier. Customer may not resell, sublicense, benchmark publicly without written consent, or reverse-engineer underlying models or proprietary retrieval heuristics.

### `CLAUSE-3.4` — Fees, Invoicing, and Late Payment Interest
Subscription fees are billed annually in advance unless an Order Form specifies quarterly billing. Undisputed invoices are payable **Net 30 days** from invoice date. Late undisputed balances accrue interest at the lesser of **1.5% per month** or the maximum rate permitted by law. Northstar may suspend non-essential API write access after **15 days** past due following at least **7 business days' written notice**, without waiving payment obligations.

### `CLAUSE-3.7` — Taxes and Withholding
All quoted fees are exclusive of GST, VAT, sales tax, or analogous indirect taxes. Where applicable withholding tax (e.g., TDS under Indian Income Tax Act) must be deducted by Customer, Customer shall furnish a valid tax deduction certificate within **60 days** of the end of the financial quarter.

---

## 2. Service Level Agreement (SLA) and Service Credits

### `CLAUSE-5.1` — Monthly Uptime Commitment
Northstar targets **99.9% Monthly Uptime Percentage** for the Core API and Query endpoints on Business and Enterprise plans (excluding scheduled maintenance announced at least **48 hours** in advance during off-peak Sunday windows).

| Monthly Uptime Percentage | Service Credit (% of Monthly Pro-Rata Fee) |
| :--- | :--- |
| `< 99.9%` to `>= 99.0%` | **10%** |
| `< 99.0%` to `>= 95.0%` | **25%** |
| `< 95.0%` | **50%** |

### `CLAUSE-5.3` — Credit Claim Procedure (`SLA-CLAIM-15`)
To receive a Service Credit, Customer must submit a written ticket referencing affected timestamps and `request_id` logs within **15 business days** after the end of the affected calendar month. Credits apply solely against future invoices, are **not redeemable for cash**, and represent Customer's sole and exclusive monetary remedy for uptime shortfalls.

### `CLAUSE-5.4` — SLA Exclusions
Downtime is excluded when caused by: (a) Force Majeure events; (b) Customer's third-party API keys (e.g., exhausted Gemini quota `LLM-GEM-5008`); (c) Customer network/proxy TLS errors; (d) unsupported local modifications or beta/experimental features explicitly labeled `Preview`.

---

## 3. Confidentiality and Non-Disclosure (`CLAUSE-7.*`)

### `CLAUSE-7.1` — Definition and Standard of Care
Confidential Information includes any non-public technical, financial, security, legal, or business information marked confidential or reasonably understood as confidential given its nature. The receiving party must protect Confidential Information using at least reasonable care and no less care than it uses for its own similar information.

### `CLAUSE-7.2` — Exclusions from Confidentiality
Obligations do not apply to information that: (a) is or becomes publicly available without breach; (b) was lawfully known before disclosure without restriction; (c) is independently developed without reference to Confidential Information; or (d) is rightfully received from a third party free of confidentiality duty.

### `CLAUSE-7.3` — Compelled Disclosure
If legally compelled (subpoena, court order, regulatory demand) to disclose Confidential Information, the receiving party must give prompt prior written notice (where legally permitted) and cooperate reasonably with efforts to seek a protective order, disclosing only the minimum legally required portion.

### `CLAUSE-7.4` — Survival Period
Confidentiality obligations survive termination or expiration of the Agreement for **5 years**, except for **trade secrets**, which remain protected for **as long as they qualify as trade secrets under applicable law**.

---

## 4. Intellectual Property and AI Output Ownership (`CLAUSE-8.*`)

### `CLAUSE-8.1` — Customer Data and Generated Outputs
As between the parties, Customer retains all right, title, and interest in and to uploaded documents ("Customer Data"), derived local embeddings stored strictly for Customer's workspace, and AI-generated outputs created specifically from Customer Data. Northstar does **not** use Customer Data or prompts to train foundational or cross-customer machine learning models without explicit signed opt-in consent.

### `CLAUSE-8.2` — Platform IP and Feedback License
Northstar retains all IP rights in the Platform software, orchestration code, documentation, and trademarks. If Customer voluntarily provides product improvement suggestions ("Feedback"), Customer grants Northstar a perpetual, royalty-free, irrevocable license to incorporate such Feedback without attribution or compensation, provided Customer's identity and Confidential Information are never disclosed.

### `CLAUSE-8.3` — No Guarantee of Non-Infringement or Uniqueness for AI Outputs
Because probabilistic language models can produce similar phrasing across unrelated users, Customer acknowledges that AI outputs may not be unique and must undergo **human review** before reliance in legal filings, medical decisions, financial advice, or regulatory submissions.

---

## 5. Limitation of Liability and Indemnification (`CLAUSE-9.*` & `CLAUSE-10.*`)

### `CLAUSE-9.1` — Exclusion of Consequential Damages
Except for Excluded Claims, neither party is liable for any indirect, incidental, special, punitive, consequential, or lost-profit damages, even if advised of the possibility of such damages.

### `CLAUSE-9.2` — Aggregate Liability Cap
Except for Excluded Claims, each party's total cumulative liability arising out of or related to the Agreement shall not exceed the **total fees paid or payable by Customer during the 12 months immediately preceding the first event giving rise to liability** (the "General Cap").

### `CLAUSE-9.3` — Super-Cap for Data Protection Breaches
For breaches of confidentiality or the Data Processing Addendum (DPA) caused by a party's negligence, aggregate liability is subject to an enhanced **Super-Cap of 2x (two times) the 12-month fees**, or **USD 250,000**, whichever is greater, for Enterprise contracts.

### `CLAUSE-9.4` — Excluded Claims (Uncapped)
The caps above do **not** apply to: (a) death or bodily injury caused by negligence; (b) fraud or willful misconduct; (c) Customer's unpaid fee obligations; (d) breach of license restrictions (`CLAUSE-1.2`); or (e) third-party IP indemnification obligations under `CLAUSE-10.1`.

### `CLAUSE-10.1` — IP Indemnification by Northstar
Northstar will defend, indemnify, and hold harmless Customer against third-party claims alleging that the unmodified Platform infringes a valid patent, copyright, or trademark. Exclusions apply where infringement arises from Customer Data, unauthorized modifications, or combinations with third-party software not supplied by Northstar.

---

## 6. Data Protection, Privacy, GDPR, and India DPDP Act 2023 (`CLAUSE-11.*`)

### `CLAUSE-11.1` — Roles and Processing Boundaries
For Customer Data containing personal data, Customer acts as the **Data Controller / Data Fiduciary** and Northstar acts as the **Data Processor / Data Processor (DPDP)** processing personal data solely on documented instructions from Customer.

### `CLAUSE-11.2` — Security Breach Notification Timelines
- **External Customer Notice:** Northstar shall notify Customer without undue delay and no later than **72 hours** after confirming a Personal Data Breach affecting Customer Data (consistent with GDPR Article 33).
- **Internal Employee Escalation:** Engineers discovering a suspected breach must alert Security Operations within **1 hour** (see `HR-POL-2026-V4`, Section 6.1).
- Notification shall describe the nature of the breach, approximate record categories/counts, likely consequences, and mitigation steps already taken.

### `CLAUSE-11.3` — Data Subject Rights Assistance
Northstar provides self-service deletion and export tools enabling Customer to respond to access, correction, erasure, and portability requests within statutory deadlines (e.g., **30 days** under GDPR; promptly as prescribed under India's **Digital Personal Data Protection Act, 2023**).

### `CLAUSE-11.4(b)` — Sub-Processor Approval and Objection Right
A current list of authorized sub-processors (cloud hosting, optional LLM providers) is published in the Trust Center. Northstar must provide at least **30 days' prior written notice** before engaging a new sub-processor handling Customer personal data. Customer may object on reasonable data-protection grounds within **15 days** of notice; if unresolved within 30 days, Customer may terminate the affected Order Form and receive a pro-rata refund of prepaid unused fees.

### `CLAUSE-11.5` — Cross-Border Transfers
Where EU/EEA or UK personal data is transferred outside adequate jurisdictions, the parties incorporate the **EU Standard Contractual Clauses (SCCs, Module 2: Controller-to-Processor)** and UK International Data Transfer Addendum by reference. Local-only deployments using embedded Chroma DB and local LLMs transmit **zero Customer Data** outside the host machine.

### `CLAUSE-11.6` — Statutory Deletion vs. Backups
Upon written termination instruction, Northstar deletes live production Customer Data within **30 days** and provides a written certificate of deletion upon request. Encrypted disaster-recovery backups purge naturally within **35 days** via rolling overwrite.

---

## 7. Security Audits and Regulatory Compliance (`CLAUSE-12.*`)

### `CLAUSE-12.1` — Annual Third-Party Certifications
Northstar maintains annual **SOC 2 Type II** and **ISO/IEC 27001** audit reports. Upon request (max once every 12 months) under active NDA, Northstar provides executive summary audit reports and penetration-test attestation letters.

### `CLAUSE-12.2` — Customer Audit Rights
Direct on-site or remote inspections are permitted only if: (a) written audit reports do not reasonably answer specific compliance questions; (b) Customer gives at least **30 days' prior written notice**; (c) the audit occurs during normal business hours at Customer's expense; and (d) it does not expose other tenants' data or compromise multi-tenant security.

---

## 8. Term, Termination, and Transition Assistance (`CLAUSE-13.*`)

### `CLAUSE-13.1` — Renewal and Notice to Non-Renew
Annual subscriptions auto-renew for successive 12-month periods unless either party provides written notice of non-renewal at least **30 days before the end of the current term**. Renewal price increases are capped at **7% per year** unless new modules or higher tiers are added.

### `CLAUSE-13.2` — Termination for Cause
Either party may terminate immediately upon written notice if the other party commits a **material breach** and fails to cure it within **30 days** after receiving detailed written notice describing the breach, or enters insolvency/liquidation proceedings.

### `CLAUSE-13.3` — Effect of Termination & Export Window
Customer has **30 calendar days** post-termination to export Customer Data in standard machine-readable formats (JSON, Markdown, original PDFs/DOCX). After day 30, live deletion commences per `CLAUSE-11.6`.

---

## 9. Force Majeure, Export Controls, and Open-Source Licensing

### `CLAUSE-14.1` — Force Majeure
Neither party is liable for delay or failure caused by events beyond reasonable control (acts of God, war, terrorism, earthquakes, widespread power/telecom grid outages, government embargoes), excluding payment obligations already due. If a Force Majeure event prevents core service delivery for more than **45 consecutive days**, either party may terminate the affected Order Form with a pro-rata refund of unused prepaid fees.

### `CLAUSE-15.1` — Export Controls & Sanctions
Customer represents that it is not located in, organized under, or owned/controlled by any party subject to comprehensive trade sanctions (OFAC, EU, UK, UN, or applicable Indian export regulations) and will not use the Platform for prohibited military end-uses or restricted nuclear/biological weapons development.

### `CLAUSE-16.1` — Open-Source Software (OSS) Compliance
Third-party libraries bundled or integrated into the Platform (such as MIT, Apache 2.0, and BSD licensed packages) remain governed by their respective open-source licenses. Engineering must obtain Legal approval (`OSS-REV-08`) before introducing **strong copyleft licenses** (such as GPLv3 or AGPLv3) into proprietary distributed binaries to avoid unintended source-disclosure obligations.

---

## 10. Governing Law, Dispute Resolution, and General Clauses

### `CLAUSE-17.1` — Governing Law and Venue
Unless an Order Form states otherwise (for example, Delaware law for US enterprise agreements), this Agreement is governed by the **laws of India**, without regard to conflict-of-laws principles.

### `CLAUSE-17.2` — Escalation and Arbitration
Before initiating formal proceedings, authorized executives of both parties must attempt good-faith negotiation for **30 days**. Unresolved disputes shall be finally settled by binding arbitration under the **Arbitration and Conciliation Act, 1996** (or SIAC Rules for cross-border contracts exceeding **USD 500,000**), seated in **Bengaluru, India**, before a sole arbitrator (or three arbitrators for claims exceeding **INR 5 Crore**), conducted in English.

### `CLAUSE-17.3` — Entire Agreement, Severability, and Assignment
This Agreement (together with Order Forms and DPA) constitutes the entire agreement and supersedes all prior verbal proposals or marketing decks. Neither party may assign the Agreement without written consent, except to an affiliate or successor in a merger or acquisition involving substantially all assets (provided the assignee is not a direct competitor). If any provision is held unenforceable, the remaining provisions continue in full force.
