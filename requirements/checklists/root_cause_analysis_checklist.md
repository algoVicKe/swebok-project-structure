# Root Cause Analysis (5-Whys) Checklist
*SWEBOK Chapter 7.6: Requirements Process Quality and Improvement*

Use this checklist when a defect, schedule slip, or requirement failure occurs to perform a structured 5-Whys root cause analysis and identify process improvements.

---

## 1. Problem Description
- [ ] **Define the Incident:** Clearly state what went wrong (e.g., "Feature X did not support Safari browser on release, causing transaction failures").
- [ ] **Quantify the Impact:** State the scope of the problem (e.g., "Affected 12% of active users; resolved in 6 hours with hotfix").
- [ ] **Identify Stakeholders Involved:** List roles involved (Product Owner, QA, Developer).

---

## 2. 5-Whys Analysis Walkthrough

*Ask "Why did this happen?" repeatedly until the underlying process failure (root cause) is identified.*

1. **Why?** (First level causal factor):
   * *Answer:* Safari was not tested prior to deployment.
2. **Why?** (Second level causal factor):
   * *Answer:* The QA team only ran regression tests on Chrome.
3. **Why?** (Third level causal factor):
   * *Answer:* Our automated testing pipeline did not include Safari runtimes.
4. **Why?** (Fourth level causal factor):
   * *Answer:* Safari testing configuration was disabled in the CI YAML because of license limits.
5. **Why?** (Fifth level / Root Cause):
   * *Answer:* The platform constraints list in the [platform_compliance_checklist.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/checklists/platform_compliance_checklist.md) was not integrated as a gating check in the deployment pipeline.

---

## 3. Preventive Action & Continuous Improvement
- [ ] **Identify Action Items:** Define specific tasks to prevent recurrence (e.g., "Add Safari testing container back to CI workflows").
- [ ] **Assign Ownership:** Assign tasks to owners with target completion dates.
- [ ] **Update Process Assets:** Update checklists (e.g., [definition_of_done.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/checklists/definition_of_done.md)) or templates to prevent similar omissions in future requirements phases.
- [ ] **Log in PDCA Cycle:** Log the improvement action in [pdca_cycle_log.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/process/pdca_cycle_log.csv).
