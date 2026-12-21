"""Write the AI stocks versus Bitcoin call to the output folder."""

import os

LINE = (
    "Bitcoin beats AI stocks over the next 12 months: AI must earn back "
    "a trillion-dollar capex bill, while Bitcoin's supply only gets "
    "scarcer and its buyers bigger."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
