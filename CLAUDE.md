# CLAUDE.md

This file provides guidance for AI assistants (e.g., Claude) working in this repository.

---

## Repository Overview

- **Repository:** `algebrasro-cyber/Test`
- **Status:** Newly initialized — no source code committed yet.
- **Purpose:** (To be defined as the project grows.)

> Update this section when the project purpose, language, and framework are established.

---

## Project Structure

```
(No files yet — structure will be documented here as the project develops.)
```

Typical structure conventions to follow when adding files:

```
/
├── src/           # Primary source code
├── tests/         # Test files, mirroring src/ structure
├── docs/          # Documentation
├── scripts/       # Build, deployment, or utility scripts
├── .github/       # GitHub Actions workflows and templates
├── CLAUDE.md      # This file — AI assistant guidance
└── README.md      # Project overview for humans
```

---

## Development Workflow

### Branching Convention

- Feature branches: `feature/<short-description>`
- Bug fixes: `fix/<short-description>`
- AI-assisted work: `claude/<task-description-sessionId>` (auto-generated)
- **Never push directly to `main` or `master`.**

### Commit Message Style

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <short summary>

[optional body]

[optional footer]
```

Common types: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `ci`

Examples:
```
feat(auth): add JWT token validation
fix(api): handle null response from upstream
docs: update CLAUDE.md with project structure
```

### Pull Requests

- Open a PR for every change, even small ones.
- Keep PRs focused — one logical change per PR.
- Add a clear description of what changed and why.
- Link related issues where applicable.

---

## Build & Run

> Fill in these sections once a language/framework is chosen.

### Prerequisites

```
(e.g., Node.js >= 20, Python >= 3.11, Go >= 1.22, etc.)
```

### Install Dependencies

```sh
# Example — replace with actual commands
npm install
# or
pip install -r requirements.txt
```

### Run Locally

```sh
# Example
npm run dev
# or
python main.py
```

### Build for Production

```sh
# Example
npm run build
```

---

## Testing

> Document test framework and conventions here once established.

### Running Tests

```sh
# Example
npm test
# or
pytest
# or
go test ./...
```

### Conventions

- Tests should live alongside source files or in a parallel `tests/` directory.
- Every new feature should include at least one test.
- Every bug fix should include a regression test.
- Aim for meaningful coverage, not 100% line coverage.

---

## Code Style & Linting

> Add linter/formatter details here once tooling is configured.

- Keep code readable and self-documenting.
- Prefer small, focused functions over large monolithic ones.
- Avoid unnecessary abstractions — solve the current problem, not hypothetical ones.
- Do not add comments that restate what the code already says clearly.

---

## AI Assistant Guidelines

### What You Should Do

- Read existing code before suggesting modifications.
- Keep changes minimal and focused on what was asked.
- Write tests for any new logic you introduce.
- Follow the commit message convention above.
- Always push to the designated `claude/` branch for this session.

### What You Should Avoid

- Do not push to `main`/`master` without explicit instruction.
- Do not add unnecessary boilerplate, error handling, or abstractions.
- Do not refactor code outside the scope of the requested change.
- Do not add documentation files unless explicitly requested.
- Do not introduce dependencies without discussion.

### Git Operations

```sh
# Push to your branch
git push -u origin claude/<task-description-sessionId>

# Never force-push to shared branches
# Never skip hooks (--no-verify) unless explicitly asked
```

---

## Configuration Files

> List key configuration files and their purpose here as they are added.

| File | Purpose |
|------|---------|
| `CLAUDE.md` | AI assistant guidance (this file) |
| `README.md` | Human-facing project overview (to be created) |

---

## Environment Variables

> Document required environment variables here.

| Variable | Description | Required |
|----------|-------------|----------|
| _(none yet)_ | | |

Create a `.env` file locally (never commit it) based on a `.env.example` template (which should be committed).

---

## Notes for Future Updates

When the project gains code, update this file to reflect:

1. The actual tech stack and framework.
2. Real build and test commands.
3. Linting/formatting tools and how to run them.
4. CI/CD pipeline description.
5. Architecture decisions and key design patterns used.
6. Any domain-specific conventions or gotchas.

---

*Last updated: 2026-03-04 — Repository initialized, no source code yet.*
