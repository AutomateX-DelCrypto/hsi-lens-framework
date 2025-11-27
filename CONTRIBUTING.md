# Contributing to HSI-Lens Framework

Thank you for your interest in contributing to the HSI-Lens Framework! This document provides guidelines for contributing to the project.

## Code of Conduct

We are committed to providing a welcoming and inclusive environment for all contributors. Please be respectful and professional in all interactions.

## How to Contribute

### Reporting Issues

- Check existing issues before creating a new one
- Use a clear, descriptive title
- Provide detailed steps to reproduce bugs
- Include system information (OS, Python version, etc.)
- Add relevant labels

### Suggesting Enhancements

- Clearly describe the enhancement and its benefits
- Explain why it aligns with the HSI principles
- Provide examples or mockups if applicable

### Pull Requests

1. **Fork the repository** and create your branch from `main`

2. **Make your changes**
   - Follow the existing code style
   - Add tests for new functionality
   - Update documentation as needed

3. **Test your changes**
   ```bash
   pytest tests/
   ```

4. **Lint your code**
   ```bash
   ruff check hsi_lens/
   black hsi_lens/
   mypy hsi_lens/
   ```

5. **Submit your PR**
   - Link to relevant issues
   - Describe what changes you made and why
   - Include screenshots for UI changes

## Development Setup

### Prerequisites

- Python 3.8+
- pip

### Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/hsi-lens-framework.git
cd hsi-lens-framework

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"

# Install pre-commit hooks
pre-commit install
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=hsi_lens --cov-report=html

# Run specific test file
pytest tests/test_core.py
```

### Code Style

We use:
- **black** for code formatting
- **ruff** for linting
- **mypy** for type checking

Configuration is in `pyproject.toml`.

## Project Structure

```
hsi-lens-framework/
├── hsi_lens/           # Main package
│   ├── core/          # Core framework
│   ├── lead/          # LEAD framework
│   ├── validators/    # HSI validators
│   ├── assessments/   # Assessment system
│   ├── governance/    # Governance tracking
│   ├── cli/           # Command-line interface
│   └── utils/         # Utilities
├── tests/             # Test suite
├── examples/          # Usage examples
└── docs/              # Documentation
```

## Contribution Areas

We welcome contributions in:

- **New Validators**: Additional checks for HSI pillars
- **LEAD Enhancements**: Extended Leadership, Ethics, Strategy, or Design validators
- **Standards Integration**: Support for additional frameworks (EU AI Act, etc.)
- **Documentation**: Guides, tutorials, examples
- **Testing**: Improved test coverage
- **Performance**: Optimization and efficiency improvements
- **Internationalization**: Multi-language support

## HSI Alignment

All contributions should align with HSI principles:

- **Human-First**: Does it prioritize human dignity and agency?
- **Social Good**: Does it benefit communities and prevent harm?
- **Intergenerational**: Does it consider long-term consequences?

## Documentation

- Add docstrings to all public functions and classes
- Use Google-style docstrings
- Update README.md for significant changes
- Add examples for new features

## Release Process

(For maintainers)

1. Update version in `pyproject.toml`
2. Update CHANGELOG.md
3. Create release tag
4. Publish to PyPI

## Questions?

- Open a [GitHub Discussion](https://github.com/AutomateX-DelCrypto/hsi-lens-framework/discussions)
- Check the [Documentation](https://github.com/AutomateX-DelCrypto/hsi-lens-framework/tree/main/docs)

## License

By contributing, you agree that your contributions will be licensed under the Apache 2.0 License.

---

Thank you for contributing to Responsible AI! Together, we build systems that serve humanity for generations.
