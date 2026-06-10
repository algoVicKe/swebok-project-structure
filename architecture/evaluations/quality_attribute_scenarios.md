# Quality Attribute Scenario Specification
*SWEBOK Chapter 4.1: "Goodness" in Architecture (Quality Attribute Scenarios)*

Use this template to specify concrete, measurable scenarios to evaluate how well the system architecture satisfies nonfunctional quality attributes.

---

## Standard QA Scenario Structure

```
                  ┌────────────────────────────────────────┐
                  │          STIMULUS SOURCE               │ (Internal/External actor)
                  └───────────────────┬────────────────────┘
                                      ▼
                  ┌────────────────────────────────────────┐
                  │              STIMULUS                  │ (Trigger condition, e.g. request spikes)
                  └───────────────────┬────────────────────┘
                                      ▼
                  ┌────────────────────────────────────────┐
                  │             ENVIRONMENT                │ (Normal operation, recovery mode, peak load)
                  └───────────────────┬────────────────────┘
                                      ▼
                  ┌────────────────────────────────────────┐
                  │              ARTIFACT                  │ (Component affected, e.g. API router)
                  └───────────────────┬────────────────────┘
                                      ▼
                  ┌────────────────────────────────────────┐
                  │              RESPONSE                  │ (System actions, e.g. throttling, scaling)
                  └───────────────────┬────────────────────┘
                                      ▼
                  ┌────────────────────────────────────────┐
                  │          RESPONSE MEASURE              │ (Quantitative target, e.g. latency bounds)
                  └────────────────────────────────────────┘
```

---

## Example Scenario: Availability Under Load

* **Scenario ID:** `QAS-AVAIL-01`
* **Quality Attribute:** `Availability`
* **Stimulus Source:** External Customer.
* **Stimulus:** Launches a denial-of-service query spike (10,000 requests/sec).
* **Environment:** Normal online operating hours.
* **Artifact:** API Gateway and Web Router Services.
* **Response:** System identifies rate limits, throttles requests exceeding limits with HTTP 429, and prevents database resource exhaustion.
* **Response Measure:** System remains online for legitimate traffic with 0% downtime, and average latency stays $\le 200\text{ ms}$.

---

## Example Scenario: Modifiability Interface Upgrade

* **Scenario ID:** `QAS-MOD-01`
* **Quality Attribute:** `Modifiability`
* **Stimulus Source:** Developer.
* **Stimulus:** Needs to upgrade the external payment provider client wrapper interface.
* **Environment:** Local development testing.
* **Artifact:** Payment API interface modules.
* **Response:** Developer updates only the concrete implementation class; client services depending on the interface remain unchanged.
* **Response Measure:** Changes are isolated to **one file** and verify successfully without rewriting core domain services.
