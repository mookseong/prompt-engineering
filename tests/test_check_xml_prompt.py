import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "plugins/xml-prompting/scripts/check_xml_prompt.py"


def run_hook(stdin_text):
    return subprocess.run(
        [sys.executable, str(SCRIPT)],
        input=stdin_text,
        capture_output=True,
        text=True,
    )


LONG_PLAIN = "Refactor the session module and update every caller. " * 10  # > 400 chars, no fence, no tags
LONG_MULTIPART = (
    LONG_PLAIN
    + "\n\nCheck these areas:\n- session store\n- token refresh\n- logout flow\n\nReport back a table."
)


class CheckXmlPromptTest(unittest.TestCase):
    def test_long_multipart_without_tags_denied(self):
        result = run_hook(json.dumps({"tool_input": {"prompt": LONG_MULTIPART}}))
        self.assertEqual(result.returncode, 2)
        self.assertIn("xml-subagent-prompting", result.stderr)

    def test_long_single_instruction_allowed(self):
        # length alone is not a criterion: long prose with no parts stays plain
        result = run_hook(json.dumps({"tool_input": {"prompt": LONG_PLAIN}}))
        self.assertEqual(result.returncode, 0)

    def test_custom_tag_pair_counts_as_structure(self):
        prompt = "fix this <code>```js\nfoo()\n```</code> and report"
        result = run_hook(json.dumps({"tool_input": {"prompt": prompt}}))
        self.assertEqual(result.returncode, 0)

    def test_long_prompt_with_task_tag_allowed(self):
        prompt = "<task>" + LONG_PLAIN + "</task>"
        result = run_hook(json.dumps({"tool_input": {"prompt": prompt}}))
        self.assertEqual(result.returncode, 0)

    def test_short_prompt_without_tags_allowed(self):
        result = run_hook(json.dumps({"tool_input": {"prompt": "Find where login() is defined."}}))
        self.assertEqual(result.returncode, 0)

    def test_code_fence_without_tags_denied(self):
        prompt = "Fix this function:\n```python\ndef f():\n    return 1\n```"
        result = run_hook(json.dumps({"tool_input": {"prompt": prompt}}))
        self.assertEqual(result.returncode, 2)

    def test_short_prompt_with_context_tag_allowed(self):
        prompt = "<context>tiny</context> do it"
        result = run_hook(json.dumps({"tool_input": {"prompt": prompt}}))
        self.assertEqual(result.returncode, 0)

    def test_invalid_json_stdin_fails_open(self):
        result = run_hook("this is not json")
        self.assertEqual(result.returncode, 0)

    def test_missing_prompt_field_fails_open(self):
        result = run_hook(json.dumps({"tool_input": {}}))
        self.assertEqual(result.returncode, 0)

    def test_non_string_prompt_fails_open(self):
        result = run_hook(json.dumps({"tool_input": {"prompt": 42}}))
        self.assertEqual(result.returncode, 0)

    def test_constraints_only_long_prompt_allowed(self):
        prompt = "<constraints>" + LONG_PLAIN + "</constraints>"
        result = run_hook(json.dumps({"tool_input": {"prompt": prompt}}))
        self.assertEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
