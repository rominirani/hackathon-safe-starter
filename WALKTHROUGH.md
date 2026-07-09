# 🛡️ Hackathon Safe Starter — Participant Walkthrough

Welcome! This guide walks you through setting up and testing every security guardrail in this template. By the end, you'll have a bulletproof setup that catches leaked secrets **before** they ever reach GitHub.

**Time required:** ~15 minutes

---

## Prerequisites

You should have the following installed:

| Tool | Check | Install |
|------|-------|---------|
| **Git** | `git --version` | [git-scm.com](https://git-scm.com) |
| **Python 3** | `python3 --version` | [python.org](https://python.org) |
| **pip** | `pip --version` | Comes with Python |
| **Homebrew** (macOS) | `brew --version` | [brew.sh](https://brew.sh) |

---

## Step 1: Clone and Set Up

```bash
# Clone the repository
git clone https://github.com/rominirani/hackathon-safe-starter.git
cd hackathon-safe-starter

# Install gitleaks (secret scanner)
brew install gitleaks        # macOS
# For Linux: See https://github.com/gitleaks/gitleaks#installing

# Install pre-commit (hook manager)
pip install pre-commit

# Install the pre-commit hooks
pre-commit install
```

**Verify installation:**
```bash
gitleaks version      # Should show v8.30.1 or later
pre-commit --version  # Should show 4.x
```

---

## Step 2: Set Up Your Environment

```bash
# Copy the template file
cp .env.example .env

# Open .env and add your real API keys
# (Use your favourite editor)
nano .env   # or: code .env
```

**Verify `.gitignore` is working:**
```bash
# Check that .env is being ignored
git status
# You should see "nothing to commit" — .env is invisible to git!

# Double-check with git check-ignore:
git check-ignore -v .env
# Expected output: .gitignore:3:.env    .env
```

✅ **Checkpoint:** Your `.env` file exists but git doesn't know about it. Secrets safe!

---

## Exercise 1: Pre-Commit Hook Blocks a Gemini API Key 🔑

This exercise proves that the pre-commit hook catches hardcoded API keys.

```bash
# 1. Copy the fake Gemini key file to the project root
cp tests/test_secrets/fake_gemini_key.py ./leaked_code.py

# 2. Stage it for commit
git add leaked_code.py

# 3. Try to commit — the hook will BLOCK it!
git commit -m "adding my code"
```

**Expected output:**
```
Detect hardcoded secrets.................................................Failed
- hook id: gitleaks
- exit code: 1

Finding:     ...nai.Client(api_key="REDACTED")
Secret:      REDACTED
RuleID:      google-api-key
```

🎉 **The commit was blocked!** The secret never entered your git history.

**Clean up:**
```bash
git reset HEAD leaked_code.py
rm leaked_code.py
```

---

## Exercise 2: Pre-Commit Hook Blocks an AWS Key 🔐

```bash
# 1. Copy the fake AWS key
cp tests/test_secrets/fake_aws_key.txt ./config.txt

# 2. Stage and try to commit
git add config.txt
git commit -m "add config"
```

**Expected output:**
```
Finding:     AWS_ACCESS_KEY_ID=REDACTED
Secret:      REDACTED
RuleID:      aws-access-key-custom
```

**Clean up:**
```bash
git reset HEAD config.txt
rm config.txt
```

---

## Exercise 3: Pre-Commit Hook Blocks a GCP Service Account Key 📄

```bash
# 1. Copy the fake GCP key
cp tests/test_secrets/fake_gcp_key.json ./service-account.json

# 2. Stage and try to commit
git add service-account.json
git commit -m "add service account"
```

**Expected output:**
```
Finding:     "private_key": "-----BEGIN RSA PRIVATE KEY-----..."
RuleID:      private-key

Finding:     "private_key": "-----BEGIN RSA PRIVATE KEY-----..."
RuleID:      gcp-service-account-private-key
```

**Clean up:**
```bash
git reset HEAD service-account.json
rm service-account.json
```

---

## Exercise 4: Run Gitleaks CLI Scan 🔍

You can also run gitleaks manually at any time to scan your project:

```bash
# Scan the entire project directory
gitleaks dir . --verbose

# If you get findings, they'll show the file, line number, and rule that matched
```

The `tests/test_secrets/` directory is allowlisted in `.gitleaks.toml`, so those won't trigger. But any secrets in other directories will be caught.

---

## Exercise 5: Test the `.gitignore` 🚫

```bash
# Create files that SHOULD be ignored
echo "SECRET=super_secret" > .env.local
touch serviceAccountKey.json
touch my-key.pem
mkdir -p node_modules && touch node_modules/test.js

# Check that git ignores ALL of them
git status
# Expected: "nothing to commit, working tree clean"

# Verify each file individually
git check-ignore -v .env.local serviceAccountKey.json my-key.pem node_modules/test.js
# All should show which .gitignore rule is blocking them

# Clean up
rm -f .env.local serviceAccountKey.json my-key.pem
rm -rf node_modules
```

---

## Exercise 6: GitHub Actions (After Pushing to GitHub) 🚀

Once you push this project to GitHub, the **GitHub Action** will automatically scan every push and pull request.

### See it in action:

1. Push your repo to GitHub:
   ```bash
   # Create a new repo on GitHub (if you haven't already)
   gh repo create my-hackathon-project --public --source=. --remote=origin
   git push -u origin main
   ```

2. Go to your repository on GitHub → **Actions** tab
3. You should see the **"Security Scan — Gitleaks"** workflow
4. It should pass with a ✅ (no secrets in the committed code)

### Test that it catches secrets on a PR:

1. Create a branch:
   ```bash
   git checkout -b test-leak
   ```

2. Copy a fake secret and force-commit it:
   ```bash
   cp tests/test_secrets/fake_stripe_key.txt ./leaked_config.txt
   git add leaked_config.txt
   SKIP=gitleaks git commit -m "testing CI guardrails"
   git push origin test-leak
   ```

3. Open a Pull Request on GitHub
4. Watch the **Gitleaks** check fail with the finding! 🛡️

5. Clean up:
   ```bash
   git checkout main
   git branch -D test-leak
   git push origin --delete test-leak
   ```

---

## Exercise 7: Enable GitHub Secret Scanning & Push Protection 🔒

GitHub has built-in secret scanning that works alongside Gitleaks:

1. Go to your repo on GitHub
2. Click **Settings** → **Code security** (in the sidebar)
3. Under **Secret scanning**, enable:
   - ✅ **Secret scanning** — Detects 500+ secret types in your code
   - ✅ **Push protection** — Blocks pushes containing secrets at the GitHub level

> **Note:** Secret scanning is **free and enabled by default** on public repositories. For private repos, you may need GitHub Advanced Security.

---

## Summary: Your Security Layers

```
You write code
    ↓
📝 .gitignore blocks .env, *.pem, *.key files from being tracked
    ↓
🔍 git add + git commit
    ↓
🛡️ Pre-commit hook (gitleaks) scans staged files → BLOCKS if secret found
    ↓
📤 git push
    ↓
🔒 GitHub Push Protection → BLOCKS if known secret pattern detected
    ↓
🤖 GitHub Action (gitleaks) scans full history → FAILS the check
    ↓
✅ Clean code reaches your repository
```

---

## Troubleshooting

### "The pre-commit hook didn't run"
```bash
# Make sure hooks are installed
pre-commit install

# Run manually to verify
pre-commit run --all-files
```

### "I need to bypass the hook for a legitimate reason"
```bash
# Skip for ONE commit (use sparingly!)
SKIP=gitleaks git commit -m "message"
```

### "I accidentally committed a secret!"
1. **Rotate the key immediately** — don't clean up first, assume it's compromised
2. See the emergency response section in the [Hackathon Security Bible](https://github.com/rominirani/hackathon-safe-starter)

---

## What's Next?

Now that your guardrails are set up, start building! Use the sample code in `samples/` as a reference for secure patterns:

- **Gemini API** → `samples/secure_gemini.py`
- **Firebase** → `samples/secure_firebase.js`
- **Google Cloud Storage** → `samples/secure_cloud_storage.py`
- **Groq / OpenAI** → `samples/secure_groq.js`

Remember: **Vibe code all you want — just don't leave the front door open.** 🔒
