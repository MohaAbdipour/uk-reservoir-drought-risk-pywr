from pathlib import Path

data_folder = Path("data/raw")

for file in sorted(data_folder.glob("*.csv")):
    print(f"\nFile: {file.name}")

    with file.open("r", encoding="utf-8-sig") as f:
        for line_number, line in enumerate(f, start=1):
            print(f"{line_number}: {line.rstrip()}")

            if line_number == 35:
                break