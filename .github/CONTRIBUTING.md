# Contributing to Fraud Detection System using Ensemble Learning

Thank you for your interest in contributing! Please follow these guidelines.

## Code of Conduct

Be respectful, inclusive, and professional in all interactions.

## How to Contribute

### 1. Fork the Repository
```bash
git clone https://github.com/ABHINAVJINDAL26/Fraud-Detection-System-using-Ensemble-Learning.git
cd Fraud-Detection-System-using-Ensemble-Learning
```

### 2. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
```

### 3. Make Changes
- Follow PEP 8 style guidelines
- Write descriptive commit messages
- Add docstrings to functions and classes
- Test your changes before committing

### 4. Push and Create Pull Request
```bash
git push origin feature/your-feature-name
```

Create a Pull Request with:
- Clear title and description
- Reference to related issues
- Explanation of changes made

## Code Style

### Python Guidelines
- Use `black` for formatting
- Use `flake8` for linting
- Target Python 3.10+
- Write docstrings in NumPy format

### Naming Conventions
- Functions: `lowercase_with_underscores()`
- Classes: `PascalCase`
- Constants: `UPPERCASE_WITH_UNDERSCORES`
- Private methods: `_private_method()`

## Testing

Before submitting:
```bash
# Install dev dependencies
pip install -r requirements.txt pytest pytest-cov

# Run tests
pytest

# Check coverage
pytest --cov=src
```

## Documentation

- Update README.md for user-facing changes
- Add docstrings to new functions
- Include examples in comments for complex logic
- Update CHANGELOG.md with your changes

## Notebook Contributions

If adding/modifying notebooks:
1. Clear all outputs before committing
2. Add descriptive markdown cells
3. Include explanatory comments
4. Test notebook execution

## Pull Request Process

1. Ensure code quality checks pass
2. Update documentation as needed
3. Add yourself to contributors list
4. Wait for review and address feedback
5. Merge after approval

## Reporting Issues

- Use GitHub Issues for bugs
- Provide reproducible examples
- Include Python version and dependency versions
- Describe expected vs actual behavior

## Questions?

Open a discussion or issue. We're here to help!

---

Thank you for contributing!
