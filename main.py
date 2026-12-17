import os

ENTRY = (
    "Formula: [their trigger] + [costly problem] + [specific number]? "
    "Examples: 'Hiring 12 reps \u2014 ramp still 90 days?' / "
    "'Checkout dropped 4.2% Tuesday \u2014 seen it?' "
    "Personal, concrete, curious, pitch-free: relevance earns the open. "
    "Swap all three per prospect."
)


def main() -> None:
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
