# GitHub Setup & Push Guide

Step-by-step guide to initialize Git and push your Fraud Detection project to GitHub.

## Prerequisites

- Git installed on your machine ([Download Git](https://git-scm.com/downloads))
- GitHub account ([Create Account](https://github.com/signup))
- Cloned/forked repository: [Fraud-Detection-System-using-Ensemble-Learning](https://github.com/ABHINAVJINDAL26/Fraud-Detection-System-using-Ensemble-Learning)

## Step 1: Configure Git (First Time Only)

```bash
# Set your Git identity
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Verify configuration
git config --list
```

## Step 2: Initialize Repository

```bash
# Navigate to project directory
cd "c:\Users\jabhi\Desktop\Fraud Detection System using Ensemble Learning"

# Initialize Git repository
git init

# Check status
git status
```

Expected output: Files shown as untracked (red).

## Step 3: Add Files to Staging Area

```bash
# Add all files
git add .

# Or add specific files
git add README.md src/ notebooks/ requirements.txt

# Verify staged files
git status
```

Expected: Files should appear as staged (green).

## Step 4: Create First Commit

```bash
# Create initial commit
git commit -m "Initial commit: Fraud Detection System with SMOTE and ensemble learning"

# Or with detailed message
git commit -m "Initial commit: Complete fraud detection project

- 5 comprehensive Jupyter notebooks (EDA, SMOTE, training, evaluation, SHAP)
- 5 Python modules for preprocessing, resampling, training, evaluation, and explainability
- Complete documentation and setup guides
- CI/CD pipeline with GitHub Actions"
```

## Step 5: Add Remote Repository

```bash
# Add remote (replace URL with your fork)
git remote add origin https://github.com/ABHINAVJINDAL26/Fraud-Detection-System-using-Ensemble-Learning.git

# Verify remote
git remote -v
```

## Step 6: Push to GitHub

### Option A: HTTPS (Simpler)

```bash
# Push to main branch
git push -u origin main

# First time will prompt for credentials
# Use GitHub Personal Access Token as password
```

**Getting Personal Access Token:**
1. Go to GitHub Settings → Developer settings → Personal access tokens
2. Click "Generate new token"
3. Select scopes: `repo` (full control of repositories)
4. Copy token and use as password

### Option B: SSH (Secure - Recommended)

```bash
# Generate SSH key (if you don't have one)
ssh-keygen -t ed25519 -C "your.email@example.com"

# On Windows, start SSH agent:
Get-Service ssh-agent | Set-Service -StartupType Manual
Start-Service ssh-agent

# Add SSH key
ssh-add ~/.ssh/id_ed25519

# Copy public key to clipboard
cat ~/.ssh/id_ed25519.pub | clip
```

Then add key to GitHub:
1. Go to GitHub Settings → SSH and GPG keys
2. Click "New SSH key"
3. Paste public key
4. Add key

Finally, push with SSH:
```bash
git remote set-url origin git@github.com:ABHINAVJINDAL26/Fraud-Detection-System-using-Ensemble-Learning.git
git push -u origin main
```

## Step 7: Verify Push

Check GitHub repository:
1. Visit https://github.com/ABHINAVJINDAL26/Fraud-Detection-System-using-Ensemble-Learning
2. You should see all files listed
3. Green checkmark on commits (if passing CI/CD)

## Step 8: Create Release (Optional)

```bash
# Create a tag for version
git tag -a v1.0.0 -m "Release version 1.0.0"

# Push tag
git push origin v1.0.0

# Or push all tags
git push origin --tags
```

Then on GitHub:
1. Go to Releases
2. Click "Draft new release"
3. Select tag v1.0.0
4. Add release notes
5. Publish

## Ongoing Workflow

### Make Changes

```bash
# Check status
git status

# Stage changes
git add .

# Commit
git commit -m "Fix: description of changes"

# Push
git push origin main
```

### Create Feature Branch

```bash
# Create branch
git checkout -b feature/your-feature-name

# Make changes, commit, push
git push -u origin feature/your-feature-name

# On GitHub, create Pull Request to merge into main
```

### Pull Latest Changes

```bash
# Fetch updates
git fetch origin

# Merge into current branch
git pull origin main
```

## Troubleshooting

### Issue: "fatal: not a git repository"
```bash
# Reinitialize
git init
git remote add origin https://github.com/ABHINAVJINDAL26/Fraud-Detection-System-using-Ensemble-Learning.git
```

### Issue: Permission denied (publickey)
```bash
# Check SSH connection
ssh -T git@github.com

# If fails, regenerate SSH key and add to GitHub
ssh-keygen -t ed25519 -C "your.email@example.com"
```

### Issue: Rejected (non-fast-forward)
```bash
# Someone pushed before you
git pull origin main
git push origin main
```

### Issue: Wrong branch name
```bash
# Rename branch
git branch -m old-name new-name
git push origin -u new-name
```

## Best Practices

1. **Commit Messages**: Clear, descriptive, present tense
   - Good: "Add SMOTE resampling module"
   - Bad: "fixed stuff"

2. **Commit Frequency**: Small, logical commits
   - Not: One massive commit for entire project
   - Yes: Separate commits per feature/fix

3. **Push Regularly**: Don't let local changes accumulate
   ```bash
   # End of day push
   git push origin main
   ```

4. **Update .gitignore**: Before first commit
   - ✓ Already created
   - Prevents committing large files, secrets, temporary files

5. **Don't Commit**:
   - Large data files (`.csv`, `.xlsx`)
   - Virtual environment folder (`venv/`)
   - IDE settings (`.vscode/`, `.idea/`)
   - Personal credentials (`.env` files)
   - Jupyter notebook checkpoints (`.ipynb_checkpoints/`)

## Useful Git Commands

```bash
# View commit history
git log --oneline

# See changes in working directory
git diff

# Discard local changes
git checkout -- filename

# Undo last commit (keep changes)
git reset --soft HEAD~1

# View remote status
git remote -v

# Create and switch branch
git checkout -b feature-name
git switch feature-name  # Modern syntax
```

## GitHub Features to Enable

1. **Issues**: Enable for bug reports and feature requests
2. **Discussions**: Enable for community conversations
3. **Projects**: Create board for task management
4. **Releases**: Tag versions for milestones
5. **Workflows**: GitHub Actions already configured

## What's Next?

✅ Project files on GitHub
✅ CI/CD pipeline configured
✅ Contribution guidelines set up
✅ Issue templates ready

Now:
1. Share repository URL with collaborators
2. Encourage forking and pull requests
3. Review and merge community contributions
4. Update main branch with improvements

---

For more Git help: [Pro Git Book](https://git-scm.com/book/en/v2)
