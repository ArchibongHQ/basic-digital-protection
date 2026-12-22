# Basic Digital Protection

Basic Digital Protection is a plain language guide and checklist to help a beginner with a phone and email protect their accounts, devices, money, and identity from common digital attacks, with a visual for every concept and a step by step fix for every risk.

![A simple picture of the main attackers, what they want, and how they get in](assets/threat-model.svg)

Most digital harm does not start with a genius hacker. It starts with a reused password, a convincing fake message, a lost phone with no lock, or a code read out to a stranger. This guide fixes those doors first, in plain words, in priority order. You do not need to buy anything to start. You do not need to be technical. If a step needs money, a certain country, or a certain provider, the guide says so before you begin.

## Who this is for

This guide is for a person who uses a phone, email, messaging apps, and online banking, and who wants a calm, ordered way to protect them. It works in any country, on any phone or computer, and on a small budget. Advanced notes are marked clearly, so a beginner can skip them and still finish.

## Start here

1. Do the [60 minute safety reset](guide/01-start-here.md). It covers the highest value fixes first.
2. Print or save the [one page checklist](guide/printable-checklist.md) and keep it near your computer.
3. Run the read only checker to see what your own computer can tell you:

```bash
python3 tools/check.py
```

The checker only reads and prints. It makes no network calls, collects no passwords or codes, and sends no data anywhere. It also tells you plainly what it cannot check.

## What is inside

| Chapter | What it protects |
| --- | --- |
| [Start here](guide/01-start-here.md) | The 60 minute reset, in priority order |
| [Threat model](guide/02-threat-model.md) | Who attacks, what they want, and how they get in |
| [Accounts and identity](guide/03-accounts-and-identity.md) | Email, password manager, passkeys, recovery, SIM swap |
| [Devices](guide/04-devices.md) | Updates, lock screen, disk encryption, backups, lost devices |
| [Money](guide/05-money.md) | Banking alerts, virtual cards, address privacy, fraud steps |
| [Messages and social](guide/06-messages-and-social.md) | Private messaging, phishing, browser, search, VPN, DNS |
| [AI age risks](guide/07-ai-age-risks.md) | Voice cloning, fake video, AI phishing, family code words |
| [Home and family](guide/08-home-and-family.md) | Router, Wi-Fi, smart devices, children, older relatives |
| [Work](guide/09-work.md) | Keeping work and personal life separate and safe |
| [First hour playbook](guide/10-first-hour-playbook.md) | What to do first when something goes wrong |
| [Checklists](guide/11-checklists.md) | Daily habits, monthly check, yearly review |
| [Sources](guide/sources.md) | Where the advice comes from, with dates checked |

Every concept has an original visual in [assets](assets/README.md), with alt text and a caption. The guide still works with images turned off, because each visual also has a short text version beside it.

## Picture first website

The [website](website/index.html) is a picture first version of this guide, with more graphics and less text on the home surface. Short cards and original visuals lead, and the full chapter depth stays one tap away. Read it live at [basic-digital-protection.pages.dev](https://basic-digital-protection.pages.dev/). The website source lives in this repository, so the repository stays the source of truth. Corrections land in this repository first, and the live site is then redeployed from the merged source. Open `website/index.html` in a browser to read it locally. It asks for nothing: no account, no sign up, no tracking, and no forms collecting personal details.

## The checklist skill

The [skill](skill/basic-digital-protection/SKILL.md) walks a user through the checklist one step at a time with a coding agent. It confirms before any change, and it never asks for passwords or codes.

## Honest limits

- This guide lowers risk. It cannot make any person or device impossible to attack.
- Some steps depend on your country, bank, phone provider, or employer. The guide names those cases.
- Security advice ages. The sources note carries the date each source was checked, and the guide is reviewed at least once a year. See the yearly review note in [sources](guide/sources.md).
- The checker script can only see a few local settings. It cannot judge your passwords, your account settings, or whether a message is a scam.

## Download

The [latest release](https://github.com/ArchibongHQ/basic-digital-protection/releases) carries a downloadable zip pack with the full guide, visuals, skill, and checker script, for offline reading.

## Contributing

Corrections are welcome, especially where a step differs by country or provider. See [CONTRIBUTING.md](CONTRIBUTING.md). Please keep language plain, cite a current source for security claims, and never include real passwords, codes, or private details in an issue.

## Licence

MIT. See [LICENSE](LICENSE).

Maintainer: Peter Archibong (ArchibongHQ).
