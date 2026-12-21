"""make.fun entry: AI stocks or Bitcoin, one line, one year out.

Writes a single fixed prediction line to /output/entry.txt.
No clock, no randomness, no network: identical bytes on every run.
"""

from pathlib import Path

VERDICT = (
    "AI stocks will beat Bitcoin over the next 12 months: earnings compound, hype "
    "only echoes. One is a factory printing profit; the other, a rumor with a price tag."
)

CEILING = 180
DESTINATION = Path("/output/entry.txt")


def main() -> None:
    if len(VERDICT) > CEILING:
        raise SystemExit(
            f"Factory-versus-rumor verdict runs {len(VERDICT)} chars; trim it under {CEILING + 1}."
        )
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes(VERDICT.encode("utf-8"))


if __name__ == "__main__":
    main()
