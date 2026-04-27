# PROJECT PLAN: Command-Line Habit Tracker

## PROJECT OVERVIEW
**Project Name:** Command-Line Habit Tracker  
**Target Users:** Developers and technical users who live in the terminal  
**Scope:** Simple Python CLI for habit tracking with local JSON persistence  
**Team Structure:** Single team (scope is manageable for 1-2 developers)  

## EPIC BREAKDOWN

### E1: Core Habit Management
**Description:** Basic CRUD operations for habits - add, list, and data persistence  
**Priority:** Must-have  
**Size:** Large (L)  
**Estimated Hours:** 16-20 hours  

#### S1.1: Add New Habits
**Description:** Users can add new habits via command line  
**Acceptance Criteria:** FR-001  
**Size:** Medium (M)  
**Estimated Hours:** 6-8 hours  

- **T1.1.1:** Implement command parsing for 'habits add' command (3 hours)
  - Dependencies: None
  - Parse command line arguments
  - Handle quoted habit names with spaces
  - Validate input format

- **T1.1.2:** Implement habit name validation and deduplication (2 hours)
  - Dependencies: T1.1.1
  - Case-insensitive comparison
  - Handle existing habit warning
  - No length limits on habit names

- **T1.1.3:** Create habit data structure and add to storage (3 hours)
  - Dependencies: T1.1.2, T2.1.1
  - Define habit object structure
  - Add habit to in-memory data
  - Trigger persistence save

#### S1.2: List Habits with Status and Streaks
**Description:** Display all habits with completion status and streak information  
**Acceptance Criteria:** FR-003  
**Size:** Large (L)  
**Estimated Hours:** 10-12 hours  

- **T1.2.1:** Implement streak calculation logic (4 hours)
  - Dependencies: T2.1.1
  - Calculate current consecutive streak
  - Calculate best streak ever
  - Handle streak reset on missed days

- **T1.2.2:** Format habit list output (3 hours)
  - Dependencies: T1.2.1
  - Implement checkbox format [x] / [ ]
  - Display streak information
  - Handle empty habit list case

- **T1.2.3:** Determine today's completion status (3 hours)
  - Dependencies: T3.1.1
  - Check if habit marked done today
  - Use local timezone for day boundaries
  - Handle date comparison logic

### E2: Data Persistence Layer
**Description:** JSON file storage and data management  
**Priority:** Must-have  
**Size:** Medium (M)  
**Estimated Hours:** 12-14 hours  

#### S2.1: JSON File Management
**Description:** Handle reading, writing, and error recovery for ~/.habits.json  
**Acceptance Criteria:** FR-005  
**Size:** Medium (M)  
**Estimated Hours:** 8-10 hours  

- **T2.1.1:** Implement JSON file read/write operations (4 hours)
  - Dependencies: None
  - Create ~/.habits.json path resolution
  - Handle file creation on first run
  - Implement atomic writes to prevent corruption

- **T2.1.2:** Handle corrupted and missing file scenarios (4 hours)
  - Dependencies: T2.1.1
  - Graceful error handling for corrupted JSON
  - Clean error messages without stack traces
  - Fresh start with warning for missing files

#### S2.2: Data Model Design
**Description:** Define internal data structures for habits and completion tracking  
**Acceptance Criteria:** Support all functional requirements  
**Size:** Small (S)  
**Estimated Hours:** 4 hours  

- **T2.2.1:** Design habit and completion data schema (2 hours)
  - Dependencies: None
  - Define habit object structure
  - Define completion tracking format
  - Plan for future extensibility

- **T2.2.2:** Implement data validation and migration (2 hours)
  - Dependencies: T2.2.1
  - Validate loaded data structure
  - Handle schema evolution
  - Data integrity checks

### E3: Habit Completion Tracking
**Description:** Mark habits as done and track completion history  
**Priority:** Must-have  
**Size:** Medium (M)  
**Estimated Hours:** 10-12 hours  

#### S3.1: Mark Habits Done
**Description:** Allow users to mark habits complete for today only  
**Acceptance Criteria:** FR-002, FR-006  
**Size:** Medium (M)  
**Estimated Hours:** 6-8 hours  

- **T3.1.1:** Implement 'habits done' command (3 hours)
  - Dependencies: T1.1.1, T2.1.1
  - Parse habit name from command
  - Validate habit exists
  - Handle idempotent operations

- **T3.1.2:** Today-only completion logic with local timezone (3 hours)
  - Dependencies: T3.1.1
  - Use system local time
  - Enforce today-only restriction
  - Handle midnight rollover correctly

#### S3.2: Weekly Summary Display
**Description:** Show 7-day completion grid for all habits  
**Acceptance Criteria:** FR-004  
**Size:** Small (S)  
**Estimated Hours:** 4-6 hours  

- **T3.2.1:** Generate 7-day completion data (2 hours)
  - Dependencies: T2.1.1, T3.1.2
  - Calculate last 7 days from current date
  - Extract completion status for each day
  - Handle missing data gracefully

- **T3.2.2:** Format weekly summary output (3 hours)
  - Dependencies: T3.2.1
  - Create grid display with ✓ and ✗ symbols
  - Format habit names and day headers
  - Handle terminal width considerations

### E4: CLI Interface and User Experience
**Description:** Command-line interface, help system, and error handling  
**Priority:** Must-have  
**Size:** Small (S)  
**Estimated Hours:** 8-10 hours  

#### S4.1: Command-Line Interface
**Description:** Main CLI entry point and command routing  
**Acceptance Criteria:** All functional requirements  
**Size:** Small (S)  
**Estimated Hours:** 4-5 hours  

- **T4.1.1:** Implement main CLI entry point (2 hours)
  - Dependencies: None
  - Command-line argument parsing
  - Route to appropriate handlers
  - Handle no-subcommand case

- **T4.1.2:** Add help system and error messages (3 hours)
  - Dependencies: T4.1.1
  - Implement --help flag
  - User-friendly error messages
  - List available habits on error

#### S4.2: User Experience Polish
**Description:** Error handling, edge cases, and usability improvements  
**Acceptance Criteria:** NFR-001, NFR-003  
**Size:** Small (S)  
**Estimated Hours:** 4-5 hours  

- **T4.2.1:** Implement comprehensive error handling (2 hours)
  - Dependencies: All core functionality
  - Graceful handling of all error conditions
  - No stack traces in user-facing errors
  - Consistent error message format

- **T4.2.2:** Handle edge cases and empty states (3 hours)
  - Dependencies: T4.2.1
  - Empty habit list messaging
  - First-run experience
  - Invalid input handling

## WORKSTREAM ANALYSIS

### Single Team Approach (Recommended)
**Rationale:** The project scope is manageable for a single team of 1-2 developers. Total estimated effort is 46-56 hours, which represents 6-7 weeks for a single developer or 3-4 weeks for a pair.

**Workstream Dependencies:**
1. **Foundation First:** E2 (Data Persistence) must be completed before other epics
2. **Core Features:** E1 and E3 can be developed in parallel after E2
3. **Polish Last:** E4 depends on completion of core functionality

### Alternative: Two-Team Split (If Needed)
If team scaling is required, natural split would be:

**Team A - Data & Core Logic:**
- E2: Data Persistence Layer
- E1: Core Habit Management (except UI formatting)
- Core business logic and data operations

**Team B - Interface & User Experience:**
- E4: CLI Interface and User Experience
- UI formatting tasks from E1 and E3
- User-facing features and polish

**Integration Points:**
- Shared data model interfaces (T2.2.1)
- Command parsing contracts (T4.1.1)
- Error handling patterns (T4.2.1)

## DEVELOPMENT SEQUENCE

### Phase 1: Foundation (Week 1-2)
- E2: Data Persistence Layer (complete)
- T4.1.1: Basic CLI entry point

### Phase 2: Core Features (Week 2-4)
- E1: Core Habit Management
- E3: Habit Completion Tracking

### Phase 3: Polish & Integration (Week 4-5)
- E4: CLI Interface completion
- Integration testing
- Edge case handling

## RISK MITIGATION

**Technical Risks:**
- JSON corruption handling - Mitigated by atomic writes and comprehensive error handling
- Timezone edge cases - Mitigated by consistent use of local time throughout
- Cross-platform compatibility - Mitigated by using Python standard library only

**Scope Risks:**
- Feature creep from competitive analysis - Mitigated by strict adherence to must-have requirements
- Performance with large datasets - Addressed in open questions, minimal risk for initial scope

## SUCCESS CRITERIA

**Functional Success:**
- All 6 functional requirements (FR-001 to FR-006) implemented and tested
- All acceptance criteria met
- No crashes or stack traces in normal usage

**Non-Functional Success:**
- Commands execute in <200ms for typical datasets
- Graceful handling of all error conditions
- Clean, developer-friendly command-line interface
- Works on Linux/Mac without external dependencies

**Delivery Timeline:** 5-7 weeks for single developer, 3-4 weeks for pair programming