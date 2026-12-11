# DevDash Project Plan

## Project Overview
DevDash is a real-time terminal developer dashboard built with Textual that provides live monitoring of system metrics, git repositories, top processes, network I/O, and system alerts. The project will be developed by a single team due to its moderate scope and tight coupling between UI components.

## Team Topology
**Single Development Team (5-7 developers)**
- 1 Tech Lead / Senior Developer
- 2 Backend/Core Developers 
- 2 UI/TUI Developers
- 1 DevOps/Testing Engineer

Rationale: The project has strong coupling between all components through the shared TUI framework and real-time data flow. All panels share common infrastructure (config, async polling, error handling). A single team can work efficiently with clear module ownership.

## Workstreams Identification

### Primary Workstreams (Can work in parallel after E1 completion):
1. **Core Infrastructure & Configuration** (E1, E2)
2. **TUI Framework & Panel Management** (E3)
3. **Data Collection Modules** (E4, E5, E6, E7)
4. **User Interaction & Polish** (E8, E9)

### Dependencies:
- E1 (Core Infrastructure) must complete before all others
- E3 (TUI Framework) must complete before E4-E7 (Data Panels)
- E2 (Configuration) can run parallel with E3
- E4-E7 (Data Panels) can run in parallel once E3 is complete
- E8-E9 (Polish) depend on completion of E3-E7

## Epic Breakdown

### E1: Core Infrastructure & Application Foundation
**Size: L (Large)**
**Duration: 2-3 weeks**
**Team: Backend/Core Developers**

#### S1.1: Project Setup and Dependencies
**Size: S**
**Duration: 3-5 days**

**T1.1.1: Initialize Python project structure**
- Estimate: 4 hours
- Dependencies: None
- Create project directory structure
- Set up pyproject.toml with dependencies (Textual, psutil, PyYAML, gitpython)
- Configure development environment and linting

**T1.1.2: Cross-platform compatibility layer**
- Estimate: 8 hours
- Dependencies: T1.1.1
- Implement platform detection (Windows/Linux)
- Create abstraction layer for system-specific operations
- Test psutil functionality on both platforms

**T1.1.3: Memory management and data structures**
- Estimate: 6 hours
- Dependencies: T1.1.1
- Design in-memory data structures for metrics storage
- Implement bounded memory usage patterns
- Create data retention policies (60-second sparklines, 50 alerts)

#### S1.2: Async Polling Infrastructure
**Size: M**
**Duration: 5-7 days**

**T1.2.1: Async task manager**
- Estimate: 12 hours
- Dependencies: T1.1.2
- Implement async task scheduler with configurable intervals
- Create non-blocking polling system
- Handle task overlap prevention (skip if previous cycle incomplete)

**T1.2.2: Error handling and retry logic**
- Estimate: 8 hours
- Dependencies: T1.2.1
- Implement 30-second retry mechanism for failed panels
- Create graceful degradation for inaccessible resources
- Design error state management

**T1.2.3: Data collection pipeline**
- Estimate: 10 hours
- Dependencies: T1.2.1
- Create base classes for data collectors
- Implement data validation and sanitization
- Build metrics aggregation system

### E2: Configuration Management
**Size: M (Medium)**
**Duration: 1-2 weeks**
**Team: Backend/Core Developers**

#### S2.1: YAML Configuration System
**Size: M**
**Duration: 5-7 days**

**T2.1.1: Configuration file structure**
- Estimate: 6 hours
- Dependencies: T1.1.1
- Design YAML schema for all configuration options
- Create default configuration template
- Implement environment variable expansion ($HOME, ~)

**T2.1.2: Configuration loading and validation**
- Estimate: 8 hours
- Dependencies: T2.1.1
- Implement YAML parsing with PyYAML
- Create configuration validation with fallback defaults
- Handle configuration errors with user notifications

**T2.1.3: Auto-generation and examples**
- Estimate: 4 hours
- Dependencies: T2.1.2
- Generate sample config file on first run
- Add comprehensive comments and examples
- Implement config file location detection

### E3: TUI Framework & Panel Management
**Size: XL (Extra Large)**
**Duration: 3-4 weeks**
**Team: UI/TUI Developers**

#### S3.1: Textual Application Foundation
**Size: L**
**Duration: 1-2 weeks**

**T3.1.1: Main application class and layout**
- Estimate: 12 hours
- Dependencies: T1.1.1, T2.1.2
- Create main Textual App class
- Implement responsive grid layout system
- Handle terminal size detection and validation (80x24 minimum)

**T3.1.2: Panel base class and lifecycle**
- Estimate: 10 hours
- Dependencies: T3.1.1
- Create abstract Panel base class
- Implement panel initialization, update, and cleanup
- Design panel state management (initializing, active, error, paused)

**T3.1.3: Panel focus and navigation**
- Estimate: 8 hours
- Dependencies: T3.1.2
- Implement tab-based panel focus cycling
- Create visual focus indicators (highlighted borders)
- Handle focus state management

#### S3.2: Responsive Layout System
**Size: M**
**Duration: 5-7 days**

**T3.2.1: Graceful degradation logic**
- Estimate: 10 hours
- Dependencies: T3.1.1
- Implement panel hiding priority (System > Processes > Network > Git > Alerts)
- Create dynamic layout recalculation on terminal resize
- Handle panel show/hide transitions

**T3.2.2: Panel proportions and sizing**
- Estimate: 6 hours
- Dependencies: T3.2.1
- Define fixed panel proportions
- Implement responsive sizing calculations
- Create minimum size requirements per panel

#### S3.3: Visual Theme and Styling
**Size: M**
**Duration: 5-7 days**

**T3.3.1: Color scheme and theming**
- Estimate: 8 hours
- Dependencies: T3.1.2
- Implement configurable color thresholds (green <60%, yellow 60-80%, red >80%)
- Create consistent color palette
- Design theme system with Rich styling

**T3.3.2: Panel titles and formatting**
- Estimate: 6 hours
- Dependencies: T3.3.1
- Implement dynamic panel titles with key metrics in brackets
- Create consistent text formatting patterns
- Design status indicators and icons

**T3.3.3: Sparkline graphs and visualizations**
- Estimate: 12 hours
- Dependencies: T3.3.1
- Implement 60-second sparkline graphs using Textual widgets
- Create data point visualization
- Handle graph scaling and updates

### E4: System Metrics Panel
**Size: L (Large)**
**Duration: 2-3 weeks**
**Team: Backend/Core + UI/TUI Developers**

#### S4.1: System Data Collection
**Size: M**
**Duration: 5-7 days**

**T4.1.1: CPU metrics collection**
- Estimate: 8 hours
- Dependencies: T1.2.3, T1.1.2
- Implement CPU usage monitoring with psutil
- Create per-core and overall CPU metrics
- Handle cross-platform CPU data collection

**T4.1.2: Memory metrics collection**
- Estimate: 6 hours
- Dependencies: T4.1.1
- Implement RAM usage monitoring
- Calculate memory percentages and absolute values
- Handle virtual memory statistics

**T4.1.3: Disk usage collection**
- Estimate: 6 hours
- Dependencies: T4.1.1
- Implement disk usage monitoring per mount point
- Calculate disk space percentages
- Handle multiple disk detection

#### S4.2: System Panel UI
**Size: M**
**Duration: 5-7 days**

**T4.2.1: System panel layout**
- Estimate: 8 hours
- Dependencies: T3.1.2, T4.1.3
- Create system panel widget
- Implement metrics display layout
- Add color-coded metric visualization

**T4.2.2: Real-time sparkline integration**
- Estimate: 10 hours
- Dependencies: T3.3.3, T4.2.1
- Integrate sparkline graphs for CPU, RAM, disk
- Implement 60-second data retention
- Handle real-time graph updates

**T4.2.3: System panel title and status**
- Estimate: 4 hours
- Dependencies: T4.2.2
- Implement dynamic title with CPU percentage
- Add last updated timestamp
- Create initialization status display

### E5: Git Repository Panel
**Size: L (Large)**
**Duration: 2-3 weeks**
**Team: Backend/Core + UI/TUI Developers**

#### S5.1: Git Repository Scanner
**Size: L**
**Duration: 1-2 weeks**

**T5.1.1: Repository discovery**
- Estimate: 10 hours
- Dependencies: T1.2.3, T2.1.2
- Implement recursive directory scanning up to 3 levels
- Detect .git folders
- Handle configurable scan depth

**T5.1.2: Git status collection**
- Estimate: 12 hours
- Dependencies: T5.1.1
- Implement git branch detection
- Collect modified/staged/untracked file counts
- Handle ahead/behind remote status

**T5.1.3: Git error handling**
- Estimate: 8 hours
- Dependencies: T5.1.2
- Handle permission denied errors
- Manage corrupted .git folders
- Implement repository accessibility checks

#### S5.2: Git Panel UI
**Size: M**
**Duration: 5-7 days**

**T5.2.1: Repository list display**
- Estimate: 8 hours
- Dependencies: T3.1.2, T5.1.3
- Create git panel widget
- Display repository list with status
- Implement abbreviated status format (3M 2S 1U)

**T5.2.2: Git status visualization**
- Estimate: 6 hours
- Dependencies: T5.2.1
- Add color coding for ahead/behind status
- Implement warning icons for errors
- Create clean/dirty status indicators

**T5.2.3: Git panel title and metrics**
- Estimate: 4 hours
- Dependencies: T5.2.2
- Implement dynamic title with repository count
- Add error repository count
- Create last updated status

### E6: Process Monitoring Panel
**Size: M (Medium)**
**Duration: 1-2 weeks**
**Team: Backend/Core + UI/TUI Developers**

#### S6.1: Process Data Collection
**Size: M**
**Duration: 5-7 days**

**T6.1.1: Process enumeration**
- Estimate: 8 hours
- Dependencies: T1.2.3, T1.1.2
- Implement process listing with psutil
- Collect PID, name, CPU%, RAM% for each process
- Handle cross-platform process access

**T6.1.2: Process filtering and sorting**
- Estimate: 6 hours
- Dependencies: T6.1.1, T2.1.2
- Implement configurable thresholds (>0.1% CPU OR >50MB RAM)
- Create sorting by CPU or RAM usage
- Handle top N process selection (default 10)

#### S6.2: Process Panel UI
**Size: S**
**Duration: 3-5 days**

**T6.2.1: Process list display**
- Estimate: 6 hours
- Dependencies: T3.1.2, T6.1.2
- Create process panel widget
- Display PID, name, CPU%, RAM% in table format
- Implement dynamic process list updates

**T6.2.2: Process panel title and status**
- Estimate: 4 hours
- Dependencies: T6.2.1
- Implement dynamic title with top process info
- Add process count display
- Create last updated timestamp

### E7: Network I/O and Alerts Panels
**Size: M (Medium)**
**Duration: 1-2 weeks**
**Team: Backend/Core + UI/TUI Developers**

#### S7.1: Network I/O Panel
**Size: M**
**Duration: 5-7 days**

**T7.1.1: Network interface monitoring**
- Estimate: 8 hours
- Dependencies: T1.2.3, T1.1.2
- Implement network interface enumeration
- Collect bytes in/out per interface
- Calculate current rates and cumulative totals

**T7.1.2: Network panel UI**
- Estimate: 6 hours
- Dependencies: T3.1.2, T7.1.1
- Create network panel widget
- Implement auto-scaling units (B, KB, MB, GB)
- Add interface filtering support

#### S7.2: Alerts Panel
**Size: S**
**Duration: 3-5 days**

**T7.2.1: Alert system implementation**
- Estimate: 8 hours
- Dependencies: T1.2.3, T2.1.2
- Implement threshold-based alert rules
- Create alert auto-clear functionality
- Maintain last 50 alerts in memory

**T7.2.2: Alerts panel UI**
- Estimate: 4 hours
- Dependencies: T3.1.2, T7.2.1
- Create alerts panel widget
- Display active alerts with timestamps
- Add alert count in panel title

### E8: User Interaction & Controls
**Size: M (Medium)**
**Duration: 1 week**
**Team: UI/TUI Developers**

#### S8.1: Keyboard Controls
**Size: S**
**Duration: 3-5 days**

**T8.1.1: Basic keyboard handlers**
- Estimate: 6 hours
- Dependencies: T3.1.1
- Implement 'q' key for quit
- Add 'r' key for force refresh
- Create 'tab' key for panel focus cycling

**T8.1.2: Pause/resume functionality**
- Estimate: 8 hours
- Dependencies: T8.1.1, T1.2.1
- Implement 'p' key for pause/resume
- Pause visual updates while continuing data collection
- Preserve current data during pause

#### S8.2: Status and Feedback
**Size: S**
**Duration: 2-3 days**

**T8.2.1: Initialization status**
- Estimate: 4 hours
- Dependencies: T3.1.2
- Display "Initializing..." until first data available
- Show loading states per panel
- Handle panel-specific initialization timing

**T8.2.2: Update timestamps**
- Estimate: 4 hours
- Dependencies: T8.2.1
- Implement "last updated Xs ago" footers
- Real-time timestamp updates
- Handle refresh cycle timing display

### E9: Testing, Polish & Documentation
**Size: M (Medium)**
**Duration: 1-2 weeks**
**Team: DevOps/Testing Engineer + All Developers**

#### S9.1: Testing Suite
**Size: M**
**Duration: 5-7 days**

**T9.1.1: Unit tests**
- Estimate: 16 hours
- Dependencies: All core functionality complete
- Create unit tests for data collection modules
- Test configuration loading and validation
- Mock system resources for testing

**T9.1.2: Integration tests**
- Estimate: 12 hours
- Dependencies: T9.1.1
- Test full application startup and shutdown
- Verify cross-platform compatibility
- Test error handling scenarios

#### S9.2: Documentation and Deployment
**Size: S**
**Duration: 3-5 days**

**T9.2.1: User documentation**
- Estimate: 8 hours
- Dependencies: All features complete
- Create README with installation instructions
- Document configuration options
- Add troubleshooting guide

**T9.2.2: Code documentation**
- Estimate: 6 hours
- Dependencies: T9.2.1
- Add docstrings to all public methods
- Create API documentation
- Document architecture decisions

## Timeline Summary

### Phase 1: Foundation (Weeks 1-4)
- E1: Core Infrastructure (Weeks 1-3)
- E2: Configuration Management (Weeks 2-3, parallel with E1)
- E3: TUI Framework (Weeks 3-6)

### Phase 2: Core Features (Weeks 5-8)
- E4: System Metrics Panel (Weeks 5-7)
- E5: Git Repository Panel (Weeks 5-7, parallel with E4)
- E6: Process Panel (Weeks 6-7)
- E7: Network & Alerts (Weeks 7-8)

### Phase 3: Polish (Weeks 8-10)
- E8: User Interaction (Week 8)
- E9: Testing & Documentation (Weeks 9-10)

**Total Estimated Duration: 10 weeks**
**Total Estimated Hours: ~380 hours**

## Risk Mitigation

### High Risk Items:
1. **Textual Framework Learning Curve**: Allocate extra time for TUI developers to learn Textual
2. **Cross-Platform Compatibility**: Early testing on both Windows and Linux
3. **Performance with Multiple Git Repos**: Implement depth limiting and async scanning

### Medium Risk Items:
1. **Memory Management**: Regular testing with extended sessions
2. **Terminal Size Handling**: Thorough testing across different terminal sizes
3. **Git Repository Access**: Robust error handling for various failure scenarios

## Success Criteria
- Application starts within 2 seconds on modern hardware
- All panels refresh within 1-2 seconds under normal load
- Graceful handling of terminal resize and system resource unavailability
- Zero crashes during normal operation
- Configuration changes work correctly after restart
- Cross-platform compatibility verified on Windows and Linux