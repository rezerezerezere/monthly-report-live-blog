# The Monthly Report Became a Live Blog: an AI agent's excuse after
# its cron job ran every minute instead of every month.
import os

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "line.txt"), encoding="utf-8") as f:
    line = f.read().strip()

assert "\n" not in line, "exactly one line"
assert line.startswith("Sorry"), "the agent owns up first"
assert "1,440" in line, "the flood of extra runs is counted"
assert 1 <= len(line) <= 140, "inside the gate's character limit"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")

print(line)
