# GitHub Configuration Files

This directory contains GitHub-specific configuration and automation files.

## Contents

### `workflows/`
**Automated testing and CI/CD pipeline**

- **ci.yml** - Continuous Integration workflow
  - Runs on: Push to main/develop, Pull requests
  - Tests: Python 3.10, 3.11, 3.12 compatibility
  - Checks: Code linting (flake8), formatting (black)
  - Reporting: Code coverage to Codecov

### `CONTRIBUTING.md`
**Guidelines for contributing to the project**

Covers:
- Code style and naming conventions
- How to fork and create pull requests
- Testing requirements
- Documentation standards
- Commit message best practices

### `ISSUE_TEMPLATE/`
**Templates for GitHub issues**

- **bug_report.md** - Template for reporting bugs
- **feature_request.md** - Template for suggesting features

Helps maintainers and contributors:
- Provide consistent information
- Faster issue resolution
- Better prioritization

## How GitHub Uses These Files

### Workflows
- **Triggered**: Every push and pull request
- **Execute**: Automated tests and checks
- **Report**: Pass/fail status on PR

### Contributing
- **Shown**: When user clicks "New Issue"
- **Guides**: Contributor workflow and standards
- **Enforces**: Code quality before merge

### Issue Templates
- **Offered**: When creating new issue
- **Enforces**: Structured information gathering
- **Reduces**: Incomplete or unclear issues

## How to Use

### As a User
- Follow [CONTRIBUTING.md](CONTRIBUTING.md) when submitting PRs
- Use issue templates when reporting bugs or requesting features
- Wait for CI pipeline (green checkmark) before merge

### As a Maintainer
- Monitor workflow runs in Actions tab
- Review CI results on pull requests
- Enforce contributing guidelines
- Manage issues using templates

## Customization

### Adding More Workflows
```bash
# Create new workflow file
touch workflows/tests.yml
echo "name: Tests" > workflows/tests.yml
# Add workflow configuration in YAML
```

### Updating Contributing Guidelines
Edit [CONTRIBUTING.md](CONTRIBUTING.md)

### Modifying Issue Templates
Edit files in `ISSUE_TEMPLATE/`

## References

- [GitHub Actions Documentation](https://docs.github.com/actions)
- [Issue Templates Guide](https://docs.github.com/communities/using-templates-to-encourage-useful-issues-and-pull-requests)
- [Workflow Configuration](https://docs.github.com/actions/using-workflows/workflow-syntax-for-github-actions)

---

For general project documentation, see top-level [README.md](../README.md)
