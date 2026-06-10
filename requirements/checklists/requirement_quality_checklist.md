# Requirement Quality Checklist
*SWEBOK Chapter 3.1: Basic Requirements Analysis*

Before a requirement statement is accepted into the Software Requirements Specification (SRS) baseline, it must be evaluated against these quality rules.

---

## 1. Quality Criteria for Individual Requirements

- [ ] **Unambiguous:** Is the requirement interpretable in only *one* way? (Avoid vague words like "fast," "user-friendly," "scalable," "efficient," "sometimes," or "normally").
- [ ] **Testable / Verifiable:** Can an engineer write a concrete test case to prove compliance? (Every requirement must contain numeric bounds or clear pass/fail criteria).
- [ ] **Atomic / Unitary:** Does the statement represent a single decision or requirement? (If it contains "and" or "or," consider splitting it into sub-requirements).
- [ ] **Binding / Necessary:** Is the client willing to pay for it? Does it represent an essential stakeholder need or a legally required compliance constraint?
- [ ] **Feasible:** Is the requirement implementable within the budget, schedule, technology stack, and resource constraints of the project?
- [ ] **Traceable:** Does it have a unique ID and a traceable source stakeholder or parent requirement? (Must connect in the [traceability_matrix.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/traceability_matrix.csv)).

---

## 2. Quality Criteria for the Requirements Collection

- [ ] **Complete:** Does the specification address all boundary conditions, exception states, and error handling behaviors?
- [ ] **Concise:** Is there zero redundant or extraneous content?
- [ ] **Internally Consistent:** Are there zero conflicting requirements? (e.g. Requirement A demanding a p99 response time under 10ms, while Requirement B mandates a multi-layer database encryption handshake that takes 50ms).
- [ ] **Externally Consistent:** Does the requirement collection align perfectly with the source material (contracts, system design documents, regulations)?

---

## 3. The "5-Whys" Validation Rule
*For any requirement that appears to dictate a specific technology solution rather than a customer problem, apply the 5-Whys query.*

* **Example:** "We must use MongoDB."
  1. *Why?* To store user documents easily.
  2. *Why?* Because the data structure changes frequently.
  3. *Why?* Because we support custom metadata fields defined by users at runtime.
  4. *Why?* Because different business verticals need custom fields.
  5. *Why?* Because our core product is sold as a customizable platform to diverse businesses.
* **Derived Quality Requirement:** The system shall support runtime user-defined custom metadata fields (which redirects the solution design from just hardcoding "MongoDB" to designing a flexible metadata model).
