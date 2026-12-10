# Git Branch and Merge Workflow

## Branches

- `main`: stable submission branch
- `development`: integration branch
- `feature/student-crud`: CRUD implementation branch

## Commands

```powershell
git init -b main
git config user.name "YOUR REAL NAME"
git config user.email "YOUR REAL EMAIL"
git checkout -b development
git checkout -b feature/student-crud

# Make changes
git add .
git commit -m "feat: implement complete student CRUD application"

git checkout development
git merge --no-ff feature/student-crud -m "merge: integrate student CRUD feature"

git checkout main
git merge --no-ff development -m "merge: promote stable student system"
```

Check result with:

```powershell
git branch --show-current
git branch -a
git log --oneline --decorate --graph --all
```
