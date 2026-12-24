import os
import shutil

def main():
    # Ship the finished 1024x1024 image; stdlib copy only, no network.
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise FileNotFoundError(src)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")

if __name__ == "__main__":
    main()
