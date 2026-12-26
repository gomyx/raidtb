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
