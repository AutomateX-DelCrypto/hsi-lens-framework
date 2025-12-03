# Installation Guide

Complete installation instructions for the HSI-Lens Framework.

## Requirements

- Python 3.8 or higher
- pip (Python package installer)

## Standard Installation

### From PyPI (Recommended)

Once published, install via pip:

```bash
pip install hsi-lens
```

### From Source

Clone and install from GitHub:

```bash
# Clone repository
git clone https://github.com/AutomateX-DelCrypto/hsi-lens-framework.git
cd hsi-lens-framework

# Install in standard mode
pip install .
```

### Development Installation

For contributing or development:

```bash
# Clone repository
git clone https://github.com/movequest/hsi-lens-framework.git
cd hsi-lens-framework

# Install in editable mode with dev dependencies
pip install -e ".[dev]"

# Install pre-commit hooks
pre-commit install
```

## Virtual Environment (Recommended)

Using a virtual environment is strongly recommended:

### Using venv

```bash
# Create virtual environment
python -m venv venv

# Activate (Linux/Mac)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install package
pip install hsi-lens
```

### Using conda

```bash
# Create conda environment
conda create -n hsi-lens python=3.10

# Activate environment
conda activate hsi-lens

# Install package
pip install hsi-lens
```

## Optional Dependencies

### Documentation Tools

To build documentation:

```bash
pip install hsi-lens[docs]
```

### Development Tools

For development and testing:

```bash
pip install hsi-lens[dev]
```

## Verification

Verify installation:

```python
import hsi_lens
print(hsi_lens.__version__)
```

Or use the CLI:

```bash
hsi --version
```

## Dependencies

Core dependencies (automatically installed):

- `pydantic>=2.0.0` - Data validation
- `typing-extensions>=4.0.0` - Type hints
- `rich>=13.0.0` - Terminal formatting
- `click>=8.0.0` - CLI framework
- `pyyaml>=6.0` - YAML support
- `jsonschema>=4.0.0` - JSON schema validation

## Troubleshooting

### Python Version

Ensure you're using Python 3.8+:

```bash
python --version
```

### Permission Issues

On Linux/Mac, you may need:

```bash
pip install --user hsi-lens
```

### Package Conflicts

If you encounter conflicts, try:

```bash
pip install --upgrade hsi-lens
```

Or use a clean virtual environment.

### Import Errors

If imports fail, ensure the package is properly installed:

```bash
pip show hsi-lens
```

## Uninstallation

To remove the package:

```bash
pip uninstall hsi-lens
```

## Next Steps

- Follow the [Quick Start Guide](quickstart.md)
- Run the [Examples](../examples/)
- Read the main [README](../README.md)
