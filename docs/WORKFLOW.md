# Zendriix Git Workflow - Detailed Process

## Monthly Release Cycle

### Timeline for 25th Release
```
Day 1-18: Feature Development
├── Developers work on feature branches
├── Features merged to develop after code review
└── Continuous integration testing

Day 18-20: Release Preparation
├── Create release/YYYY-MM branch from develop
├── Final testing and QA
├── Bug fixes (commit to release branch)
└── Update version numbers and documentation

Day 25: Production Deployment
├── Merge release branch to master
├── Tag release (vYYYY.MM)
├── Deploy to production
└── Merge release back to develop

Day 26-30: Post-Release
├── Monitor production
├── Apply hotfixes if needed
└── Continue next month's development
```

## Branch Naming Conventions

- Features: `feature/feature-name`
- Releases: `release/YYYY-MM`
- Hotfixes: `hotfix/bug-description`

## Best Practices

1. Never commit directly to master
2. Always create feature branches from develop
3. Keep commits atomic and descriptive
4. Test thoroughly before merging to develop
5. Release branches only for stabilization
6. Hotfixes only for critical production issues
