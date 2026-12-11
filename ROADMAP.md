# Virtual Office - Long-Term Roadmap

Ideas and features to implement post-prototype. Prioritized by impact.

---

## High Priority (Next after MVP stabilizes)

### 1. Learning System (Retro Agent Evolution)
The Retrospective agent should build a persistent knowledge base across ALL projects:
- "Unity projects work best with 2 teams"
- "BA elicitation takes 3 rounds on average before user is satisfied"
- "Dev Agent A produces cleaner code when temperature is 0.3 not 0.4"
Self-improving system that gets better with every project run.

### 2. Agent Performance Scoring
Track which agent prompts produce the best results. If Dev A's code gets rejected by the Reviewer 80% of the time, the system could auto-tune the backstory/goal. A/B testing agent prompts over time.

### 3. Code Execution Sandbox
Agents write code but never run it. Add a sandboxed execution environment (Docker container) where the QA agent can actually run tests and verify the code works. This would be a massive quality upgrade.

### 4. CI/CD Agent (DevOps Specialist)
A specialist agent that:
- Sets up GitHub Actions workflows
- Runs tests after each sprint
- Deploys to staging environments
- Reports build status back to the Master TPM

---

## Medium Priority

### 5. Template Library
After running 10+ projects, the system will have seen common patterns. Build reusable templates:
- "Auth system" template (known epics, stories, estimated hours)
- "REST API" template
- "Unity game loop" template
The Planner references these instead of starting from scratch each time.

### 6. Architecture Decision Records (ADRs)
The Planner and Reviewer make architectural decisions constantly. Capture these as formal ADRs:
- "We chose X because Y, alternatives were Z"
- Running log in docs/adr/ directory
- Invaluable for real projects and handoffs

### 7. Client Demo Agent
After each verification gate, generate a demo script or changelog for non-technical stakeholders:
- "Here's what was built this sprint"
- "Here's how to test it"
- Visual changelog with screenshots if UI is involved

### 8. User Dashboard (Web)
The TUI is the daily driver, but a web dashboard could show:
- Mermaid-rendered UML diagrams from the Doc agent
- Interactive Gantt/PERT charts
- Sprint burndown charts
- Cost tracking over time
- Diff viewer for code changes

---

## Lower Priority (Future vision)

### 9. Multi-Project Support
Manage multiple projects in parallel. Share learnings between them. Allocate agent "capacity" across projects like a real dev shop.

### 10. Voice/Chat Interface
Instead of terminal input for the BA agent, integrate with a chat UI or voice (Whisper API) for more natural requirements conversations.

### 11. Model Auto-Selection
Based on task complexity, automatically choose the right model:
- Haiku for simple tasks (research, doc formatting)
- Sonnet for coding and review
- Opus for architecture decisions and complex planning
The Retro agent learns which model is best for which task type.

### 12. Plugin System for Specialist Agents
Make it easy to add new specialist agents without modifying core code:
- Drop a YAML + Python file into agents/specialist/
- System auto-discovers and makes them available
- Community could share specialist agent configs

### 13. Estimation Calibration
Track estimated vs actual hours over time. Build a calibration model:
- "When the Planner estimates 4 hours, it actually takes 6"
- Auto-adjust estimates in future projects
- Surface this in sprint planning

### 14. Conflict Resolution Protocol
Formal protocol for when two teams produce incompatible code:
- Automated merge conflict detection
- Reviewer-to-reviewer negotiation crew
- Master TPM arbitration as fallback
- Decision recorded as an ADR

### 15. Security Audit Pipeline
After each sprint, the Security specialist agent:
- Scans for OWASP top 10 vulnerabilities
- Checks for hardcoded secrets
- Reviews auth/authz patterns
- Produces a security report that blocks the gate if critical issues found
