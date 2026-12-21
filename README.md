# Creator IP Toolkit

Small, dependency-free tools for independent musicians and creators in India
to organise the paperwork side of releasing music: split sheets, sample
clearance checklists, and takedown notice drafts.

Built by Samarth Jain, a final-year B.A. LL.B. (Hons.) student at Jindal
Global Law School working in intellectual property, media and music law.

> **Not legal advice.** This project is an organisational and educational
> tool. It does not create a lawyer–client relationship and is not a
> substitute for advice from a qualified advocate on your specific facts.

## What it does

1. **Split sheets** — turn a list of contributors and percentages into a
   clean Markdown split sheet, and refuse to generate one if the splits do
   not add up to exactly 100%.
2. **Sample clearance checklist** — answer a few questions about a sample
   (master vs. composition, recognisability, commercial release) and get a
   checklist of the permissions you likely need to chase before release.
3. **Takedown notice draft** — generate a structured draft notice for an
   unauthorised upload, with the fields platforms usually ask for.

## Quick start

Requires Python 3.10+. No third-party dependencies.

```bash
git clone https://github.com/samarthjain2804-eng/creator-ip-toolkit.git
cd creator-ip-toolkit

# Split sheet
python3 -m creator_ip_toolkit.cli split-sheet \
  --title "Midnight in Powai" \
  --contributor "Asha Rao:50" \
  --contributor "Dev Mehta:30" \
  --contributor "Samarth Jain:20"

# Sample clearance checklist
python3 -m creator_ip_toolkit.cli clearance \
  --uses-master --recognisable --commercial

# Takedown notice draft
python3 -m creator_ip_toolkit.cli takedown \
  --owner "Asha Rao" \
  --work "Midnight in Powai" \
  --url "https://example.com/unauthorised-upload"
```

## Run the tests

```bash
python3 -m unittest discover -s tests -v
```

## Roadmap

- [ ] IPRS / PPL registration checklist for Indian releases
- [ ] Metadata completeness checker (ISRC, credits, featured artists)
- [ ] Sync licensing one-sheet generator
- [ ] Hindi / Hinglish explanations of common contract clauses

## Contributing

Issues and pull requests are welcome — especially corrections from
practising IP lawyers, label/distributor staff, and independent artists who
have actually been through clearance or takedown processes. See
[CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT — see [LICENSE](LICENSE).
