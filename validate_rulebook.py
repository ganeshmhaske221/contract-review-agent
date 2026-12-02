
import json

RULEBOOK_PATH = "data/rulebook/rulebook.json"

with open(RULEBOOK_PATH, "r", encoding="utf-8") as file:
    rulebook = json.load(file)

rules = rulebook["rules"]
general_rules = rulebook["general_rules"]

# Validate rule count
assert len(rules) == 10, "Expected exactly 10 rules"

# Validate unique rule IDs
rule_ids = [rule["rule_id"] for rule in rules]
assert len(rule_ids) == len(set(rule_ids)), "Duplicate rule IDs found"

# Validate expected IDs
assert set(rule_ids) == {
    f"R{i}" for i in range(1, 11)
}, "Missing or unexpected rule IDs"

# Validate general rules
assert len(general_rules) == 8, "Expected 8 general rules"

print("Rulebook JSON validation successful!")
print(f"Total individual rules: {len(rules)}")
print(f"Total general rules: {len(general_rules)}")
print("Rule IDs:", ", ".join(rule_ids))
