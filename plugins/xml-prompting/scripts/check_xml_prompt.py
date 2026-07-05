#!/usr/bin/env python3
"""PreToolUse hook: require XML structure on complex subagent dispatch prompts.

Denies (exit 2) when the dispatch prompt looks complex — at least 400
characters or containing a code fence — but has none of the standard XML
tags. Fails open (exit 0) on any parsing problem so a hook bug never
blocks a dispatch.
"""
import json
import sys

REQUIRED_TAGS = ("<task>", "<context>", "<constraints>", "<output_format>")
LENGTH_THRESHOLD = 400

DENY_REASON = (
    "Dispatch prompt is complex (long or contains embedded data) but has no "
    "XML structure. Restructure it with <task>, <context>, <constraints>, "
    "<output_format> tags. See the xml-prompting:xml-subagent-prompting "
    "skill; its references/ directory has templates for implementer, "
    "reviewer, and investigator dispatches.\n"
)


def main():
    try:
        payload = json.load(sys.stdin)
        prompt = payload.get("tool_input", {}).get("prompt", "")
        if not isinstance(prompt, str):
            return 0
    except Exception:
        return 0

    needs_xml = len(prompt) >= LENGTH_THRESHOLD or "```" in prompt
    has_xml = any(tag in prompt for tag in REQUIRED_TAGS)
    if needs_xml and not has_xml:
        sys.stderr.write(DENY_REASON)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
