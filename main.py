import os

ENTRY = (
    "Whisk 200g flour, 20g sugar, 3g salt, 10g baking powder, 2g soda, "
    "240g buttermilk (5:6), 50g egg, 100g ricotta, 30g brown butter; "
    "rest 10min, fry 190°C till bubbles burst, flip 60s—custardy centres."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    for token in ("5:6", "baking powder", "soda", "buttermilk", "10min",
                  "190°C", "bubbles burst", "flip 60s", "ricotta"):
        assert token in ENTRY, token
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
