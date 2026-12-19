# Scripts for the note on four-colourings at a vertex of degree five

These are the 242 source files (Python and C) that the AI model wrote during the sessions of 11 to 14 December 2026, copied as they were left. They are a working record, not a cleaned-up library. The table "Scripts" at the end of [the note](../note.md) says which file produced which number.

## Layout

- `top/` holds the files of the first hours; `w`, `w2` … `w36` are the later working folders in the order in which they were made. Names are unique except for `diag.py` and `parity.py`, which exist in two folders with different content (the note's table lists them under the sections they belong to: `w12/diag.py` for the matching form of conjecture D, `w6/diag.py` for the lollipop rotation; `w25/parity.py` for the parity of the regions cut off by the moves).
- `w36/heawood_step.py` was called `rigid.py` in the session and was renamed here because `w30/rigid.py` already had that name.

## Running them

1. Triangulations come from [plantri](https://users.cecs.anu.edu.au/~bdm/plantri/) by Brinkmann and McKay, which is not included. Build it and put the binary on your path.
2. Many files contain the absolute path `/home/claude` of the session (for imports between folders and for the plantri binary `/home/claude/bin_plantri`). From this folder run

   ```
   grep -rl /home/claude . | xargs sed -i "s#/home/claude/bin_plantri#plantri#g; s#/home/claude#$PWD#g"
   ```

3. C files: `gcc -O2 -o name name.c`. Most read plantri's ASCII output from standard input, for example `plantri -a 11 | python3 w36/signed.py` or `plantri -m5 -a 17 | ./kstat`.
4. A few scripts read intermediate text files that other scripts wrote (for example lists of maps). Those files are not included; the script that writes them is in the same folder.

Self-contained examples that run in seconds: `plantri -a 11 | python3 w36/eo.py`, `plantri -a 10 | python3 w36/signed.py`, `plantri -a 10 | python3 w36/heawood_step.py`.

## What has and has not been checked

The author ran none of these files himself before release; the numbers in the note are the ones the AI model reported from its own runs. Nobody else has rerun them. Reports of numbers that do not reproduce are welcome as issues.

License: MIT (see the repository root).

`w37/righi_class.py` and `w37/count67.c` (19 December 2026) read the witness files of M. A. Righi's repository https://github.com/righi/kempe-degree-five (`anc/witness67.txt`, `witness81.txt`, `witness87.txt`), which are not copied here. Usage: `python3 righi_class.py witness67.txt`; `gcc -O3 -o count67 count67.c && ./count67 witness67.txt` (about one minute).
