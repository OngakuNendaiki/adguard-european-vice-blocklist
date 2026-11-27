#!/usr/bin/env python3
"""Build blocklists from sources/*.txt.

Outputs, per category and combined ("all"):
  lists/adguard/<name>.txt   AdGuard / AdGuard Home / AdGuard DNS syntax (||domain^)
  lists/hosts/<name>.txt     hosts file format (0.0.0.0 domain)
  lists/domains/<name>.txt   one bare domain per line

Run with --check to fail if the committed lists are out of date.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "sources"
OUT = ROOT / "lists"
REPO = "OngakuNendaiki/adguard-bulgarian-vice-blocklist"

TITLES = {
    "gambling": "Gambling",
    "alcohol": "Alcohol",
    "tobacco": "Tobacco and vaping",
    "adult": "Adult retail",
}
DOMAIN_RE = re.compile(r"^(?=.{1,253}$)([a-z0-9-]{1,63}\.)+[a-z]{2,63}$")


def read_source(path):
    domains = []
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        d = line.split("#", 1)[0].strip().lower()
        if not d:
            continue
        if not DOMAIN_RE.match(d):
            sys.exit(f"{path.name}:{n}: not a valid domain: {d!r}")
        domains.append(d)
    return domains


def render(name, title, domains):
    raw = f"https://raw.githubusercontent.com/{REPO}/main/lists"
    header = [
        f"Title: AdGuard Bulgarian vice blocklist - {title}",
        f"Description: {title} websites operating in Bulgaria." if name != "all" else "Description: Gambling, alcohol, tobacco/vaping and adult retail websites operating in Bulgaria.",
        f"Homepage: https://github.com/{REPO}",
        "License: MIT",
        "Expires: 7 days",
        f"Entries: {len(domains)}",
    ]
    adg = [f"! {h}" for h in header] + ["!"] + [f"||{d}^" for d in domains]
    hosts = [f"# {h}" for h in header] + [""] + [f"0.0.0.0 {d}" for d in domains]
    plain = [f"# {h}" for h in header] + [""] + domains
    return {
        OUT / "adguard" / f"{name}.txt": "\n".join(adg) + "\n",
        OUT / "hosts" / f"{name}.txt": "\n".join(hosts) + "\n",
        OUT / "domains" / f"{name}.txt": "\n".join(plain) + "\n",
    }


def main():
    check = "--check" in sys.argv
    files, everything = {}, []
    for name, title in TITLES.items():
        domains = sorted(set(read_source(SRC / f"{name}.txt")))
        everything += domains
        files.update(render(name, title, domains))
    files.update(render("all", "All categories", sorted(set(everything))))

    stale = []
    for path, text in files.items():
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(path.relative_to(ROOT))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    if stale:
        sys.exit("Out of date, run scripts/build.py:\n  " + "\n  ".join(map(str, stale)))
    print(f"{'Checked' if check else 'Built'} {len(files)} files, {len(set(everything))} domains")


if __name__ == "__main__":
    main()
