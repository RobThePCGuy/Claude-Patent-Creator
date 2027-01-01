# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| 0.2.x   | Yes       |
| < 0.2   | No        |

## Reporting a Vulnerability

**Do not open a public issue for security vulnerabilities.**

Use [GitHub Security Advisories](https://github.com/RobThePCGuy/Claude-Patent-Creator/security/advisories/new) to report vulnerabilities privately.

### Response Timeline

- **Acknowledgment:** Within 48 hours
- **Initial assessment:** Within 1 week
- **Patch (critical):** Within 1 week
- **Patch (high/medium):** Within 2-4 weeks

## Security Architecture

### Local-First Design

- Patent data stays on your machine
- No cloud storage of user data
- API keys stored in environment variables (`.env` excluded via `.gitignore`)
- MCP server runs with user-level permissions only

### External API Communication

Searches send their terms to outside services over HTTPS. [PRIVACY.md](PRIVACY.md) lists each service, what it gets and when it's used. Draft applications aren't uploaded to them, with one exception: if you turn on API-based rule-search expansion, claim text can go to Anthropic or OpenAI when the local claims checker can't run.

### What IS a Security Issue

- API key exposure or leakage
- Command injection via MCP tool inputs
- Path traversal in file operations
- Unauthorized file system access
- Dependency vulnerabilities with known exploits

### What is NOT a Security Issue

- Local index files being readable (they're meant to be)
- GPU memory usage or allocation
- Rate limiting on external APIs
- Search result quality or accuracy

## Best Practices for Users

1. Use a virtual environment to isolate dependencies
2. Keep API keys in `.env` (never commit them)
3. Keep dependencies updated (`pip install --upgrade`)
4. Verify package source before installing
