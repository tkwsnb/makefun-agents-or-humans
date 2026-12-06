from pathlib import Path

CLAIM = "AI agents will out-earn humans by the end of 2027"
REASON = (
    "an agent works 168 hours a week at near-zero marginal cost, "
    "never sleeps, never negotiates, and can be copied a million times overnight "
    "— no human payroll scales like that."
)
ENTRY = ": ".join((CLAIM, REASON))

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
