# DevDash

A real-time terminal developer dashboard built with Textual for monitoring system metrics, git repositories, top processes, network I/O, and system alerts.

## Features

- **System Metrics**: Real-time CPU, RAM, and disk usage with 60-second sparkline graphs
- **Git Repository Scanner**: Recursive directory scanning for git repositories with status monitoring
- **Process Monitoring**: Top processes by CPU and RAM usage with configurable thresholds
- **Network I/O**: Per-interface network traffic monitoring with auto-scaling units
- **Alerts Panel**: Threshold-based alerts with auto-clear functionality
- **Cross-Platform**: Supports Windows and Linux with platform abstraction layer
- **Responsive Layout**: Graceful degradation with priority-based panel visibility
- **Configuration**: YAML-based configuration with environment variable expansion

## Requirements

- Python 3.9+
- Textual 0.40.0+
- psutil 5.9.0+
- PyYAML 6.0+
- GitPython 3.1.0+

## Installation

```bash
# Install from source
pip install -e .

# Install with development dependencies
pip install -e ".[dev]"
```

## Configuration

DevDash looks for configuration in the following locations (in order):
1. `~/.config/devdash/config.yaml`
2. `~/.devdash.yaml`
3. `~/.devdashrc`
4. `/etc/devdash/config.yaml`

A default configuration file will be created on first run. See `src/devdash/config/schema.py` for the configuration schema and default values.

### Configuration Features

- **Environment variable expansion**: Use `$HOME`, `$USER`, etc. in paths
- **Tilde expansion**: Use `~` for home directory
- **Per-panel configuration**: Customize refresh intervals and thresholds
- **Color thresholds**: Configurable green/yellow/red thresholds
- **Keyboard shortcuts**: Customizable key bindings

## Usage

```bash
# Run DevDash
python -m devdash

# Run with specific config file
python -m devdash --config ~/.config/devdash/config.yaml
```

### Keyboard Controls

- `q`: Quit the application
- `p`: Pause/resume updates
- `r`: Force refresh
- `tab`: Cycle panel focus

## Architecture

### Core Infrastructure (E1)

- **Platform Detection**: Cross-platform compatibility layer for Windows/Linux
- **Data Structures**: Bounded memory storage for metrics and alerts
- **Async Task Manager**: Non-blocking polling system with overlap prevention
- **Error Handling**: Graceful degradation and retry logic

### Configuration (E2)

- **YAML Schema**: Comprehensive configuration structure
- **Configuration Loader**: Parsing, validation, and environment expansion
- **Auto-generation**: Default config creation on first run

### Data Collection (T1.2.3)

- **Base Collectors**: Abstract data collector classes
- **Data Validation**: Input validation and sanitization
- **Metrics Aggregation**: Multi-source data aggregation

## Project Structure

```
devdash/
├── src/devdash/
│   ├── __init__.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── application.py      # Main app class
│   │   ├── platform.py         # Platform detection
│   │   ├── data_structures.py  # Metrics/alert storage
│   │   ├── async_tasks.py      # Async task manager
│   │   ├── error_handling.py   # Error tracking
│   │   └── collectors.py       # Base collector classes
│   ├── config/
│   │   ├── __init__.py
│   │   ├── schema.py           # Config schema
│   │   └── loader.py           # Config loading
│   └── collectors/
│       ├── __init__.py
│       ├── system.py           # System metrics
│       ├── process.py          # Process metrics
│       ├── git.py              # Git repos
│       └── network.py          # Network I/O
├── tests/
├── docs/
├── pyproject.toml
├── README.md
└── .gitignore
```

## Development

### Running Tests

```bash
pytest
```

### Code Quality

```bash
# Format code
black src/ tests/

# Sort imports
isort src/ tests/

# Lint
flake8 src/ tests/
pylint src/

# Type checking
mypy src/
```

## Contributing

Contributions are welcome! Please ensure:
- Code follows PEP 8 style guide
- All tests pass
- New features include tests
- Documentation is updated

## License

MIT License - See LICENSE file for details

## Roadmap

### Phase 1: Foundation (Weeks 1-4)
- [x] Project setup and dependencies
- [x] Cross-platform compatibility
- [x] Memory management
- [x] Async task manager
- [x] Error handling
- [x] Data collection pipeline
- [x] Configuration system

### Phase 2: Core Features (Weeks 5-8)
- [ ] TUI Framework (E3)
- [ ] System metrics panel (E4)
- [ ] Git repository panel (E5)
- [ ] Process monitoring panel (E6)
- [ ] Network and alerts panels (E7)

### Phase 3: Polish (Weeks 8-10)
- [ ] User interaction (E8)
- [ ] Testing and documentation (E9)
