# Software Requirement Template
*Standard: Inspired by ISO/IEC/IEEE 29148:2018 (Systems and software engineering — Life cycle processes — Requirements engineering)*

## Requirement Metadata
*Each requirement must contain a metadata block for categorization and traceability.*

| Field | Description / Options | Example |
|---|---|---|
| **REQ-ID** | Unique identifier format: `REQ-[Component]-[Number]` | `REQ-AUTH-001` |
| **Title** | Concise description of the capability | User Registration Email Verification |
| **Category** | `Functional` / `Nonfunctional (QoS)` / `Technology Constraint` | `Functional` |
| **Priority** | `Must Have` / `Should Have` / `Could Have` / `Won't Have` (MoSCoW) | `Must Have` |
| **Source** | Stakeholder ID, Document, or Regulation source | `STK-CUST-02`, Product Backlog |
| **Stability** | `Stable` / `Moderate` / `Volatile` | `Stable` |
| **Status** | `Draft` / `Under Review` / `Approved` / `Rejected` | `Approved` |

---

## Requirement Statement
*Write the requirement statement using the standard Imperative format ("shall").*

> **Statement:**
> The system **shall** [perform capability / satisfy condition] when [trigger event / precondition] occurs under [operating constraint / performance level].

*Examples:*
* *Functional:* The system **shall** send a verification email within 5 seconds when a new user completes registration.
* *Nonfunctional (QoS):* The API response time **shall** be less than 200ms for 99% of requests under peak load of 1000 requests per second.
* *Technology Constraint:* The system **shall** run on Node.js version 20.x LTS or higher.

---

## Rationale
*Explain the business value, engineering reasoning, or derived requirement source behind this requirement.*

*Example:* Email verification is required to prevent bot sign-ups and validate user identity for compliance reasons.

---

## Dependency & Conflicts
*List other requirements or design elements that depend on or conflict with this requirement.*

* **Depends on:** `REQ-AUTH-002` (User Registration Form Submission)
* **Conflicts with:** None identified.

---

## Acceptance Criteria
*Specify how compliance will be verified (using Given-When-Then BDD format).*

```gherkin
Scenario: Successful email verification
  Given a new user completes the registration form with valid credentials
  When the registration form is submitted
  Then the system sends a verification link to the user's email address
  And the link is active for exactly 24 hours
```

---

## Change History
*Log modifications made to this specific requirement statement over time.*

| Date | Version | Changed By | Description of Change |
|---|---|---|---|
| 2026-06-10 | v1.0.0 | System Architect | Initial baseline approval. |
