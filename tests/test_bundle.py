"""Dependency and policy checks. No shell commands or package downloads."""

from pathlib import Path
import re
import unittest

SKILLS = Path(__file__).resolve().parents[1] / "skills"


def dependencies():
    graph = {}
    for file in sorted(SKILLS.glob("*/SKILL.md")):
        root = file.parent
        edges = set()
        for doc in root.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text()):
                target = (doc.parent / link).resolve()
                if not target.is_relative_to(SKILLS) or not target.is_file():
                    raise ValueError(f"Broken or external link in {doc}: {link}")
                name = target.relative_to(SKILLS).parts[0]
                if name != root.name:
                    edges.add(name)
        graph[root.name] = sorted(edges)
    return graph


def manifest():
    rows = ["# Direct bundle references", "",
            "Includes shared policy and conditional playbook links. Install together.", "",
            "| Skill | References |", "|---|---|"]
    for name, refs in dependencies().items():
        rows.append(f"| {name} | {', '.join(refs)} |")
    return "\n".join(rows) + "\n"


class Bundle(unittest.TestCase):
    def test_graph(self):
        graph = dependencies()
        self.assertEqual(len(graph), 33)
        self.assertEqual(set(graph), {p.name for p in SKILLS.iterdir()})
        self.assertEqual((SKILLS.parent / "DEPENDENCIES.md").read_text(), manifest())
        for name, refs in graph.items():
            self.assertTrue(set(refs) <= graph.keys(), name)
        visited = set()
        pending = ["poteto-mode"]
        while pending:
            name = pending.pop()
            if name not in visited:
                visited.add(name)
                pending.extend(graph[name])
        self.assertEqual(visited, graph.keys())

    def test_all_principles_routed(self):
        expected = {p.name for p in SKILLS.glob("principle-*")}
        self.assertEqual(len(expected), 24)
        contents = (SKILLS / "poteto-mode/principles.md").read_text()
        self.assertEqual(expected, set(re.findall(r"\.\./(principle-[\w-]+)/SKILL.md", contents)))

    def test_explicit_only(self):
        for file in SKILLS.glob("*/SKILL.md"):
            with self.subTest(skill=file.parent.name):
                header, front, body = file.read_text().split("---\n", 2)
                self.assertFalse(header)
                self.assertIn(f"name: {file.parent.name}", front.splitlines())
                self.assertIn("disable-model-invocation: true", front.splitlines())
                self.assertRegex(front, r"(?m)^description: .+")
                self.assertIn("[local policy]", body)
                self.assertEqual((file.parent / "agents/openai.yaml").read_text(),
                                 "policy:\n  allow_implicit_invocation: false\n")

    def test_local_only(self):
        prohibited = re.compile(
            r"https?://|\.codex/sessions|agent-transcripts|state_.*sqlite|cursor-team-kit|"
            r"claude-opus|gemini-\d|\b(?:curl|wget|npx|sudo)\b|\bgh pr\b|"
            r"\b(?:bun|pip|npm|mise) install|git (?:commit|push|merge|fetch|rebase|reset|clean)|"
            r"git worktree remove|\brm -rf\b", re.I)
        for file in SKILLS.rglob("*"):
            self.assertFalse(file.is_symlink(), file)
            if file.is_file():
                self.assertTrue(file.suffix == ".md" or file.name == "openai.yaml"
                                or file == SKILLS / "poteto-mode/scripts/verify.py", file)
                self.assertNotRegex(file.read_text(), prohibited, file)
        for path in ("hooks", ".codex-plugin", "automations", ".github/workflows"):
            self.assertFalse((SKILLS.parent / path).exists())

    def test_review_gates(self):
        self.assertIn("second rejection is FAILED", (SKILLS / "no-comments/SKILL.md").read_text())
        rules = (SKILLS / "poteto-mode/codex.md").read_text()
        for required in ('fork_turns="none"', "do not spawn", "confirm termination", "cross-vendor"):
            self.assertIn(required, rules)


if __name__ == "__main__":
    print(manifest(), end="")
