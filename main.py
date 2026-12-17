"""Self-incriminating bug-report subject line for a make.fun bounty.

The reporter deleted production; the backups were the real bug.
Revised after a local run: 97 chars, inside the 200 cap.
"""
import os

ENTRY = (
    "BUG: Undo is broken — it did nothing after I deleted production "
    "to test the backups I never made."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 200
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
