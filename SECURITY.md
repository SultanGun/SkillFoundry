# Security Policy

SkillFoundry is a documentation-only collection of Agent Skills. The
skills contain no executable code, installers, or network clients, so the
primary security surface is the correctness and safety of the guidance
itself (for example, server-authority or credential-handling advice).

## Reporting a vulnerability

Please report suspected security-relevant errors privately:

- Preferred: GitHub Private Vulnerability Reporting on this repository
  (Security tab -> "Report a vulnerability"), once the repository is public.
- Do not open a public issue with exploit details, credentials, or
  private data.
- No dedicated security email is published for this project; do not send
  reports to guessed addresses.

Include: affected skill/file, the incorrect or unsafe guidance, a minimal
reproduction or citation, and the impact you believe it has. Maintainers
will acknowledge receipt, investigate statically first, and only claim
runtime fixes after actual verification.

## Scope notes

- Reports about Roblox platform bugs belong to Roblox, not this project.
- Skills never claim production readiness; see README "Evaluation Status"
  and `docs/compatibility.md` for the exact validation limits.
