"""Two-role crew: research, then write."""
from __future__ import annotations

class Crew:
    def __init__(self) -> None:
        self.steps: list[dict] = []
    def run(self, research, write) -> dict:
        notes = [str(note).strip() for note in research() if str(note).strip()]
        if not notes:
            raise ValueError("researcher returned no notes")
        brief = str(write(notes)).strip()
        if not brief or any(note not in brief for note in notes):
            raise ValueError("brief must include every note")
        self.steps = [{"role": "researcher", "notes": notes}, {"role": "writer", "brief": brief}]
        return {"notes": notes, "brief": brief}

def main() -> None:
    print(Crew().run(lambda: ["RAG stores notes"], lambda notes: "Brief: " + ", ".join(notes))["brief"])

if __name__ == "__main__":
    main()
