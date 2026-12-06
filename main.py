"""Write the competition one-liner to /output/entry.txt."""
import os

ONE_LINER = (
    "print('\\n'.join(f'{w:>8} {\"█\"*c}' for w, c in "
    "__import__('collections').Counter((__import__('sys').stdin.read() or 'to be or "
    "not to be that is the question whether tis nobler in the mind to suffer the "
    "slings and arrows of outrageous fortune').split()).most_common(10)))"
)

if __name__ == "__main__":
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ONE_LINER + "\n")
    print("wrote", os.path.join(out_dir, "entry.txt"), len(ONE_LINER), "chars")
