"""Write one cold brew concentrate recipe (<=180 chars) to /output/entry.txt."""
import os

RECIPE = (
    "Stir 100g coarse sea-salt coffee into 800g cold filtered water (1:8). "
    "Cover, steep 16h room temp. Paper-strain, never squeeze grounds. "
    "Dilute 1:1 over ice: sweet, no bitterness."
)


def main() -> None:
    text = RECIPE.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"recipe must be 1-180 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
