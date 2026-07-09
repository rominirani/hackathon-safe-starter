# 🛡️ Hackathon Safe Starter

> **Stop leaking API keys.** This template project has all the automated security guardrails pre-configured so you can vibe-code safely at hackathons.

## What's Included

| Guardrail | What It Does | When It Runs |
|-----------|-------------|--------------|
| **`.gitignore`** | Prevents `.env`, `*.pem`, `serviceAccountKey.json` from ever being tracked | Always |
| **`.gitleaks.toml`** | Custom rules to catch GCP, Firebase, Gemini, AWS, Stripe, and GitHub secrets | With gitleaks |
| **Pre-commit hook** | Blocks commits containing secrets *before* they hit your local git history | Every `git commit` |
| **GitHub Action** | Scans every push and PR for leaked secrets in CI/CD | Every push/PR |
| **`.env.example`** | Template for all your environment variables (safe to commit) | Reference |

## Quick Start

### 1. Use this template
Click **"Use this template"** on GitHub, or clone it:
```bash
git clone https://github.com/rominirani/hackathon-safe-starter.git my-hackathon-project
cd my-hackathon-project
```

### 2. Install the tools
```bash
# Install gitleaks (secret scanner)
brew install gitleaks        # macOS
# OR: See https://github.com/gitleaks/gitleaks#installing for other OS

# Install pre-commit (hook manager)
pip install pre-commit

# Install the git hooks
pre-commit install
```

### 3. Set up your environment
```bash
# Copy the template
cp .env.example .env

# Edit .env and add your real API keys
# ⚠️  .env is in .gitignore — it will NEVER be committed
```

### 4. Start coding!
The guardrails are active. If you accidentally try to commit a secret, gitleaks will block it:

```
$ git commit -m "add feature"
gitleaks...................................................................Failed
- hook id: gitleaks
- exit code: 1

Finding:     client = genai.Client(api_key="AIzaSy...")
Secret:      AIzaSy...
RuleID:      google-api-key
```

## Try It Yourself — Test the Guardrails

See [`tests/test_secrets/INSTRUCTIONS.md`](tests/test_secrets/INSTRUCTIONS.md) for hands-on exercises.

**Quick test:**
```bash
# Copy a fake secret out of the safe directory
cp tests/test_secrets/fake_gemini_key.py ./leaked.py

# Try to commit it
git add leaked.py
git commit -m "oops"
# 🛡️ BLOCKED by gitleaks!

# Clean up
git rm --cached leaked.py && rm leaked.py
```

## Sample Secure Code

| File | What It Shows |
|------|--------------|
| [`samples/secure_gemini.py`](samples/secure_gemini.py) | ✅ Gemini API with env vars |
| [`samples/secure_firebase.js`](samples/secure_firebase.js) | ✅ Firebase config with Vite env vars |
| [`samples/secure_cloud_storage.py`](samples/secure_cloud_storage.py) | ✅ GCS with Application Default Credentials |
| [`samples/secure_groq.js`](samples/secure_groq.js) | ✅ Groq/OpenAI with env vars |

## Project Structure

```
hackathon-safe-starter/
├── .github/workflows/
│   └── security-scan.yml      ← GitHub Action: scans every push/PR
├── .gitignore                  ← Blocks .env, *.pem, keys from tracking
├── .gitleaks.toml              ← Custom detection rules
├── .pre-commit-config.yaml     ← Pre-commit hook config
├── .env.example                ← Safe template (commit this!)
├── samples/                    ← Secure code examples
│   ├── secure_gemini.py
│   ├── secure_firebase.js
│   ├── secure_cloud_storage.py
│   └── secure_groq.js
├── tests/test_secrets/         ← Fake secrets for testing guardrails
│   ├── INSTRUCTIONS.md
│   ├── fake_aws_key.txt
│   ├── fake_gcp_key.json
│   ├── fake_gemini_key.py
│   ├── fake_github_token.txt
│   └── fake_stripe_key.txt
├── README.md                   ← You are here
└── WALKTHROUGH.md              ← Step-by-step participant guide
```

## The Golden Rules

1. **Never hardcode secrets** — use environment variables
2. **Always have a `.gitignore`** — block `.env` and key files
3. **Install the pre-commit hook** — it's your last line of defense before a push
4. **Copy `.env.example` to `.env`** — fill in your values there
5. **Rotate immediately** if you ever leak a key — assume it's compromised

## Resources

- 📖 Original Blog Post : [The Hackathon Security Guide: How to Vibe-Code Without Burning Down Your Project](https://github.com/rominirani/hackathon-safe-starter)
- 📖 [Hackathon Security Bible](https://github.com/rominirani/hackathon-safe-starter/blob/main/WALKTHROUGH.md) — Full walkthrough guide
- 🔍 [Gitleaks](https://github.com/gitleaks/gitleaks) — Secret scanner
- 🔐 [GitHub Secret Scanning](https://docs.github.com/en/code-security/secret-scanning) — Built-in GitHub protection
- 📊 [GitGuardian State of Secrets Sprawl 2025](https://www.gitguardian.com/state-of-secrets-sprawl-report-2025) — Why this matters

---

> Built with 🔒 for hackathon participants everywhere. Vibe code safely!
