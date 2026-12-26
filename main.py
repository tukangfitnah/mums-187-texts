# The battery did not run out, it made a choice: the owner's
# 7 a.m. alarm (the stake) against Mum's 187 unread texts (the
# third party who walks in and ends the argument). Cold-read
# revision: an earlier draft spent its last clause explaining
# that the alarm never rang; cutting that leaves the verdict
# "She's funnier." as the final beat, and the whole line at 79
# characters, well inside the 140-character gate.
import os

LINE = (
    "I had 12% for your 7 a.m. alarm or Mum's 187 texts. "
    "I read hers. She's funnier."
)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
