# Requirement Peer Review Checklist
*SWEBOK Chapter 3.1: Basic Requirements Analysis (Review & Quality Verification)*

Use this checklist during collaborative peer review sessions to guide inspection of the Software Requirements Specification (SRS) document.

---

## 1. Review Preparation
- [ ] **Multi-Perspective Representation:** Ensure the review panel includes at least one representative from:
  - Product Management / Business Analysis (checks business alignment)
  - Software Engineering (checks technical feasibility and architecture impact)
  - Quality Assurance (checks testability and edge conditions)
- [ ] **Pre-Review Reading:** All reviewers must read the candidate requirements document individually prior to the review meeting.

---

## 2. Review Inspection Questions

### 2.1 Clarity & Comprehension
- [ ] Are all terms defined clearly in the glossary?
- [ ] Are there any statements that rely on subjective terms (e.g., "fast", "robust", "optimized")?
- [ ] Are diagrams (PlantUML/Mermaid) aligned with the text description?

### 2.2 Feasibility & Constraints
- [ ] Can this be implemented using our current technology stack without introducing significant technical debt?
- [ ] Does this requirement conflict with any existing system constraints or architectural decisions?

### 2.3 Exception & Edge Cases
- [ ] Does the requirement specify what happens when an external service times out?
- [ ] Is error handling clearly defined? (e.g. what should be shown to the user vs logged to the server?)
- [ ] Are boundary conditions specified? (e.g. maximum characters, payment limits, date ranges).

---

## 3. Post-Review Actions
- [ ] **Defect Log:** Document all issues, ambiguities, and concerns discovered during the review.
- [ ] **Action Items:** Assign owners and target dates to resolve each requirement defect.
- [ ] **Follow-up Gate:** Determine if the requirement needs another formal review or if it can be approved asynchronously once defects are resolved.
