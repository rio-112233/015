# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/rio-112233/015/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/rio-112233/015/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)


One line of Python that is a complete little tool: pipe any text into it and it
prints a top-10 word-frequency bar chart, case-insensitive, with bars scaled so
the most frequent word always fills 30 blocks. With no input it demonstrates
itself on a line of Hamlet's "to be, or not to be" soliloquy.

```python
print('\n'.join(f'{w:>8} {"█"*max(1,round(30*c/max(x for _,x in d)))}' for d in [__import__('collections').Counter((__import__('sys').stdin.read().lower() or 'to be or not to be that is the question whether tis nobler in the mind to suffer the slings and arrows of outrageous fortune').split()).most_common(10)] for w, c in d))
```

Run it:

```sh
echo "the cat sat on the mat the cat ate the rat" | python3 entry.txt
```

`main.py` writes this line to `/output/entry.txt` when run.
