import os

# Filed, unknowingly, by the only person who could have caused it.
# The button works perfectly; the reporter keeps pressing it anyway.
ENTRY = """[BUG] Clicking 'Delete all files' deletes all my files — this button I keep clicking is a serious design flaw"""
LIMIT = 200

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
