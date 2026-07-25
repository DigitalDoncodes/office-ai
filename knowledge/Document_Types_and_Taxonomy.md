---
document_name: Document_Types_and_Taxonomy
version: 2.0
status: Approved
owner: Office AI Project
purpose: Define the document classification system, taxonomy, naming conventions, relationships, and lifecycle for all Office AI knowledge assets.
last_updated: 2026-07-25
---

# Document Types and Taxonomy

## 1. Purpose

This document defines how every knowledge asset within the Office AI ecosystem shall be classified, organized, maintained, and interconnected.

A consistent taxonomy improves:

- Knowledge discovery
- AI retrieval
- Future scalability
- Maintainability
- Cross-referencing
- User experience

---

# 2. Knowledge Architecture

Office AI Knowledge Base consists of multiple document types.

Each document belongs to exactly one primary type.

---

# 3. Document Categories

## A. Concept Documents

Purpose:

Explain concepts.

Examples:

- What is GST?
- What is Depreciation?
- What is Input Tax Credit?

These documents answer:

- What
- Why
- When

---

## B. Procedure Documents

Purpose:

Explain how to perform a task.

Examples:

- Create Sales Voucher
- Record Purchase Invoice
- Configure GST in TallyPrime

These documents answer:

How to perform a specific task.

---

## C. Workflow Documents

Purpose:

Explain complete business processes.

Examples:

- Procure to Pay
- Order to Cash
- Month-End Closing

Workflows connect multiple procedures.

---

## D. Decision Guides

Purpose:

Help users choose between multiple options.

Examples:

- Choose GST Rate
- Select Depreciation Method
- Decide TDS Applicability

Decision guides should include decision tables whenever possible.

---

## E. SOP Documents

Purpose:

Explain company-approved operating procedures.

Examples:

- Vendor Creation SOP
- Invoice Approval SOP
- Bank Payment SOP

---

## F. Checklist Documents

Purpose:

Verification before or after completing work.

Examples:

- GST Filing Checklist
- Purchase Verification Checklist
- Audit Readiness Checklist

---

## G. Reference Documents

Purpose:

Quick lookup.

Examples:

- GST Rates
- TDS Rates
- Accounting Standards

---

## H. Troubleshooting Documents

Purpose:

Solve practical business problems.

Examples:

- GST Return Mismatch
- Ledger Difference
- Inventory Variance

---

## I. FAQ Documents

Purpose:

Frequently asked practical questions.

Examples:

- Can ITC be claimed?
- Can I modify a voucher?

---

## J. Templates

Purpose:

Reusable formats.

Examples:

- Journal Entry Template
- SOP Template
- Vendor Evaluation Template

---

# 4. Naming Convention

Every document shall follow:

<Category>_<Topic>_v<Version>.md

Examples:

Concept_GST_Basics_v2.md

Workflow_Procure_to_Pay_v2.md

Procedure_Create_Sales_Voucher_v2.md

Checklist_Month_End_Closing_v2.md

---

# 5. Folder Structure

Knowledge_Base/

├── Concepts/

├── Procedures/

├── Workflows/

├── SOPs/

├── Decision_Guides/

├── Checklists/

├── References/

├── FAQs/

├── Troubleshooting/

├── Templates/

└── Company_Knowledge/

---

# 6. Relationships

Documents should be interconnected.

Example:

Concept

↓

Procedure

↓

Workflow

↓

Checklist

↓

Audit

Every document should include related topics.

---

# 7. Version Control

Every document shall include:

- Version
- Review Date
- Change Log
- Status

---

# 8. Ownership

Each document should have an owner.

Possible owners:

- Finance
- Accounts
- HR
- Administration
- Management
- IT
- Compliance

---

# 9. Review Cycle

Critical documents:

Every 3 months

Operational documents:

Every 6 months

Reference documents:

Annually

Whenever regulations change.

---

# 10. Retirement Policy

Outdated documents should never be deleted.

Instead:

- Archive them.
- Mark as superseded.
- Link to the replacement.

---

# 11. Final Principle

Every document should be:

- Discoverable
- Reusable
- Searchable
- Maintainable
- Connected
- Version Controlled