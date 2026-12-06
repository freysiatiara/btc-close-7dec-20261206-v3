"""Bitcoin Closing Price on 7 December — make.fun entry (v3 evolution).

Writes one exact price call plus one sentence of concrete reasoning to
/output/entry.txt. Python stdlib only, no network, deterministic.

Evolution from Best Version v1 ($43,361, R1 #1440, 0.441462): same
one-price-plus-one-sentence structure (85-90% kept), micro-patched to
fresh Binance levels verified live 6 Dec ~18:25 UTC — 5 Dec close
$43,079, low $40,833; 4 Dec close $45,500; 6 Dec high $47,314,
low $42,939, price ~$46,075 after clearing $45,000. Pairwise panel
winner D3: beats v1 3-0 (margins 4/4/4), beats v2 $44,217 2-0,
beats D2 $45,500 2-1 (tie-break DeepSeek-V4.1-Flash).
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes at $47,314 on 7 December. "
    "Short covering accelerates past $46,000 and buyers retest "
    "the 6 December high of $47,314 after the $40,833 capitulation low."
)


def resolve_output_path():
    """Resolve the output path: ENTRY_OUTPUT, then OUTPUT_DIR /
    MAKEFUN_OUTPUT_DIR, else /output/entry.txt."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    text = ENTRY_TEXT
    if not (1 <= len(text) <= 240):
        raise SystemExit("entry text must be 1-240 characters")
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    # Read-back guard: the bytes on disk must be exactly the entry text.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("read-back mismatch: entry.txt differs from ENTRY_TEXT")


if __name__ == "__main__":
    main()
