# 🧪 Security Guardrail Test Files

These files contain **fake** secret patterns designed to trigger Gitleaks.
They are used to **demonstrate** that your security guardrails are working.

> ⚠️ These files are allowlisted in `.gitleaks.toml` so they don't block commits
> while inside this `tests/test_secrets/` directory. To trigger the guardrails,
> you must **copy** them out of this directory.

## How to Test

### Test 1: Pre-commit Hook (Local)

```bash
# 1. Copy a test file to the project root
cp tests/test_secrets/fake_gemini_key.py ./leaked_code.py

# 2. Stage it
git add leaked_code.py

# 3. Try to commit — gitleaks will BLOCK it! 🛡️
git commit -m "add some code"

# 4. Clean up
git rm --cached leaked_code.py
rm leaked_code.py
```

### Test 2: CLI Scan

```bash
# Scan a specific file
gitleaks dir ./tests/test_secrets/ --verbose --no-git

# You should see findings for each test file
```

### Test 3: GitHub Actions (Remote)

```bash
# 1. Create a branch
git checkout -b test-leak

# 2. Copy a test file out of the allowlisted directory
cp tests/test_secrets/fake_stripe_key.txt ./config.txt

# 3. Commit and push (pre-commit will block — bypass it for this test)
SKIP=gitleaks git commit -am "testing guardrails"
git push origin test-leak

# 4. Open a PR on GitHub — the Actions workflow will flag it! 🚨

# 5. Clean up
git checkout main
git branch -D test-leak
```
