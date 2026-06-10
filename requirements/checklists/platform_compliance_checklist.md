# Platform Compliance Checklist
*SWEBOK Chapter 1.6: Technology Constraints*

This checklist validates that the software product is compatible with the target operating systems, runtime platforms, database engines, and browsers.

---

## 1. Operating System & Container Runtime
- [ ] **Docker Compatibility:** The containerized software must build and execute successfully on target base image `node:20-alpine` (for security and minimal footprint).
- [ ] **Cross-Platform Host Support:** Verify deployment runs correctly on:
  - Linux (Ubuntu 22.04 LTS or newer)
  - Windows (via WSL2 / Docker Desktop)
- [ ] **System Call Constraints:** Ensure the code does not rely on OS-specific commands (e.g. windows `cmd.exe` or linux `bash` system shells) unless isolated within utility classes.

---

## 2. Web Browser Compatibility
- [ ] **Modern Browser Engine Target:** Web application features must render correctly and pass regression suites on:
  - Chromium engines (Google Chrome v110+, Microsoft Edge v110+)
  - WebKit engines (Apple Safari v16+)
  - Gecko engines (Mozilla Firefox v110+)
- [ ] **Mobile Web Support:** Validate responsive UI layouts render without broken elements on Safari iOS and Chrome Android.
- [ ] **JavaScript Version:** Frontend code must compile down to ES6 (ECMAScript 2015) compatibility levels for legacy runtime support.

---

## 3. Database & Network Runtimes
- [ ] **PostgreSQL Version:** The application database migrations and SQL queries must compile and pass testing on PostgreSQL v15+.
- [ ] **Connection Pooling Constraints:** Verify database connection pools gracefully release sockets under simulated network disruptions.
- [ ] **Network Protocol Constraints:** The application API must run exclusively over HTTPS and support HTTP/2 protocols.
