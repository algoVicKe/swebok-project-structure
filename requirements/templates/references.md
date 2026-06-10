# Vocabulary and Standards Citations
*SWEBOK Chapter 1.1: Standard vocabulary citations (ISO/IEC/IEEE 24765)*

This document serves as the central reference mapping internal codebase terminology to international standards.

## 1. Key Industry Standards Cited

### ISO/IEC/IEEE 24765:2017 - Systems and software engineering — Vocabulary
* **Purpose:** Provides a common vocabulary across all systems and software engineering disciplines.
* **Usage:** All definitions in requirements and design artifacts should conform to this vocabulary.
* **Online Reference:** [ISO/IEC/IEEE 24765 online search portal](https://www.computer.org/sevocab)

### ISO/IEC 25010:2011 - Systems and software Quality Requirements and Evaluation (SQuaRE)
* **Purpose:** Defines a quality model comprising 8 product quality characteristics (Functional Suitability, Performance Efficiency, Compatibility, Usability, Reliability, Security, Maintainability, Portability).
* **Usage:** Guides categorization of nonfunctional/QoS requirements. Detailed breakdown is in [quality_model.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/quality_model.md).

### ISO/IEC/IEEE 29148:2018 - Systems and software engineering — Life cycle processes — Requirements engineering
* **Purpose:** Standardizes the processes, tasks, and document structures (such as SRS and SyRS) used in requirements engineering.
* **Usage:** Forms the basis of [srs_template.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/srs_template.md) and [syrs_template.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/requirements/templates/syrs_template.md).

---

## 2. Core Terminology Definitions

* **Requirement:** 
  1. A condition or capability needed by a user to solve a problem or achieve an objective.
  2. A condition or capability that must be met or possessed by a system or system component to satisfy a contract, standard, specification, or other formally imposed documents.
* **Software Requirements Specification (SRS):** A systematic documentation of the essential requirements (functions, performance, design constraints, and attributes) of the software and its external interfaces.
* **System Requirements Specification (SyRS):** Structured collection of requirements for a system (hardware, software, operations, people) as a whole.
* **Derived Requirement:** A requirement that is not explicitly stated by stakeholders, but is deduced or derived from another requirement, or arises from a specific architectural design choice.
* **Nonfunctional Requirement:** A software requirement that describes not what the software will do, but how well the software will do it (e.g. constraints on performance, reliability, security).
