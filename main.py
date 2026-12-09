"""Friday 5 PM Hotfix entry: write the one-line commit message to /output/entry.txt."""

ENTRY = "Fix checkout double-charging since the 17:04 deploy; on-call can go home"

assert 1 <= len(ENTRY) <= 100, f"ENTRY must be 1-100 chars, got {len(ENTRY)}"
assert "\n" not in ENTRY, "ENTRY must be exactly one line"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
