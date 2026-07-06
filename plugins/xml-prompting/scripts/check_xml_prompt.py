#!/usr/bin/env python3
"""PreToolUse hook: require XML structure on complex subagent dispatch prompts.

Denies (exit 2) when the dispatch prompt looks complex — embedded data
(code fence), or 400+ characters AND multi-part shape (several paragraphs
plus a bullet/numbered list) — but has no XML tag pair. A long single
instruction stays plain text, matching the skill's own criteria. Any
properly closed tag pair counts as structure, not just the four standard
tags. Fails open (exit 0) on any parsing problem so a hook bug never
blocks a dispatch.
"""
import json
import re
import sys

LENGTH_THRESHOLD = 400

DENY_REASON = (
    "Dispatch prompt is complex (embedded data or long multi-part) but has "
    "no XML structure. Restructure it with tags like <task>, <context>, "
    "<constraints>, <output_format>. See the "
    "xml-prompting:xml-subagent-prompting skill; its references/ directory "
    "has templates for implementer, reviewer, and investigator dispatches.\n"
)

TAG_PAIR = re.compile(r"<([a-z][a-z0-9_]*)>[\s\S]*?</\1>")
LIST_MARKER = re.compile(r"(?m)^\s*(?:[-*]|\d+[.)])\s+\S")


def looks_multipart(prompt):
    paragraphs = [p for p in re.split(r"\n\s*\n", prompt) if p.strip()]
    return len(paragraphs) >= 2 and bool(LIST_MARKER.search(prompt))


def main():
    try:
        payload = json.load(sys.stdin)
        prompt = payload.get("tool_input", {}).get("prompt", "")
        if not isinstance(prompt, str):
            return 0
    except Exception:
        return 0

    needs_xml = "```" in prompt or (
        len(prompt) >= LENGTH_THRESHOLD and looks_multipart(prompt)
    )
    has_xml = bool(TAG_PAIR.search(prompt))
    if needs_xml and not has_xml:
        sys.stderr.write(DENY_REASON)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
