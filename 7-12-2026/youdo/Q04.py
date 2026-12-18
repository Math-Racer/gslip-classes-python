for number, markers in [(99, "PC↓"), (100, "")]:
    square = f"{number:4}{markers:3}"
    print(f"[{square}] uses {len(square)} columns.")
