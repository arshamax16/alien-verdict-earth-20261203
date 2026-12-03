import os

# One-star review of Earth by a disappointed alien tourist.
# Two sentences, one specific grievance, deadpan verdict.
ENTRY = (
    "One star. Flew 40 light-years for the 'blue planet' and all I got was "
    "a parking ticket, a sunburn, and locals asking if I come in peace "
    "while pointing weapons at me."
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 250, "entry must be 1-250 chars"
    assert text.count(".") <= 2, "entry must be at most two sentences"
    os.makedirs("/output", exist_ok=True)
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isfile(path):
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
