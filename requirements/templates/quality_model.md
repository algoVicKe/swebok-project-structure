# ISO/IEC 25010 Quality Model Mapping
*SWEBOK Chapter 1.2 & 1.5: Reference quality model for categorization and quality attribute workshops.*

This quality model maps the nonfunctional characteristics of the system to ensure thorough elicitation and validation of Quality of Service (QoS) requirements.

```
                  ┌─────────────────────────────────────┐
                  │      ISO/IEC 25010 QUALITY MODEL     │
                  └──────────────────┬──────────────────┘
     ┌───────────────┬───────────────┼───────────────┬───────────────┐
     ▼               ▼               ▼               ▼               ▼
Functional      Performance     Reliability      Security      Maintainability
Suitability     Efficiency      │               │               │
│               │               ├─ Maturity     ├─ Confid.      ├─ Modularity
├─ Completeness ├─ Time-beh.    ├─ Avail.       ├─ Integrity    ├─ Reusability
├─ Correctness  ├─ Resource     ├─ Fault Tol.   ├─ Non-repud.   ├─ Analyzability
└─ Appropriat.  └─ Capacity     └─ Recover.     └─ Authent.     └─ Testability
```

---

## 1. Quality Characteristics and Codebase Mapping

### 1. Functional Suitability
Degree to which a product provides functions that meet stated and implied needs when used under specified conditions.
* **Functional Completeness:** Covered by testing coverage gates.
* **Functional Correctness:** Validated via unit/integration test runs.

### 2. Performance Efficiency
Performance relative to the amount of resources used under stated conditions.
* **Time Behaviour (Response Time/Latency):** Measured via performance test scripts (`.jmx`).
* **Resource Utilization (CPU/RAM/I/O):** Monitored through profiling tools and container boundaries.
* **Capacity:** Max throughput constraints.

### 3. Reliability
Degree to which a system performs specified functions under specified conditions for a specified period of time.
* **Availability:** Uptime SLA percentages (e.g. 99.9% uptime).
* **Fault Tolerance:** System behavior under failure (handled via redundancy/circuit breakers).
* **Recoverability:** Mean Time to Restore (MTTR) metrics.

### 4. Security
Degree to which a product protects information and data so that persons or other products have the degree of data access appropriate to their types and levels of authorization.
* **Confidentiality:** Handled via encryption algorithms.
* **Integrity:** Audited using hash functions, databases, and logging.
* **Non-repudiation & Authenticity:** Implemented via cryptographic signatures and OAuth2/OIDC.

### 5. Maintainability
Degree of effectiveness and efficiency with which a product can be modified by the intended developers.
* **Modularity & Reusability:** Measured via static code analysis (coupling/cohesion metrics).
* **Testability:** High test coverage and mockability.
* **Analyzability:** Low cyclomatic complexity, clear logging.

---

## 2. QoS Requirement Validation checklist
When specifying a Quality of Service requirement, ensure it answers:
1. **Characteristic:** Which quality attribute does this belong to?
2. **Measurement Scale:** What is the metric (e.g., milliseconds, transactions/sec, percentage)?
3. **Target Value:** What is the acceptable performance?
4. **Failure Threshold:** What is the fail point where the system is considered broken?
