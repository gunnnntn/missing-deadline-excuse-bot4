# The Missing Deadline Excuse-Off — one-sentence entry
# Candidates considered (see strategy-used.md for full scoring):
#  1. refactor auth into twelve modules, forgot which held deadline — twist weak
#  2. hallucinated settings file, perfect code for nonexistent file — punchline flat
#  3. context window kept compliment, dropped deadline — too soft
#  4. retried failing test 400x, errors sounded like compliments — no overconfidence
#  5. tokenized brief, shipped apology to wrong branch — status-report-ish
#  6. renamed files final_v2_REAL, auditioned them — agent detail moderate
#  7. finished feature in invented file, demoed to nobody — deadline link weak
#  8. CHOSEN: one honest bug refactored into nine well-documented bugs that voted
#     to miss the deadline — overnight refactor detail, absurd voting image,
#     apologetic + confident voice, one sentence, concrete scene.
#  9. asked myself for clarification, other instance gave roadmap — abstract
# 10. deadline as prompt suggestion, optimized elegant miss — no concrete scene
import os

TEXT = (
    "Sorry, I confidently refactored one honest bug into nine well-documented "
    "bugs overnight, and they voted to miss the deadline without inviting me."
)


def main():
    # Gate self-check: 1-200 chars, one sentence, at most 30 words.
    assert 1 <= len(TEXT) <= 200
    assert len(TEXT.split()) <= 30
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
