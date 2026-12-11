# DevDash Requirements Elicitation Transcript

## Session Start: Understanding the Vision

**BA:** Thank you for sharing this detailed project idea for DevDash. I can see you have a comprehensive vision for a real-time terminal dashboard. Before we dive into the technical details, I'd like to understand the bigger picture.

**BA (Open Question 1):** Tell me about the primary problem you're trying to solve. Who are the main users of DevDash, and what gap in their current workflow does this tool fill?

---

## Exploration Phase: Scope & User Context

**BA:** I'm asking this because it helps me understand priority trade-offs. For example, is this primarily for:
- Individual developers monitoring their own machine during development?
- System administrators monitoring multiple servers?
- CI/CD pipeline monitoring?
- Something else entirely?

And what's the current pain point—are they using multiple tools, slow dashboards, or something missing entirely?

---

**BA (Open Question 2):** You mentioned this is a "real-time terminal developer dashboard." What does "real-time" mean to you? Are we talking:
- Sub-second refresh rates?
- Updates every 1-2 seconds?
- Updates every 5-10 seconds?
- Something that adapts based on what's happening?

And in what scenarios would a developer be using DevDash—during active development, in the background while coding, as a monitoring tool during testing/deployment?

---

**BA (Open Question 3):** You've included five panels (System, Git, Processes, Network, Alerts). Walk me through a typical user session. What would a developer look at first? How would they interact with the dashboard over time? Are there workflows where they'd focus on one panel for extended periods, or is it more about glancing at the overall health?

---

## Narrowing Down: Feature Priorities & Constraints

**BA (Closed Question 1):** You mentioned graceful degradation and panel priority (System > Processes > Network > Git > Alerts). If the terminal is exactly 80x24 (minimum size), which panels would you want visible? And is that priority order your final decision, or is it negotiable based on user feedback?

---

**BA (Closed Question 2):** For the Git panel, you specified:
- Recursive scan up to 3 levels deep
- Shows branch, clean/dirty status, ahead/behind remote
- Uses abbreviated counts like "3M 2S 1U" for modifications

Can you clarify what M, S, and U represent? I'm assuming:
- M = Modified files
- S = Staged files
- U = Untracked files

Is that correct? And for the ahead/behind (+3 -2), are you showing commits ahead/behind the remote tracking branch?

---

**BA (Closed Question 3):** For the top processes panel, you said "top 10 default, configurable" and filtered by ">0.1% CPU or >50MB RAM." Does this mean:
- Show any process that meets EITHER threshold (CPU OR RAM)?
- Or should a process meet BOTH thresholds?
- And if there are fewer than 10 processes matching these criteria, do we show fewer, or lower the thresholds dynamically?

---

**BA (Closed Question 4):** The alerts panel stores "last 50 alerts in memory." When you say "display only, no external notifications," do you mean:
- Alerts are purely informational (no email, Slack, webhooks)?
- The user can acknowledge/dismiss alerts manually, or are they auto-cleared only?
- Should there be a way to export alert history, or is in-memory only final?

---

**BA (Closed Question 5):** For the network I/O panel, you mentioned "configurable interface filter." Can you give me an example of what this filter looks like? Is it:
- A whitelist (only show these interfaces)?
- A blacklist (hide these interfaces)?
- A regex pattern?
- Something else?

---

## Configuration & Defaults

**BA (Closed Question 6):** You specified YAML config with commented examples and auto-generation on first run. A few clarifications:
- Where should the config file be created by default? (~/.config/devdash/config.yaml? ~/.devdash.yaml?)
- If the user edits the config, they need to restart the app, correct? (No hot-reload)
- If a config value is invalid, do we use the default, or should we fail loudly and exit?

---

**BA (Closed Question 7):** You mentioned support for $HOME and env vars in paths. Should we also support:
- Tilde expansion (~)?
- Relative paths?
- Any other path features?

---

## Performance & Technical Constraints

**BA (Closed Question 8):** For polling, you said "async non-blocking" and "skip refresh cycle if previous hasn't finished." What's the target refresh rate for each panel? For example:
- System metrics (CPU, RAM, disk): every 1 second?
- Git repos: every 5 seconds?
- Processes: every 2 seconds?
- Network I/O: every 1 second?
- Alerts: real-time as conditions change?

---

**BA (Closed Question 9):** You mentioned "retry failed panels every 30 seconds." Is 30 seconds the right interval, or is that something you'd want configurable?

---

## Error Handling & Edge Cases

**BA (Closed Question 10):** For git repos showing "error state with warning icon if inaccessible," what scenarios make a repo inaccessible?
- Permission denied on the directory?
- Corrupted .git folder?
- Network issues (if it's a network path)?
- Should we attempt to recover, or just mark it as errored?

---

**BA (Closed Question 11):** For network interfaces "that go down," do you mean:
- Physically disconnected (e.g., unplugged ethernet)?
- Interface disabled in OS?
- No traffic for a period of time?
- Something else?

And should we show historical data for downed interfaces, or just mark them as inactive?

---

## Cross-Platform & Terminal Support

**BA (Closed Question 12):** You mentioned Windows and Linux support via psutil. Have you tested this on both platforms? Are there any known limitations (e.g., certain metrics unavailable on Windows)?

---

**BA (Closed Question 13):** For the "minimum terminal 80x24" requirement, how should DevDash behave if launched in a smaller terminal? Should it:
- Show an error and refuse to start?
- Show a degraded view with just critical info?
- Scroll/paginate?

---

## Color & UI Specifics

**BA (Closed Question 14):** You mentioned color thresholds are "all configurable." Should the config allow:
- Custom threshold percentages (e.g., green <50%, yellow 50-75%, red >75%)?
- Custom colors (e.g., use blue instead of yellow)?
- Both?

---

**BA (Closed Question 15):** For panel titles like "System [CPU 45%]," which metric should appear in brackets for each panel?
- System: CPU percentage?
- Processes: Top process name or CPU usage?
- Network: Total bandwidth in/out?
- Git: Number of repos or repos with issues?
- Alerts: Number of active alerts?

---

## Keyboard & Interaction

**BA (Closed Question 16):** You mentioned keyboard controls (q, p, r, tab). Should we also support:
- Arrow keys to scroll within a panel?
- Enter to select/drill into a process or repo?
- Vim-style keys (j/k for navigation)?
- Mouse support?

---

**BA (Closed Question 17):** The "pause/resume" feature (p key)—does this pause:
- Just the visual refresh (data still collected in background)?
- Data collection entirely?
- Both?

---

## Data & Persistence

**BA (Closed Question 18):** You mentioned "data in memory only, no database." Does this mean:
- No persistence between sessions (all data lost on exit)?
- Or should we consider a future feature for logging historical data to disk?

---

**BA (Closed Question 19):** For the "last updated Xs ago" footer per panel, how should this be calculated? Is it:
- Time since the last successful refresh?
- Time since the last attempted refresh (even if it failed)?

---

## Dependencies & Constraints

**BA (Closed Question 20):** You specified only Textual, psutil, PyYAML, and gitpython as dependencies. Are you open to:
- Additional optional dependencies for enhanced features?
- Or is this a hard constraint?

---

## Acceptance Criteria & Success Metrics

**BA (Open Question 4):** How will you know DevDash is successful? What does "done" look like? Are we measuring:
- Performance (startup time, refresh speed)?
- Feature completeness (all panels working)?
- User satisfaction (ease of use)?
- Cross-platform compatibility?

---

**BA (Open Question 5):** Are there any non-functional requirements I should know about?
- Code quality standards?
- Test coverage targets?
- Documentation needs?
- Release/deployment strategy?

---

## Clarification & Mirroring Back

**BA:** Let me mirror back my understanding of DevDash so far:

**Core Vision:**
- A terminal-based developer dashboard built with Textual (TUI framework)
- Real-time monitoring of system health, git repos, processes, and network activity
- Designed for individual developers during development workflows
- Minimal dependencies, cross-platform (Windows/Linux), in-memory data only

**Five Panels (with priority degradation):**
1. **System Metrics:** CPU, RAM, disk usage with 60-second sparkline graphs; color-coded by thresholds
2. **Git Repo Scanner:** Recursive scan (up to 3 levels) of configurable directory; shows branch, clean/dirty status (M/S/U counts), ahead/behind remote
3. **Top Processes:** Top 10 (configurable) by CPU/RAM; filtered by >0.1% CPU or >50MB RAM; sortable; shows PID, name, CPU%, RAM%
4. **Network I/O:** Per-interface bytes in/out; current rate + cumulative; auto-scaling units; configurable interface filter
5. **Alerts Panel:** Simple threshold-based rules; auto-clear on resolution; last 50 in memory; display-only

**Key Features:**
- YAML config with auto-generation on first run; supports $HOME and env vars
- Color thresholds configurable (green <60%, yellow 60-80%, red >80%)
- Panel titles show key metric in brackets (e.g., "System [CPU 45%]")
- Keyboard controls: q (quit), p (pause/resume), r (refresh), tab (cycle focus)
- "Initializing..." message until first data; "last updated Xs ago" footer per panel
- Error handling: git errors show warning icon; network interfaces marked inactive; process warnings; config fallback with banner
- Async non-blocking polling; skip refresh if previous incomplete
- Graceful degradation: hide lower-priority panels if terminal too small
- Minimum 80x24 terminal

**Assumptions I'm Making (Please Confirm/Correct):**
1. Target users are individual developers on their local machines (not server admins)
2. "Real-time" means 1-2 second refresh rates, not sub-second
3. M/S/U in git status = Modified/Staged/Untracked files
4. Process filter is OR logic (CPU OR RAM threshold)
5. Config file location: ~/.config/devdash/config.yaml (or similar)
6. No hot-reload; restart required for config changes
7. 30-second retry interval for failed panels is acceptable
8. Color thresholds are configurable by percentage
9. Keyboard controls are minimal (no mouse, no arrow keys, no vim keys)
10. Data is truly ephemeral (no logging between sessions)

**Open Questions Still Pending:**
1. What's the exact target refresh rate per panel?
2. Which metric should appear in each panel title bracket?
3. Should we support additional keyboard shortcuts beyond q/p/r/tab?
4. What's the exact config file location and naming?
5. How should DevDash behave if launched in a terminal smaller than 80x24?
6. Should failed panels show an error message, or just stay in "Initializing..." state?
7. For git repos, what counts as "inaccessible"? (permissions, corruption, network?)
8. For network interfaces, what counts as "down"? (physically disconnected, disabled, no traffic?)

---

## Next Steps

**BA:** Before we finalize the requirements document, I'd like you to address:

1. **Priority Confirmation:** Are the panel priorities (System > Processes > Network > Git > Alerts) absolutely correct? Would you ever want a user to see Alerts instead of System?

2. **Config Location:** Where should the config file live by default?

3. **Refresh Rates:** What's the target refresh interval for each panel?

4. **Metric in Brackets:** For each panel title, what's the key metric to display?

5. **Small Terminal Behavior:** Should DevDash refuse to start if terminal is <80x24, or degrade gracefully?

6. **Additional Keyboard Controls:** Beyond q/p/r/tab, are there any other shortcuts you'd like?

Once you confirm these, I'll produce a final, comprehensive requirements document.

---

