# Security Policy

## Supported versions

| Version | Supported |
|---|---|
| 1.x | Yes |
| Earlier | No |

## Reporting a vulnerability

Please do not open a public issue for a suspected vulnerability.

For a public GitHub repository, use **Security → Report a vulnerability** to submit a private report to the maintainers. Include:

- affected version and files;
- realistic impact;
- reproduction or proof of concept;
- required permissions and environment;
- suggested mitigation when known.

## Scope

Security concerns include:

- instructions that can cause unsafe, destructive, or hidden agent actions;
- path traversal or unintended overwrite in installer or packaging scripts;
- command injection;
- secret or personal-data exposure;
- misleading permission or verification claims;
- compromised distribution artifacts.

## Response targets

The maintainers aim to acknowledge a complete report within seven days and provide a status update within fourteen days. These are targets, not guarantees.

## Responsible disclosure

Allow reasonable time for investigation and a coordinated fix before public disclosure. Do not include real secrets or third-party personal data in reports.
