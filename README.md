# OTX RSS Feed Generator

## Overview

This project is intended to generate an RSS feed from my public AlienVault OTX pulses.

The goal is to automatically publish newly created pulses and updates to existing pulses so they can be displayed on my website using RSS Dog or other RSS consumers.

## Desired Workflow

```text
AlienVault OTX
        ↓
GitHub Action
        ↓
Generate feed.xml
        ↓
GitHub Repository / Pages
        ↓
RSS Dog
        ↓
TechniGRL Website
```

## Project Goals

### New Pulse Detection

When a new pulse is created in OTX:

- Detect the new pulse
- Add it to the RSS feed
- Include metadata such as:
  - Pulse Name
  - Description
  - Publish Date
  - OTX URL
  - IOC Count

### Existing Pulse Updates

When an existing pulse is modified:

- Detect the updated pulse
- Update the RSS feed entry
- Update Last Modified timestamp
- Update IOC Count if additional indicators are added

This allows website visitors to see both new and updated threat intelligence.

---

## Current Repository Structure

```text
README.md
.gitignore
generate_rss.py
.github/
└── workflows/
    └── generate-rss.yml
```

Future files:

```text
feed.xml
pulse_cache.json
requirements.txt
```

---

## Security

### API Key Protection

The OTX API key is NOT stored in the repository.

The API key is stored as a GitHub Repository Secret:

```text
OTX_API_KEY
```

Previous testing confirmed:

- No API keys are committed to GitHub.
- No secrets are stored in source code.
- Repository secrets are used for authentication.

---

## Completed Tasks

### Repository Setup

- [x] GitHub repository created
- [x] Repository initially set to Private
- [x] .gitignore created
- [x] Initial Python script created
- [x] GitHub Actions workflow created

### Security Setup

- [x] Removed API key from config.json
- [x] Deleted config.json from repository
- [x] Created OTX_API_KEY repository secret
- [x] Verified email addresses are validated
- [x] Repository made Public for testing

### GitHub Actions Testing

- [x] Created Generate RSS Feed workflow
- [x] Created Hello World workflow
- [x] Verified workflows are recognized by GitHub
- [x] Verified Actions are enabled
- [x] Verified GitHub Pro plan includes Actions minutes

---

## Current Issue

GitHub Actions workflows remain queued indefinitely.

Observed behavior:

```text
Waiting for a runner to pick up this job...
```

This occurs for:

- Generate RSS Feed workflow
- Hello World workflow
- Multiple repositories

This indicates the issue is likely unrelated to:

- RSS generation code
- OTX API key
- Workflow YAML syntax
- Repository visibility

Further investigation is required to determine why GitHub-hosted runners are not starting.

---

## Next Steps

### GitHub Actions

- [ ] Determine why runners are not being assigned
- [ ] Successfully execute Hello World workflow
- [ ] Successfully execute RSS workflow

### OTX Integration

- [ ] Install OTX Python library or API integration
- [ ] Authenticate using GitHub Secret
- [ ] Retrieve public pulses
- [ ] Retrieve pulse metadata
- [ ] Retrieve pulse modification timestamps
- [ ] Retrieve IOC counts

### RSS Generation

- [ ] Generate valid RSS XML
- [ ] Create feed.xml
- [ ] Track pulse updates
- [ ] Track new pulse creation
- [ ] Publish RSS feed

### Website Integration

- [ ] Connect RSS Dog to feed.xml
- [ ] Generate website embed code
- [ ] Publish feed to TechniGRL website
- [ ] Validate automatic updates

---

## Long-Term Enhancements

Potential future features:

- Pulse categorization
- Threat actor tagging
- IOC trend statistics
- ATT&CK technique mappings
- Recent IOC additions section
- Threat intelligence dashboard
- Automatic website update notifications



