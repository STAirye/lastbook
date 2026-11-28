#!/usr/bin/env python3
"""Scan a git repository for e-mail addresses.

Usage:
  python scan_emails.py <repo> [--history] [--address ADDRESS]

Default: every file under <repo>, git-ignored and untracked files included, except the object store
(.git/objects). --history: the author and committer of every commit on every ref, and every commit message.
--address: also count the hits for one address (given on the command line; it is not written into this file).

Prints counts and the addresses found. Writes nothing to disk. GitHub addresses (github.com and its subdomains,
including the users.noreply.github.com ones) are counted as one number, not listed.
"""
import argparse
import os
import re
import subprocess
from collections import Counter

EMAIL = re.compile(rb"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
GITHUB_DOMAIN = re.compile(r"(^|\.)github\.com$", re.IGNORECASE)
MAX_FILE_BYTES = 20 * 1024 * 1024


def is_github(address):
    return bool(GITHUB_DOMAIN.search(address.rsplit("@", 1)[1]))


def walk_files(root):
    git_objects = os.path.join(root, ".git", "objects")
    for dirpath, dirnames, filenames in os.walk(root):
        if dirpath == git_objects or dirpath.startswith(git_objects + os.sep):
            dirnames[:] = []
            continue
        for name in filenames:
            yield os.path.join(dirpath, name)


def scan_files(root, address_re):
    counts = Counter()
    address_hits = 0
    address_files = 0
    scanned = 0
    for path in walk_files(root):
        try:
            if os.path.getsize(path) > MAX_FILE_BYTES:
                continue
            with open(path, "rb") as fh:
                data = fh.read()
        except OSError:
            continue
        scanned += 1
        found = EMAIL.findall(data)
        for raw in found:
            counts[raw.decode("utf-8", "replace").lower()] += 1
        if address_re is not None:
            n = len(address_re.findall(data))
            if n:
                address_hits += n
                address_files += 1
    return scanned, counts, address_hits, address_files


def scan_history(root, address_re):
    def git(*args):
        result = subprocess.run(["git", "-C", root, *args], capture_output=True)
        return result.stdout.decode("utf-8", "replace")

    counts = Counter()
    for text in (git("log", "--all", "--format=%ae%n%ce"), git("log", "--all", "--format=%B")):
        for found in EMAIL.findall(text.encode("utf-8")):
            counts[found.decode("utf-8", "replace").lower()] += 1
    address_hits = 0
    if address_re is not None:
        address_hits = len(address_re.findall(git("log", "--all", "--format=%ae%n%ce%n%B").encode("utf-8")))
    return counts, address_hits


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("repo")
    parser.add_argument("--history", action="store_true", help="scan commit metadata and messages instead of files")
    parser.add_argument("--address", help="also count hits for this address")
    args = parser.parse_args()

    address_re = re.compile(re.escape(args.address.encode("utf-8")), re.IGNORECASE) if args.address else None

    if args.history:
        counts, address_hits = scan_history(args.repo, address_re)
        print("mode: git history (author, committer, commit messages, all refs)")
    else:
        scanned, counts, address_hits, address_files = scan_files(args.repo, address_re)
        print(f"mode: files; files read: {scanned}")
        if address_re is not None:
            print(f"--address: {address_hits} hits in {address_files} files")

    if args.history and address_re is not None:
        print(f"--address: {address_hits} hits")

    github_total = sum(n for addr, n in counts.items() if is_github(addr))
    print(f"GitHub addresses: {github_total} hits")
    print("Other addresses (hits, address):")
    for addr, n in sorted(((a, n) for a, n in counts.items() if not is_github(a)), key=lambda x: -x[1]):
        print(f"  {n:6d}  {addr}")


if __name__ == "__main__":
    main()
