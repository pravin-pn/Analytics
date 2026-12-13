[Department](Home.md) / [Teams](Teams.md) / [Weekly sales](Sales.md)

# Delivery and evidence

[Source](https://github.com/pravin-pn/Analytics/tree/main/sales) → posted lines → Monday totals → division review → business acceptance.

Run `python sales/report.py` and `python -B -m unittest discover -s sales` from the repository root. Three checks passed for weekly totals, duplicate IDs and Sunday attribution. No business approval or production deployment is claimed.

| Gate | Target | Exit |
|---|---|---|
| Definition | 15 Jan 2027 | Hub records the credit decision |
| Build | 29 Jan | Both divisions review the prototype |
| Acceptance | 5 Feb | Zero variance and rollback rehearsal |
| Handover | 12 Feb | Support owner accepts monitoring |

Risk: delayed decision compresses testing. The lead escalates after two working days and moves the release if unresolved. Log scope changes on the parent with impact, owner and date.
