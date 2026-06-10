# Perfect Technology Filter Worksheet
*SWEBOK Chapter 1.8: Why Categorize Requirements This Way?*

Use this worksheet to separate core business rules (functional requirements) from technology constraints (nonfunctional requirements/design choices).

---

## The Perfect Technology Filter Question
> *"If we had infinite computing power, zero latency, infinite bandwidth, and infinite storage for free, would this requirement still exist?"*

* **If YES:** It is a core **Business Policy / Functional Requirement**. It dictates *what* the system must do regardless of how it is implemented.
* **If NO:** It is a **Technology Constraint / Design Choice**. It dictates *how* the system accommodates real-world technology limits.

---

## Filter Analysis Table

Use this table during elicitation workshops to screen requirements before documenting them in the SRS.

| Candidate Requirement Statement | Answer to Filter Question | Classification | Action |
|---|---|---|---|
| *The database must replicate data to three availability zones every 50ms.* | **No.** If bandwidth and speed were infinite, instant replication would be default; this is a constraint. | Technology Constraint / QoS | Move to [sla_template.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/sla_template.md) |
| *A user cannot withdraw funds if their account balance is negative.* | **Yes.** Even with infinite computing power, this business rule remains binding. | Functional Requirement | Document in [srs_template.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/srs_template.md) Section 3.1 |
| *The API shall compress payload data using Gzip compression before transfer.* | **No.** Under infinite bandwidth, data compression is unnecessary. | Technology Constraint | Document in [ADR_TEMPLATE.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/adrs/ADR_TEMPLATE.md) |
| *An invoice must show the local tax rate corresponding to the billing address.*| **Yes.** The business logic of taxing transactions does not depend on computational power. | Functional Requirement | Document in [srs_template.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/srs_template.md) Section 3.1 |

---

## Rationale for Differentiating

1. **Avoids Premature Architecture Lock-in:** Developers focus on business policies first without coupling code to specific databases or platforms.
2. **Facilitates Migration:** If the underlying technology changes (e.g. migrating from VM to Serverless), business policies remain unchanged.
3. **Optimizes Testing:** Functional requirements are verified with unit tests, whereas technology constraints are verified with load, platform, and security tests.
