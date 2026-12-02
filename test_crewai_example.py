import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import crewai_example as m
class T(unittest.TestCase):
    def test_handoff(self):
        out = m.Crew().run(lambda: ["RAG stores notes"], lambda notes: "Brief: " + notes[0])
        self.assertIn("RAG stores notes", out["brief"])
    def test_empty_research(self):
        with self.assertRaises(ValueError):
            m.Crew().run(lambda: [" "], lambda notes: "x")
    def test_brief_must_cover(self):
        with self.assertRaises(ValueError):
            m.Crew().run(lambda: ["RAG stores notes"], lambda notes: "Nothing useful")
