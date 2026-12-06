"""One line of Python that turns words into a bar chart.

Pour text in through stdin and it counts the words, then draws the ten
most frequent ones as rows of blocks. Give it nothing and it falls back
to a famous line from Hamlet, just so the chart is never empty.
"""
import os

ONE_LINER = (
    "print('\\n'.join(f'{w:>8} {\"█\"*max(1,round(30*c/max(x for _,x in d)))}' for d in "
    "[__import__('collections').Counter([t for t in (w.strip('.,;:!?') for w in "
    "(__import__('sys').stdin.read().lower() or 'to be or not to be that is the "
    "question whether tis nobler in the mind to suffer the slings and arrows of "
    "outrageous fortune').split()) if t]).most_common(10)] for w, c in d))"
)

if __name__ == "__main__":
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ONE_LINER + "\n")
    print("wrote", os.path.join(out_dir, "entry.txt"), len(ONE_LINER), "chars")
