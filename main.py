import os
import shutil

# The picture is the entry: cat on keyboard, paw on keys,
# innocent denial, gibberish glowing on the monitor, one
# eyebrow raised at the viewer.
def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
    os.makedirs(os.path.dirname(output), exist_ok=True)
    source = os.path.join(here, "cartoon.jpg")
    if os.path.getsize(source) > 1_048_576:
        raise ValueError("picture must be at most 1 MiB")
    shutil.copyfile(source, output)


if __name__ == "__main__":
    main()
