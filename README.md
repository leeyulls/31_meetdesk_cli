# MeetDesk CLI

Zero-dependency offline Python CLI to parse raw meeting notes (`[ACTION]`, `[DECISION]`, `@Owner`) into structured Markdown or JSON—supporting UTF-8 and Korean CP949/EUC-KR files.

## Quick Start

```bash
python meetdesk_cli.py meeting_notes.txt --format md
python meetdesk_cli.py meeting_notes.txt --format json
```

## Run Tests

```bash
python -m unittest test_cli.py
```

## Full 5-in-1 Windows Desktop Suite (GUI `.exe`)

Need a double-click offline Windows app with **Meeting Minutes Builder, Action Item Tracker (CSV Export), Decision Log, Live Agenda Timeboxer, and Weekly Status Report Rollup** (EN/KR toggle)?

- Gumroad: https://jjht77user.gumroad.com/l/pezdbn

## License

MIT
