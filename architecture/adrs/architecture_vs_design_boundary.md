# Architectural vs. Design Decisions Boundary Guidance
*SWEBOK Chapter 3.1.1: Relation of Architecture to Design*

This guidelines document establishes the boundary rules for identifying whether a technical decision must be captured in a formal Architectural Decision Record (ADR) or left to individual developers as a design choice.

---

## 1. Defining the Boundary

```
┌─────────────────────────────────────────────────────────────────┐
│                     DECISION CLASSIFICATION                     │
└────────────────────────────────┬────────────────────────────────┘
                                 │
                 Is it hard or costly to change?
                 Does it impact multiple modules?
                 Does it directly affect QoS SLAs?
                                 │
                ┌────────────────┴────────────────┐
                ▼ Yes                             ▼ No
    ┌───────────────────────┐         ┌───────────────────────┐
    │ ARCHITECTURAL DECISION │         │  LOCAL DESIGN CHOICE  │
    │  (Requires formal ADR) │         │ (Covered by standard  │
    └───────────────────────┘         │   code review/PRs)    │
                                      └───────────────────────┘
```

---

## 2. Decision Classification Matrix

| Decision Domain | Architectural Decision (Formal ADR) | Design Choice (PR / Code Review) |
|---|---|---|
| **System Patterns** | Changing from Monolithic to Microservices. | Using Strategy Pattern instead of Factory inside a service. |
| **Data Storage** | Swapping primary DB from PostgreSQL to DynamoDB. | Adding an index to a table to speed up a specific search query. |
| **Networking** | Adopting GraphQL over REST for external client APIs. | Naming paths for specific controller endpoints. |
| **Programming Language**| Rewriting a backend service in Go instead of Python. | Splitting a function into helper utilities. |
| **Security** | Implementing OAuth2 / JWT authentication. | Selecting a specific library wrapper for hashing passwords. |

---

## 3. The 3-Criteria Test

If a technical decision satisfies at least **one** of the following criteria, it is considered **Architectural** and must be logged using [ADR_TEMPLATE.md](file:///Ubuntu/home/sensei/ecosystem-project/project-structure-1/architecture/adrs/ADR_TEMPLATE.md):

1. **Reversibility Cost:** Changing the decision in 6 months would require major codebase refactoring or rewrite (e.g. database choice, framework framework).
2. **Quality of Service Impact:** The decision directly affects one of our SLA commitments (latency, security, uptime constraints).
3. **Module Coupling:** The decision imposes constraints on how different independent components or repositories communicate.
