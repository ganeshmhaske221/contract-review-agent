
"""
Rulebook Loader

Loads the approved Contract Review Playbook JSON
and transforms individual rules into retrieval-ready
records.

The source playbook wording is preserved.
No legal interpretation or additional rules are generated.
"""

import json
from pathlib import Path
from typing import Any


# Resolve the project root from this Python file.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

RULEBOOK_PATH = (
    PROJECT_ROOT / "data" / "rulebook" / "rulebook.json"
)


def load_rulebook() -> dict[str, Any]:
    """
    Load the complete rulebook JSON.

    Returns:
        Dictionary containing playbook metadata,
        general rules and individual rules.
    """

    if not RULEBOOK_PATH.exists():
        raise FileNotFoundError(
            f"Rulebook not found: {RULEBOOK_PATH}"
        )

    with open(RULEBOOK_PATH, "r", encoding="utf-8") as file:
        rulebook = json.load(file)

    if "rules" not in rulebook:
        raise ValueError("Individual rules are missing.")

    if "general_rules" not in rulebook:
        raise ValueError("General rules are missing.")

    return rulebook


def prepare_rule_records(
    rulebook: dict[str, Any]
) -> list[dict[str, Any]]:
    """
    Transform individual rules into retrieval-ready records.

    Original rule wording is retained.
    """

    records = []

    for rule in rulebook["rules"]:

        # Create searchable text from the source rule.
        rule_text = (
            f"Rule ID: {rule['rule_id']}\n"
            f"Clause Type: {rule['clause_type']}\n"
            f"Check: {rule['check']}\n"
            f"Low: {rule['low']}\n"
            f"Medium: {rule['medium']}\n"
            f"High: {rule['high']}\n"
            f"Notes: {rule.get('notes') or 'None'}"
        )

        record = {
            "id": rule["rule_id"],
            "text": rule_text,
            "metadata": {
                "rule_id": rule["rule_id"],
                "clause_type": rule["clause_type"],
                "check": rule["check"],
                "source_page": rule["source_page"]
            }
        }

        records.append(record)

    return records


def get_general_rules(
    rulebook: dict[str, Any]
) -> list[dict[str, Any]]:
    """
    Return the general review instructions.

    These are global instructions, not individual
    vector retrieval records.
    """

    return rulebook["general_rules"]


if __name__ == "__main__":

    loaded_rulebook = load_rulebook()

    records = prepare_rule_records(loaded_rulebook)

    general_rules = get_general_rules(loaded_rulebook)

    print("Rulebook ingestion successful!")
    print(f"Individual rule records: {len(records)}")
    print(f"General review instructions: {len(general_rules)}")

    print("\nSample retrieval record:")
    print(records[0]["text"])

    print("\nSample metadata:")
    print(records[0]["metadata"])
