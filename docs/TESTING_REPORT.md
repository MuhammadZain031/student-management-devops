# Testing Report

## Automated Test Run

The following command was used:

```powershell
D:\python.exe -m pytest -v
```

Verified result: **8 tests passed** on Python 3.14.6.

## Covered Requirements

- Homepage loads
- Student creation
- Student listing
- Student update
- Student deletion
- Duplicate roll number rejection
- Duplicate email rejection
- Database health endpoint

## Database Isolation

Tests create a temporary SQLite database under pytest's temporary directory. The real application database is not changed.

## CI Verification

After pushing the repository to GitHub, verify the **Python CI** workflow under the Actions tab.
