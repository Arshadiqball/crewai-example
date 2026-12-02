# CrewAI Example

A CrewAI-style example with two roles. The researcher gathers notes. The writer turns them into a short brief.

People look this up as `crewai example github` when they want source code they can run, read, and change.

## Features

- Researcher output is a list of notes.
- Writer refuses to run with no notes.
- The brief must mention every note.
- Both steps are stored on the crew.

## Quick start

```bash
python crewai_example.py
python test_crewai_example.py
```

## Example

```python
from crewai_example import Crew
print(Crew().run(lambda: ["RAG stores notes"], lambda notes: "Brief: " + notes[0])["brief"])
```

## How it fits together

Crew.run() calls your research function, then your write function. Tests pass plain functions instead of a paid model.

## Limits

The agents are functions you supply. The repo is the handoff, the roles, and the check that the brief covers the notes.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
