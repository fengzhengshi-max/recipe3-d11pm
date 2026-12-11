"""Write the one-line recipe entry for the make.fun bounty."""

import os

ENTRY = (
    "Roast sweet-potato halves cut-side down 35 min at 220°C until jammy, "
    "then spoon over white miso whipped into hot butter: glossy, "
    "salty-sweet, steakhouse-rich."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
