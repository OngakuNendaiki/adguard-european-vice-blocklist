#!/usr/bin/env python3
"""Build blocklists from sources/.

Sources:
  sources/gambling/<cc>.txt    gambling domains per European country (ISO code)
  sources/bulgaria/<name>.txt  other vice categories, Bulgaria only

Outputs, in three formats under lists/adguard, lists/hosts and lists/domains:
  all.txt                      everything
  gambling.txt                 gambling, all countries
  gambling-<cc>.txt            gambling, one country
  bulgaria-<name>.txt          alcohol, tobacco and adult retail in Bulgaria

Run with --check to fail if the committed lists are out of date.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "sources"
OUT = ROOT / "lists"
REPO = "OngakuNendaiki/adguard-european-vice-blocklist"
FORMATS = ("adguard", "hosts", "domains")

COUNTRIES = {
    "be": "Belgium", "bg": "Bulgaria", "de": "Germany", "dk": "Denmark",
    "es": "Spain", "fr": "France", "gr": "Greece", "it": "Italy",
    "nl": "Netherlands", "pl": "Poland", "pt": "Portugal", "se": "Sweden",
    "uk": "United Kingdom",
}
BULGARIA = {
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
            sys.exit(f"{path.relative_to(ROOT)}:{n}: not a valid domain: {d!r}")
        domains.append(d)
    return domains


def render(name, title, description, domains):
    domains = sorted(set(domains))
    header = [
        f"Title: AdGuard European Vice Industries Blocklist - {title}",
        f"Description: {description}",
        f"Homepage: https://github.com/{REPO}",
        "License: Apache-2.0",
        "Expires: 7 days",
        f"Entries: {len(domains)}",
    ]
    bodies = {
        "adguard": [f"! {h}" for h in header] + ["!"] + [f"||{d}^" for d in domains],
        "hosts": [f"# {h}" for h in header] + [""] + [f"0.0.0.0 {d}" for d in domains],
        "domains": [f"# {h}" for h in header] + [""] + domains,
    }
    return {OUT / fmt / f"{name}.txt": "\n".join(lines) + "\n" for fmt, lines in bodies.items()}


def main():
    check = "--check" in sys.argv
    files, gambling, everything = {}, [], []

    unknown = {p.stem for p in (SRC / "gambling").glob("*.txt")} - COUNTRIES.keys()
    if unknown:
        sys.exit(f"Add these country codes to COUNTRIES: {', '.join(sorted(unknown))}")

    for cc, country in COUNTRIES.items():
        path = SRC / "gambling" / f"{cc}.txt"
        if not path.exists():
            continue
        domains = read_source(path)
        gambling += domains
        files.update(render(f"gambling-{cc}", f"Gambling ({country})",
                            f"Gambling websites licensed or operating in {country}.", domains))
    files.update(render("gambling", "Gambling (Europe)",
                        "Gambling websites licensed or operating in European countries.", gambling))
    everything += gambling

    for name, title in BULGARIA.items():
        domains = read_source(SRC / "bulgaria" / f"{name}.txt")
        everything += domains
        files.update(render(f"bulgaria-{name}", f"{title} (Bulgaria)",
                            f"{title} websites operating in Bulgaria.", domains))

    files.update(render("all", "All", "European gambling websites, plus alcohol, "
                        "tobacco/vaping and adult retail websites in Bulgaria.", everything))

    existing = {p for fmt in FORMATS for p in (OUT / fmt).glob("*.txt")}
    if check:
        stale = [p for p, t in files.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
        stale += sorted(existing - files.keys())
        if stale:
            sys.exit("Out of date, run scripts/build.py:\n  "
                     + "\n  ".join(str(p.relative_to(ROOT)) for p in stale))
    else:
        for p in existing - files.keys():
            p.unlink()
        for p, t in files.items():
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(t, encoding="utf-8")
    print(f"{'Checked' if check else 'Built'} {len(files)} files, "
          f"{len(set(gambling))} gambling domains, {len(set(everything))} total")


if __name__ == "__main__":
    main()
