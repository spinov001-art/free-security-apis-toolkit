# Free Security APIs Toolkit

5 free security APIs in one Python toolkit. No paid subscriptions needed.

## APIs Included

| API | What It Does | Auth Required |
|-----|-------------|--------------|
| HIBP Passwords | Check breached passwords | No |
| RDAP/WHOIS | Domain age & registration | No |
| PyPI Scanner | Python supply chain risks | No |
| VirusTotal | URL/file malware scan | Free API key |
| Shodan | Exposed device search | Free API key |

## Quick Start

```bash
pip install requests
python toolkit.py
```

## Output

```
=== Free Security APIs Toolkit ===

1. Password Breach Check (HIBP):
   password123: PWNED 247,516x
   xK9#mL2&pQ: Safe

2. Domain Age Check (RDAP):
   google.com: registered 1997-09-15, 10418 days old

3. PyPI Supply Chain Check:
   requests: LOW
   flask: LOW
```

## Tutorials

- [5 Free Security APIs](https://dev.to/0012303/5-free-security-apis-every-developer-should-know-with-python-code-4713)
- [VirusTotal API](https://dev.to/0012303/virustotal-has-a-free-api-scan-files-and-urls-for-malware-programmatically-1a3i)
- [Shodan API](https://dev.to/0012303/shodan-has-a-free-api-discover-internet-connected-devices-programmatically-40jp)
- [HIBP API](https://dev.to/0012303/have-i-been-pwned-has-a-free-api-check-if-any-email-was-in-a-data-breach-4ce9)
- [WHOIS/RDAP API](https://dev.to/0012303/theres-a-free-whois-api-look-up-any-domains-registration-data-programmatically-3mg2)


## Related Projects

- [Python Supply Chain Scanner](https://github.com/spinov001-art/python-supply-chain-scanner) — Audit npm packages for security risks
- [Awesome Web Scraping 2026](https://github.com/spinov001-art/awesome-web-scraping-2026) — Curated list of scraping tools and APIs
- [Free APIs You Didn't Know About](https://github.com/spinov001-art/free-apis-you-didnt-know-about) — 200+ free APIs by category
- [npm Health Check](https://github.com/spinov001-art/npm-health-check) — Audit npm packages for health and security
- [GitHub Portfolio Analyzer](https://github.com/spinov001-art/github-portfolio-analyzer) — Analyze developer profiles via API

> **Hire me:** [spinov001-art.github.io](https://spinov001-art.github.io) | Spinov001@gmail.com

## Author

[Alex Spinov](https://dev.to/0012303) | Spinov001@gmail.com

## License

MIT
