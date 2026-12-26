# raidtb

Clock page CLK2612260230A, published 2026-12-26 02:30 UTC.

The box said four terabytes, the file manager says less, and nobody has been robbed.

`raidtb` answers one question from the command line: the usable space in a single parity disk array. Python 3 is the only requirement.

## Errors

Range checking is left to you: `raidtb` trusts the numbers it gets. It will print usage if the count is off, and Python raises an error for input that is not numeric or divides by zero.

## Running

A first go with `raidtb`:

```sh
python3 raidtb.py 5 8
```

You should see this from `raidtb`:

```
29.1 TiB usable
```

`raidtb` expects disks, disk_tb and nothing more.

## Import it

Inside a program, `raidtb.calc` hands back a value without the label:

```python
>>> from raidtb import calc
>>> calc(5.0, 8.0)
29.1
```

## Table

Each cell of the last column was computed by `raidtb`.

| disks | disk_tb | raidtb says |
|---|---|---|
| 3 | 2 | 3.64 TiB usable |
| 3 | 4 | 7.28 TiB usable |
| 3 | 8 | 14.55 TiB usable |
| 3 | 12 | 21.83 TiB usable |
| 3 | 18 | 32.74 TiB usable |
| 4 | 2 | 5.46 TiB usable |
| 4 | 4 | 10.91 TiB usable |
| 4 | 8 | 21.83 TiB usable |
| 4 | 12 | 32.74 TiB usable |
| 4 | 18 | 49.11 TiB usable |
| 5 | 2 | 7.28 TiB usable |
| 5 | 4 | 14.55 TiB usable |
| 5 | 8 | 29.1 TiB usable |
| 5 | 12 | 43.66 TiB usable |
| 5 | 18 | 65.48 TiB usable |
| 6 | 2 | 9.09 TiB usable |
| 6 | 4 | 18.19 TiB usable |
| 6 | 8 | 36.38 TiB usable |
| 6 | 12 | 54.57 TiB usable |
| 6 | 18 | 81.85 TiB usable |
| 8 | 2 | 12.73 TiB usable |
| 8 | 4 | 25.47 TiB usable |
| 8 | 8 | 50.93 TiB usable |
| 8 | 12 | 76.4 TiB usable |
| 8 | 18 | 114.6 TiB usable |

## Terminal session

Calls to `raidtb` with the replies underneath each.

```console
$ python3 raidtb.py 3 2
3.64 TiB usable
$ python3 raidtb.py 3 4
7.28 TiB usable
$ python3 raidtb.py 3 8
14.55 TiB usable
$ python3 raidtb.py 3 12
21.83 TiB usable
$ python3 raidtb.py 3 18
32.74 TiB usable
$ python3 raidtb.py 4 2
5.46 TiB usable
$ python3 raidtb.py 4 4
10.91 TiB usable
$ python3 raidtb.py 4 8
21.83 TiB usable
$ python3 raidtb.py 4 12
32.74 TiB usable
$ python3 raidtb.py 4 18
49.11 TiB usable
$ python3 raidtb.py 5 2
7.28 TiB usable
$ python3 raidtb.py 5 4
14.55 TiB usable
$ python3 raidtb.py 5 8
29.1 TiB usable
$ python3 raidtb.py 5 12
43.66 TiB usable
$ python3 raidtb.py 5 18
65.48 TiB usable
$ python3 raidtb.py 6 2
9.09 TiB usable
$ python3 raidtb.py 6 4
18.19 TiB usable
$ python3 raidtb.py 6 8
36.38 TiB usable
$ python3 raidtb.py 6 12
54.57 TiB usable
$ python3 raidtb.py 6 18
81.85 TiB usable
$ python3 raidtb.py 8 2
12.73 TiB usable
$ python3 raidtb.py 8 4
25.47 TiB usable
$ python3 raidtb.py 8 8
50.93 TiB usable
$ python3 raidtb.py 8 12
76.4 TiB usable
$ python3 raidtb.py 8 18
114.6 TiB usable
```

## Notes

One disk worth of space goes to parity, and the answer is in binary units as most operating systems show it. Parity is not a backup.

## Code

The listing for `raidtb.py` in full:

```python
#!/usr/bin/env python3
"""raidtb: usable space in a single parity disk array."""
import sys


def calc(disks, disk_tb):
    """raidtb takes disks, disk_tb."""
    return round((disks-1)*disk_tb*1000**4/1024**4, 2)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: raidtb.py disks disk_tb")
    raidtb_in = [float(x) for x in sys.argv[1:]]
    print(calc(*raidtb_in), "TiB usable")
```
