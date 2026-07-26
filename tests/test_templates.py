import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "plugins/xml-prompting/scripts/check_xml_prompt.py"
REFERENCES = ROOT / "plugins/xml-prompting/skills/xml-subagent-prompting/references"

BLOCK = re.compile(r"```text\n(.*?)```", re.S)
TAG_PAIR = re.compile(r"<([a-z][a-z0-9_]*)>[\s\S]*?</\1>")


def run_hook(prompt):
    return subprocess.run(
        [sys.executable, str(SCRIPT)],
        input=json.dumps({"tool_input": {"prompt": prompt}}),
        capture_output=True,
        text=True,
    )


class TemplateBlocksTest(unittest.TestCase):
    """Every dispatch block we ship must be structured, and must survive our
    own PreToolUse hook.

    Both assertions are needed. Passing the hook is weaker than it looks: a
    block with no code fence and no bullet list is allowed whether or not it
    carries tags, so exit 0 alone would hold even for an untagged template.
    The tag-pair assertion is what pins the structure we actually ship.

    Only references/ is linted. SKILL.md's "Before" example is a deliberately
    unstructured prompt, so asserting anything about its verdict would be
    asserting something we don't want to hold.
    """

    def test_every_reference_block_is_tagged_and_passes_the_hook(self):
        checked = 0
        for path in sorted(REFERENCES.glob("*.md")):
            blocks = BLOCK.findall(path.read_text())
            # each template ships a Skeleton and an Example; both must hold
            self.assertEqual(len(blocks), 2, f"{path.name}: expected 2 text blocks")
            for index, block in enumerate(blocks):
                with self.subTest(template=path.name, block=index):
                    self.assertRegex(block, TAG_PAIR)
                    result = run_hook(block)
                    self.assertEqual(result.returncode, 0, result.stderr)
                checked += 1
        self.assertEqual(checked, 6)
