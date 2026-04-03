# ResearchMesh

A Python 3.11+ project with Solace Agent Mesh integration.

## Setup

### Prerequisites

- Python 3.11 or higher (Note: Python 3.13+ may not be compatible with all dependencies yet)

### Installation

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
   - Windows (PowerShell):
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - Windows (CMD):
     ```cmd
     .\venv\Scripts\activate.bat
     ```
   - Linux/macOS:
     ```bash
     source venv/bin/activate
     ```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install development dependencies (optional):
```bash
pip install -r requirements-dev.txt
```

## Usage

Run the main application:
```bash
python -m src.main
```

## Testing

Run tests:
```bash
python -m pytest
```

Run tests with coverage:
```bash
python -m pytest --cov=src
```

## Development

### Code Formatting
```bash
black src tests
```

### Linting
```bash
flake8 src tests
```

### Type Checking
```bash
mypy src
```

## Project Structure

```
ResearchMesh/
├── src/                # Source code
│   ├── __init__.py
│   └── main.py
├── tests/              # Test files
│   ├── __init__.py
│   └── test_main.py
├── .github/            # GitHub configuration
│   └── copilot-instructions.md
├── .gitignore          # Git ignore file
├── requirements.txt    # Production dependencies
├── requirements-dev.txt # Development dependencies
└── README.md           # This file
```

## License

[Add your license here]
