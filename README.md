cat > README.md << 'EOF'
# Zendriix Softwares - Git Workflow Architecture

## Problem Statement
Zendriix Softwares requires monthly product releases on the 25th of every month.

## Solution: GitFlow Workflow

### Branch Strategy

**Main Branches:**
- `master` - Production-ready code (releases on 25th of each month)
- `develop` - Integration branch for features

**Supporting Branches:**
- `feature/*` - New features (branched from develop)
- `release/YYYY-MM` - Release preparation (created ~1 week before 25th)
- `hotfix/*` - Emergency production fixes (branched from master)

### Monthly Release Process

1. **Day 1-18**: Development phase
   - Developers create feature branches from `develop`
   - Features are merged back to `develop` after completion

2. **Day 18-20**: Create release branch
   - Branch `release/YYYY-MM` from `develop`
   - Perform final testing, bug fixes, version updates

3. **Day 25**: Production release
   - Merge `release/YYYY-MM` to `master`
   - Tag release as `vYYYY.MM`
   - Merge back to `develop`
   - Deploy to production

4. **Emergency fixes**: Use hotfix branches when needed

### Workflow Commands

#### Starting a new feature:
```bash
git checkout develop
git checkout -b feature/feature-name
# ... work on feature ...
git checkout develop
git merge feature/feature-name
```

#### Creating a release (around 20th):
```bash
git checkout develop
git checkout -b release/2025-01
# ... final testing and fixes ...
```

#### Deploying on 25th:
```bash
git checkout master
git merge release/2025-01
git tag -a v2025.01 -m "Release January 2025"
git checkout develop
git merge release/2025-01
```

#### Emergency hotfix:
```bash
git checkout master
git checkout -b hotfix/critical-bug
# ... fix bug ...
git checkout master
git merge hotfix/critical-bug
git tag -a v2025.01.1 -m "Hotfix"
git checkout develop
git merge hotfix/critical-bug
```
EOF
