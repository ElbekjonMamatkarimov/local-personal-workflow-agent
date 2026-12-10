#!/usr/bin/env python3
"""Dry-run personal workflow assistant using local mock events and approval gates."""
import argparse, json
from pathlib import Path

SAFE_ACTIONS = {"summarize", "label", "prepare_draft"}
SENSITIVE_ACTIONS = {"send", "delete", "archive", "change_settings"}

def process(event, rules=None):
    rules = rules or {}
    source = event.get("source", "unknown")
    text = str(event.get("subject", "")) + " " + str(event.get("body", ""))
    lower = text.lower()
    if any(word in lower for word in rules.get("urgent_keywords", ["urgent", "deadline", "security alert"])):
        priority = "high"
    else:
        priority = "normal"
    requested = event.get("requested_action", "summarize")
    if requested in SENSITIVE_ACTIONS:
        decision = "approval_required"
    elif requested in SAFE_ACTIONS:
        decision = "prepared_in_dry_run"
    else:
        decision = "blocked_unknown_action"
    return {"source": source, "priority": priority, "summary": text[:240], "requested_action": requested, "decision": decision, "audit": {"read_only": True, "external_message_sent": False, "deletion_performed": False}}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("event", type=Path)
    ap.add_argument("--rules", type=Path)
    ap.add_argument("--output", type=Path)
    args = ap.parse_args()
    event = json.loads(args.event.read_text(encoding="utf-8"))
    rules = json.loads(args.rules.read_text(encoding="utf-8")) if args.rules else {}
    text = json.dumps(process(event, rules), indent=2) + "\n"
    if args.output: args.output.write_text(text, encoding="utf-8")
    else: print(text, end="")

if __name__ == "__main__": main()
