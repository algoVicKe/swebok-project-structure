# Security Requirements Checklist
*SWEBOK Chapter 1.5: Nonfunctional Requirements (Security Constraints)*

All system components, endpoints, and data storage designs must satisfy the following security checklist before being accepted for deployment.

---

## 1. Authentication & Authorization
- [ ] **Multi-Factor Authentication (MFA):** Mandatory for all administrative and elevated access roles.
- [ ] **Password Strength Policy:** Passwords must be $\ge 12$ characters, incorporating uppercase, lowercase, numbers, and special symbols.
- [ ] **OAuth2/OIDC Conformity:** External identity providers must use verified OAuth2/OIDC patterns.
- [ ] **Least Privilege Access:** API keys, services, and database credentials must operate under the narrowest required permission scope.
- [ ] **Session Expiry:** Inactive user sessions must expire and lock after **15 minutes**.

---

## 2. Cryptography & Data Protection
- [ ] **Encryption in Transit:** All network communication must use HTTPS (TLS 1.3 preferred, TLS 1.2 minimum) with strict cipher suite requirements.
- [ ] **Encryption at Rest:** All sensitive personal data (PII) and credentials must be encrypted using AES-256.
- [ ] **Hashing Credentials:** Passwords must be hashed using a resource-intensive algorithm (e.g. Argon2id or bcrypt) with random salts.
- [ ] **Secret Management:** Plaintext secrets, passwords, or API keys must **never** be hardcoded in files. Use environment variables or a dedicated secret vault.

---

## 3. Input Validation & Defense
- [ ] **Strict Input Validation:** All user inputs (parameters, query strings, request bodies) must be validated against a strict allowlist schema.
- [ ] **SQL Injection Prevention:** All database queries must use prepared statements/parameterized queries or ORMs.
- [ ] **Cross-Site Scripting (XSS) Prevention:** Output encoding must be applied to all inputs rendered back to UI elements.
- [ ] **Rate Limiting:** API endpoints must implement rate limiting (e.g. max 100 requests per minute per IP address) to prevent denial-of-service (DoS) attacks.

---

## 4. Auditing & Logging
- [ ] **Secure Log Buffering:** Logs must not store sensitive data (e.g. plaintext passwords, payment card numbers, PII).
- [ ] **Traceability Tags:** Every log entry must include a unique transaction correlation ID to support system-wide debugging and auditing.
- [ ] **Immutable Audit Trails:** Audit trails for critical actions (e.g., privilege escalation, payment transfers) must be written to read-only logs.
