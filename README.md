# AdGuard European Vice Industries Blocklist

DNS blocklists of gambling, alcohol, tobacco/vaping and adult retail websites that operate in Bulgaria. Works with AdGuard Home, AdGuard DNS, AdGuard apps, Pi-hole and anything that reads hosts files or plain domain lists.

Pick a single category or subscribe to everything.

| List | Domains | AdGuard | hosts | Plain domains |
|---|---|---|---|---|
| All categories | 74 | [adguard/all.txt](lists/adguard/all.txt) | [hosts/all.txt](lists/hosts/all.txt) | [domains/all.txt](lists/domains/all.txt) |
| Gambling | 36 | [adguard/gambling.txt](lists/adguard/gambling.txt) | [hosts/gambling.txt](lists/hosts/gambling.txt) | [domains/gambling.txt](lists/domains/gambling.txt) |
| Alcohol | 19 | [adguard/alcohol.txt](lists/adguard/alcohol.txt) | [hosts/alcohol.txt](lists/hosts/alcohol.txt) | [domains/alcohol.txt](lists/domains/alcohol.txt) |
| Tobacco and vaping | 14 | [adguard/tobacco.txt](lists/adguard/tobacco.txt) | [hosts/tobacco.txt](lists/hosts/tobacco.txt) | [domains/tobacco.txt](lists/domains/tobacco.txt) |
| Adult retail | 5 | [adguard/adult.txt](lists/adguard/adult.txt) | [hosts/adult.txt](lists/hosts/adult.txt) | [domains/adult.txt](lists/domains/adult.txt) |

## Subscribe

Use the raw URL so your blocker picks up updates automatically, for example:

```
https://raw.githubusercontent.com/OngakuNendaiki/adguard-bulgarian-vice-blocklist/main/lists/adguard/all.txt
```

- **AdGuard Home:** Filters → DNS blocklists → Add blocklist → Add a custom list, then paste the URL.
- **AdGuard DNS (cloud):** AdGuard DNS supports only its built-in blocklists, so paste the contents of the AdGuard list into your server's User rules instead. Rules added this way don't update on their own.
- **AdGuard for Windows, Mac or Android:** Filters → Custom filters → Add custom filter, then paste the URL.
- **AdGuard browser extension:** Settings → Filters → Custom → Add custom filter, then paste the URL.
- **Pi-hole:** Adlists → paste the `hosts` or `domains` URL → Update Gravity.

Each AdGuard rule (`||example.bg^`) also blocks all subdomains.

## What's included

- **Gambling:** online casinos and sportsbooks licensed by Bulgaria's National Revenue Agency (NRA), the state lottery, and offshore casinos that target Bulgarian players without a licence. The comment in `sources/gambling.txt` says which is which.
- **Alcohol:** online liquor, wine and beer shops, plus winery, distillery and brewery websites.
- **Tobacco and vaping:** vape shops, hookah and tobacco shops, and the Bulgarian heated-tobacco brand site.
- **Adult retail:** online sex shops.

International brands such as bet365.com and bwin.com are blocked as whole domains, not only their Bulgarian pages.

General retailers that only have a vice section (for example a cosmetics shop with an erotica category) are left out, because DNS can't block part of a site.

## Sources

The gambling list was compiled in November 2026 from Bulgarian review sites that cite the NRA register of licensed organisers and the NRA sports-betting whitelist (16 April 2026). Check licence status against the NRA register at [nra.bg](https://nra.bg) before relying on it. The other categories come from web search results and are a starting point, not a complete census.

## Contributing

1. Add the domain to the matching file in `sources/`, one per line, with a `#` comment naming the brand.
2. Run `python3 scripts/build.py` to regenerate `lists/`.
3. Open a pull request. CI checks that every entry is a valid domain and that `lists/` is up to date.

To report a false positive, open an issue with the domain and why it shouldn't be blocked.

## License

[MIT](LICENSE)
