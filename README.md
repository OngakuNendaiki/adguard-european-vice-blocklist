# AdGuard European Vice Industries Blocklist

DNS blocklists of gambling websites across Europe, plus alcohol, tobacco/vaping and adult retail websites in Bulgaria. They work with AdGuard Home, the AdGuard apps and browser extension, Pi-hole, and anything that reads hosts files or plain domain lists.

Subscribe to everything, to all gambling, or to a single country or category.

| List | Domains | AdGuard | hosts | Plain |
|---|---|---|---|---|
| **Everything** | 2044 | [AdGuard](lists/adguard/all.txt) | [hosts](lists/hosts/all.txt) | [domains](lists/domains/all.txt) |
| **Gambling, all countries** | 2006 | [AdGuard](lists/adguard/gambling.txt) | [hosts](lists/hosts/gambling.txt) | [domains](lists/domains/gambling.txt) |
| Gambling: Belgium | 2 | [AdGuard](lists/adguard/gambling-be.txt) | [hosts](lists/hosts/gambling-be.txt) | [domains](lists/domains/gambling-be.txt) |
| Gambling: Bulgaria | 36 | [AdGuard](lists/adguard/gambling-bg.txt) | [hosts](lists/hosts/gambling-bg.txt) | [domains](lists/domains/gambling-bg.txt) |
| Gambling: Germany | 179 | [AdGuard](lists/adguard/gambling-de.txt) | [hosts](lists/hosts/gambling-de.txt) | [domains](lists/domains/gambling-de.txt) |
| Gambling: Denmark | 72 | [AdGuard](lists/adguard/gambling-dk.txt) | [hosts](lists/hosts/gambling-dk.txt) | [domains](lists/domains/gambling-dk.txt) |
| Gambling: Spain | 117 | [AdGuard](lists/adguard/gambling-es.txt) | [hosts](lists/hosts/gambling-es.txt) | [domains](lists/domains/gambling-es.txt) |
| Gambling: France | 22 | [AdGuard](lists/adguard/gambling-fr.txt) | [hosts](lists/hosts/gambling-fr.txt) | [domains](lists/domains/gambling-fr.txt) |
| Gambling: Greece | 20 | [AdGuard](lists/adguard/gambling-gr.txt) | [hosts](lists/hosts/gambling-gr.txt) | [domains](lists/domains/gambling-gr.txt) |
| Gambling: Italy | 15 | [AdGuard](lists/adguard/gambling-it.txt) | [hosts](lists/hosts/gambling-it.txt) | [domains](lists/domains/gambling-it.txt) |
| Gambling: Netherlands | 17 | [AdGuard](lists/adguard/gambling-nl.txt) | [hosts](lists/hosts/gambling-nl.txt) | [domains](lists/domains/gambling-nl.txt) |
| Gambling: Poland | 24 | [AdGuard](lists/adguard/gambling-pl.txt) | [hosts](lists/hosts/gambling-pl.txt) | [domains](lists/domains/gambling-pl.txt) |
| Gambling: Portugal | 6 | [AdGuard](lists/adguard/gambling-pt.txt) | [hosts](lists/hosts/gambling-pt.txt) | [domains](lists/domains/gambling-pt.txt) |
| Gambling: Sweden | 45 | [AdGuard](lists/adguard/gambling-se.txt) | [hosts](lists/hosts/gambling-se.txt) | [domains](lists/domains/gambling-se.txt) |
| Gambling: United Kingdom | 1463 | [AdGuard](lists/adguard/gambling-uk.txt) | [hosts](lists/hosts/gambling-uk.txt) | [domains](lists/domains/gambling-uk.txt) |
| Bulgaria: alcohol | 19 | [AdGuard](lists/adguard/bulgaria-alcohol.txt) | [hosts](lists/hosts/bulgaria-alcohol.txt) | [domains](lists/domains/bulgaria-alcohol.txt) |
| Bulgaria: tobacco and vaping | 14 | [AdGuard](lists/adguard/bulgaria-tobacco.txt) | [hosts](lists/hosts/bulgaria-tobacco.txt) | [domains](lists/domains/bulgaria-tobacco.txt) |
| Bulgaria: adult retail | 5 | [AdGuard](lists/adguard/bulgaria-adult.txt) | [hosts](lists/hosts/bulgaria-adult.txt) | [domains](lists/domains/bulgaria-adult.txt) |

## Subscribe

Use the raw URL so your blocker picks up updates automatically, for example:

```
https://raw.githubusercontent.com/OngakuNendaiki/adguard-european-vice-blocklist/main/lists/adguard/all.txt
https://raw.githubusercontent.com/OngakuNendaiki/adguard-european-vice-blocklist/main/lists/adguard/gambling.txt
https://raw.githubusercontent.com/OngakuNendaiki/adguard-european-vice-blocklist/main/lists/adguard/gambling-de.txt
```

- **AdGuard Home:** Filters → DNS blocklists → Add blocklist → Add a custom list, then paste the URL.
- **AdGuard for Windows, Mac or Android:** Filters → Custom filters → Add custom filter, then paste the URL.
- **AdGuard browser extension:** Settings → Filters → Custom → Add custom filter, then paste the URL.
- **AdGuard DNS (cloud):** it only subscribes to its built-in blocklists, so paste the contents of an AdGuard list into your server's User rules. Rules added this way don't update on their own.
- **Pi-hole:** Adlists → paste a `hosts` or `domains` URL → Update Gravity.

Each AdGuard rule (`||example.com^`) also blocks all subdomains.

## What's included

The gambling lists are built mainly from licensed operators, taken from each country's regulator register or from sites that reproduce it. Licensed operators are the large, well-known brands most people would want to block. Offshore and unlicensed sites change domains constantly. Several regulators (for example Poland, Belgium, Italy and Bulgaria) publish blacklists with thousands of them, which this project doesn't yet include.

International brands such as bet365.com, bwin.com and leovegas.com are blocked as whole domains, in every country.

General retailers that only have a vice section are left out, because DNS can't block part of a site.

## Sources

| Country | Source |
|---|---|
| Belgium | gambling.com/be |
| Bulgaria | NRA register as cited by onlinezalagane.bg, casino-info.bg, footballwhispers.com (Nov 2026). Comments name the operator. |
| Germany | GGL whitelist (gluecksspiel-behoerde.de, as of 12 Apr 2024) |
| Denmark | casinoer.dk/casinoer/dansk-licens (copy of Spillemyndigheden register, 28 Nov 2026) |
| Spain | networking365.es/zona-es; miscasasdeapuestas.com (DGOJ-licensed operators) |
| France | anj.fr/offre-de-jeu-et-marche/operateurs-agrees (official ANJ list) |
| Greece | gamblingmaps.org HGC register table; foxbet.gr/nomima-casino |
| Italy | corrieredellosport.it/casino/sicuri; corrieredellosport.it/scommesse/nuovi-siti-scommesse |
| Netherlands | kansspelwet.nl; oplichting.com; top10casino.nl (KSA-licensed brands) |
| Poland | ksiegowosc.infor.pl list of legal bookmakers (as of 15 Jul 2021) |
| Portugal | portaldaqueixa.com (SRIJ-regulated operators list) |
| Sweden | hurbra.se/casinon-med-svensk-licens (Spelinspektionen-licensed selection) |
| United Kingdom | UK Gambling Commission business licence register, domain names file (gamblingcommission.gov.uk). Includes society and charity lottery sites. Charity, council and supplier corporate sites without gambling were removed. |

The Bulgarian alcohol, tobacco and adult lists come from web search results (Nov 2026) and are a starting point, not a census.

Coverage varies by country. The United Kingdom, Germany, Spain and Denmark come from the official registers or fairly complete copies of them. Belgium, Portugal, Italy and the Netherlands are partial, because the sources named licensed brands without printing their domains. Countries with no file yet, for example Romania, Austria, Ireland and the Baltic states, are good first contributions.

## Contributing

1. Add the domain to the matching file: `sources/gambling/<country code>.txt` for gambling, or `sources/bulgaria/<category>.txt`. Use one domain per line, with an optional `#` comment. For a new country, create the file and add its code to `COUNTRIES` in `scripts/build.py`.
2. Run `python3 scripts/build.py` to regenerate `lists/`.
3. Open a pull request. CI checks that every entry is a valid domain and that `lists/` is up to date.

To report a false positive, open an issue with the domain and why it shouldn't be blocked.

## License

[Apache License 2.0](LICENSE). See also [NOTICE](NOTICE).
