# SWEBOK Chapters 1 & 2 - Tools and Practices Project Structure

This project structure (`project-structure-1`) provides a comprehensive workspace layout and template library mapping to Chapters 1 and 2 of the Software Engineering Body of Knowledge (SWEBOK v3/v4). It integrates software requirements engineering and software architecture design into standard file-based artifacts that are easily version-controlled in a modern codebase.

## Directory Structure Decisions

The folder structure is organized into role-based subdirectories under two major domain folders representing the SWEBOK chapters:

```
project-structure-1/
├── README.md               # Structural guidelines and SWEBOK mappings (this file)
├── requirements/           # Chapter 1: Software Requirements
│   ├── templates/          # Formal document structures (SRS, Use Cases, User Stories, Gherkin)
│   ├── checklists/         # Verification checklists for secure and quality requirements
│   ├── matrices/           # Spreadsheets/CSV definitions for tracing and attributes
│   ├── scripts/            # Automation scripts for sizing, tracking, metrics, and models
│   └── process/            # Logs and records of collaborative processes (CCB, JAD, WQs)
├── architecture/           # Chapter 2: Software Architecture
│   ├── adrs/               # Architectural Decision Records (ADRs)
│   ├── descriptions/       # Architecture documents, views (4+1), patterns, schemas
│   ├── evaluations/        # Evaluation templates and assessments (ATAM, SAAM, STRIDE)
│   └── scripts/            # Automation scripts for complexity and conformance checks
└── workflows/              # DevOps and continuous integration pipeline descriptors
```

### Rationale for Folder Categories

1. **`templates/`**: Separate text-based document structures and specifications. Keeping templates isolated makes them reusable for future features or requirements elicitation cycles.
2. **`checklists/`**: Reusable validation lists (e.g. security constraints, quality metrics). This ensures compliance reviews can be systematically performed before development.
3. **`matrices/`**: Relational tables (represented as versionable CSV/Markdown formats). Storing matrices in Git allows tracing changes, impact analysis, and collaborative edits without proprietary lock-in.
4. **`scripts/`**: Executable automation (Python). To prioritize code-based tools, we supply runnable scripts that measure cyclomatic complexity, compute project metrics (ROI, WSJF, Functional Size), parse traceability tags, and generate compliance reports.
5. **`process/`**: Temporary logs and meeting minutes (CCB, workshops). This separates the historical process context from the active software specification artifacts.
6. **`adrs/`**: Decoupled design decisions. ADRs are stored alongside requirements/architecture descriptions to serve as a history of "why" certain technology constraints or designs were selected.

---

## Complete Tool and Practice Index

### Chapter 1: Software Requirements

| Section | Tool / Practice | File Path |
|---|---|---|
| **1.1 Fundamentals** | Stakeholder Interview Template | [stakeholder_interviews_notes.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/process/stakeholder_interviews_notes.md) |
| | Base Requirements Template | [requirements_template.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/requirements_template.md) |
| | Vocabulary Citations | [references.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/references.md) |
| **1.2 Categories** | Requirement Categorization | [categorization_matrix.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/categorization_matrix.csv) |
| | ISO/IEC 25010 Quality Model | [quality_model.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/quality_model.md) |
| **1.3 Product vs Project** | Project Charter Template | [project_charter.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/project_charter.md) |
| **1.4 Functional** | Use Case Diagram (PlantUML) | [use_case_diagram.puml](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/use_case_diagram.puml) |
| | User Stories Template | [user_stories.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/user_stories.md) |
| | Gherkin Feature File | [bdd_scenario.feature](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/bdd_scenario.feature) |
| | Functional SRS Spec | [srs_functional_spec.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/srs_functional_spec.md) |
| **1.5 Nonfunctional** | Quality Attribute Notes | [quality_attribute_workshop.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/process/quality_attribute_workshop.md) |
| | Security Checklist | [security_checklist.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/checklists/security_checklist.md) |
| **1.6 Tech Constraints** | Architecture Decision Records | [ADR_TEMPLATE.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/adrs/ADR_TEMPLATE.md) |
| | Technology Selection Matrix | [technology_selection_matrix.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/technology_selection_matrix.csv) |
| | Platform Compliance Check | [platform_compliance_checklist.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/checklists/platform_compliance_checklist.md) |
| | Software Composition Analysis | [dependency-check-config.xml](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/dependency-check-config.xml) |
| **1.7 QoS Constraints** | SLA Document Template | [sla_template.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/sla_template.md) |
| | Reliability Modeling Script | [reliability_modeling.py](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/scripts/reliability_modeling.py) |
| | JMeter Load Test Template | [jmeter_test_plan.jmx](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/jmeter_test_plan.jmx) |
| **1.8 Why Categorize** | Perfect Technology Filter | [perfect_technology_filter.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/perfect_technology_filter.md) |
| | Stakeholder Analysis | [stakeholder_analysis_matrix.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/stakeholder_analysis_matrix.csv) |
| | Traceability Matrix | [traceability_matrix.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/traceability_matrix.csv) |
| **1.9 System vs Software** | System Requirements Spec (SyRS)| [syrs_template.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/syrs_template.md) |
| | Software Requirements Spec (SRS)| [srs_template.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/srs_template.md) |
| | Requirement Derivation | [requirement_derivation_matrix.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/requirement_derivation_matrix.csv) |
| **1.10 Derived Reqs** | Requirement Derivation Log | [requirement_derivation_log.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/requirement_derivation_log.csv) |
| | Design Rationale Template | [design_rationale_template.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/descriptions/design_rationale_template.md) |
| **1.11 Reqs Activities** | CCB Meeting Notes | [ccb_meeting_notes.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/process/ccb_meeting_notes.md) |
| **2.1 Reqs Sources** | Stakeholder Mapping Matrix | [stakeholder_mapping.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/stakeholder_mapping.csv) |
| | Persona Creation Workshop | [persona_creation_notes.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/process/persona_creation_notes.md) |
| | User Class Hierarchy | [user_class_hierarchy.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/user_class_hierarchy.md) |
| | Legacy System Doc Review | [legacy_system_review.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/process/legacy_system_review.md) |
| **2.2 Elicitation Tech** | User Story Mapping Schema | [user_story_map_export.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/user_story_map_export.csv) |
| | Prototyping Specifications | [prototype_spec.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/prototype_spec.md) |
| | JAD Session Notes Template | [jad_session_notes.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/process/jad_session_notes.md) |
| | QFD House of Quality Matrix | [qfd_house_of_quality.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/qfd_house_of_quality.csv) |
| **3.1 Basic Analysis** | Requirement Quality Checklist | [requirement_quality_checklist.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/checklists/requirement_quality_checklist.md) |
| | 5-Whys Worksheet | [5_whys_worksheet.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/process/5_whys_worksheet.md) |
| | Peer Review Checklist | [requirement_peer_review_checklist.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/checklists/requirement_peer_review_checklist.md) |
| | Feasibility Analysis | [feasibility_analysis.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/feasibility_analysis.md) |
| **3.2 Economics of QoS** | Value-Cost Graph CSV | [value_cost_analysis.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/value_cost_analysis.csv) |
| | QoS Break-Even Script | [breakeven_analysis.py](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/scripts/breakeven_analysis.py) |
| | ROI Calculation Script | [roi_calculator.py](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/scripts/roi_calculator.py) |
| | Quality Trade-off Analysis | [quality_attribute_tradeoff_analysis.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/quality_attribute_tradeoff_analysis.md) |
| **3.3 Formal Analysis** | Formal Specification Guide | [formal_specification_notes.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/formal_specification_notes.md) |
| | SPIN Promela Model Spec | [model_checker_spec.promela](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/model_checker_spec.promela) |
| | Isabelle/Coq Proof Script | [theorem_prover.v](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/theorem_prover.v) |
| **3.4 Conflict Resolution** | Conflict Resolution Workshop | [conflict_resolution_workshop.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/process/conflict_resolution_workshop.md) |
| | UVL Feature Model | [feature_model.uvl](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/feature_model.uvl) |
| | Customization Point Design | [customization_points.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/customization_points.md) |
| | Scope Management Plan | [scope_management_plan.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/scope_management_plan.md) |
| | Negotiation Framework | [negotiation_framework.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/negotiation_framework.md) |
| **4.1 Unstructured Spec** | Business Rules Catalog | [business_rules_catalog.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/business_rules_catalog.csv) |
| **4.2 Structured Spec** | Use Case Specification | [use_case_template.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/use_case_template.md) |
| | Actor-Action Checklist | [actor_action_checklist.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/checklists/actor_action_checklist.md) |
| **4.3 Acceptance Criteria** | Acceptance Criteria Template | [acceptance_criteria.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/acceptance_criteria.md) |
| **4.4 Model-Based Spec** | Mermaid Model Specification | [mermaid_diagrams.mmd](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/mermaid_diagrams.mmd) |
| **4.5 Add. Attributes** | Requirement Attribute Sheet | [requirement_attributes.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/requirement_attributes.csv) |
| | Planguage Templates | [planguage_template.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/planguage_template.md) |
| | Requirements Change Log | [change_history_log.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/process/change_history_log.csv) |
| **4.6 Inc/Comp Spec** | Git Version Control Guidelines| [version_control_guidelines.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/process/version_control_guidelines.md) |
| **5.1 Reviews** | Definition of Done Checklist | [definition_of_done.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/checklists/definition_of_done.md) |
| **5.2 Simulation** | Executable UML Spec Schema | [executable_uml_spec.xuml](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/executable_uml_spec.xuml) |
| | Simulation Input Schema | [simulation_input.json](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/simulation_input.json) |
| **5.3 Prototyping** | HTML Prototype Scaffolding | [clickable_prototype_scaffold.html](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/clickable_prototype_scaffold.html) |
| **6.1 Scrubbing** | MoSCoW Prioritization Matrix | [moscow_prioritization.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/moscow_prioritization.csv) |
| **6.2 Change Control** | Change Request Form Template | [change_request_form.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/change_request_form.md) |
| | Change Impact Analysis Template| [impact_analysis_template.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/impact_analysis_template.md) |
| | Functional Size Measurement | [fsm_analyzer.py](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/scripts/fsm_analyzer.py) |
| **6.3 Scope Matching** | Velocity Tracking Matrix | [velocity_tracking.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/velocity_tracking.csv) |
| | Capacity Planning Sheet | [capacity_planning.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/capacity_planning.csv) |
| | Estimation Meeting Notes | [estimation_notes.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/process/estimation_notes.md) |
| **7.1 Iterative Nature** | Backlog Refinement notes | [backlog_refinement_notes.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/process/backlog_refinement_notes.md) |
| **7.2 Prioritization** | Kano Survey Schema | [kano_survey_schema.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/kano_survey_schema.csv) |
| | WSJF Calculation Script | [wsjf_calculator.py](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/scripts/wsjf_calculator.py) |
| **7.3 Tracing** | Requirement Tracing Script | [traceability_parser.py](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/scripts/traceability_parser.py) |
| **7.4 Stability** | Stability Assessment Matrix | [stability_assessment_matrix.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/stability_assessment_matrix.csv) |
| | Volatility Tracking Log | [volatility_tracking_log.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/matrices/volatility_tracking_log.csv) |
| **7.5 Measuring** | Defect Density Calculator | [defect_density_calculator.py](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/scripts/defect_density_calculator.py) |
| **7.6 Improvement** | Goal-Question-Metric Plan | [gqm_plan.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/gqm_plan.md) |
| | Root Cause analysis Checklist | [root_cause_analysis_checklist.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/checklists/root_cause_analysis_checklist.md) |
| | PDCA Cycle Log | [pdca_cycle_log.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/process/pdca_cycle_log.csv) |
| **8.1-8.3 Tools** | Tcases Input Schema | [tcases_input_template.json](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/tcases_input_template.json) |

### Chapter 2: Software Architecture

| Section | Tool / Practice | File Path |
|---|---|---|
| **1.1 Senses of Arch** | Architecture Description | [architecture_description.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/descriptions/architecture_description.md) |
| **1.2 Stakeholders** | Quality Attribute Scenarios | [quality_attribute_scenarios.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/quality_attribute_scenarios.md) |
| | ATAM Scenario Utility Tree | [atam_utility_tree.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/atam_utility_tree.csv) |
| **1.3 Uses of Arch** | Reverse Engineering Guide | [reverse_engineering_guide.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/descriptions/reverse_engineering_guide.md) |
| | Dependency Analysis Schema | [dependency_analysis_config.json](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/descriptions/dependency_analysis_config.json) |
| **2.1 Views** | Kruchten 4+1 Views Template | [4_plus_1_views_template.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/descriptions/4_plus_1_views_template.md) |
| **2.2 Patterns/Styles** | Architectural Pattern Catalog | [pattern_catalog.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/descriptions/pattern_catalog.md) |
| | OpenAPI (Swagger) REST Template| [openapi_spec_template.yaml](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/descriptions/openapi_spec_template.yaml) |
| **2.3 ADLs** | AADL Source Specification | [architecture_description.aadl](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/descriptions/architecture_description.aadl) |
| **2.4 Signif. Decisions** | Architecture Decision Record | [ADR_TEMPLATE.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/adrs/ADR_TEMPLATE.md) |
| | Technical Debt Backlog | [technical_debt.todo](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/descriptions/technical_debt.todo) |
| **3.1 Context** | Architectural Drivers | [architectural_drivers.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/architectural_drivers.md) |
| **3.1.1 Relation to Design**| Arch vs Design Decision Boundary | [architecture_vs_design_boundary.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/adrs/architecture_vs_design_boundary.md) |
| **3.2 Arch Design** | ADD Process Outputs Template | [add_design_outputs.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/descriptions/add_design_outputs.md) |
| **3.2.1 Arch Analysis** | ASR Identification List | [asr_list.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/asr_list.md) |
| | QAW Scenario Notes | [qaw_notes.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/qaw_notes.md) |
| | System Context (PlantUML) | [system_context.puml](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/descriptions/system_context.puml) |
| **3.2.2 Arch Synthesis**| Tradeoff Analysis Matrix | [stakeholder_analysis_matrix.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/stakeholder_analysis_matrix.csv) |
| | Design Space Explorer Script | [design_space_explorer.py](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/scripts/design_space_explorer.py) |
| **3.2.3 Evaluation** | ATAM Evaluation Report | [atam_evaluation_report.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/atam_evaluation_report.md) |
| | SAAM Scenario Matrix | [saam_scenarios.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/saam_scenarios.csv) |
| | Sensitivity Points Register | [risk_analysis.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/risk_analysis.csv) |
| **3.3 Practices** | Reusable Tactics Library | [tactics_library.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/descriptions/tactics_library.md) |
| | ATAM Method Checklist | [atam_checklist.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/atam_checklist.md) |
| **3.4 Large Scale** | Conformance Checker Script | [conformance_checker.py](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/scripts/conformance_checker.py) |
| | Conformance Pipeline Workflow | [conformance_check.yaml](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/workflows/conformance_check.yaml) |
| **4.1-4.3 Reviews** | STRIDE Threat Modeling | [threat_modeling_stride.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/threat_modeling_stride.md) |
| | Fault Tree Analysis | [fault_tree_analysis.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/fault_tree_analysis.md) |
| | Interactive Review Checklist | [active_review_checklist.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/active_review_checklist.md) |
| | Review Assignment Matrix | [review_assignment_matrix.csv](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/review_assignment_matrix.csv) |
| | Review Board Notes | [review_board_notes.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/evaluations/review_board_notes.md) |
| **4.4 Metrics** | Code Complexity/Size Analyzer | [code_metrics_analyzer.py](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/scripts/code_metrics_analyzer.py) |
| | DevOps Performance Script | [devops_metrics_parser.py](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/scripts/devops_metrics_parser.py) |
