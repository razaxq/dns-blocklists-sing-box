# Sing-box DNS Blocklist Rule Sets

[![Monthly jsDelivr CDN requests](https://img.shields.io/jsdelivr/gh/hm/razaxq/dns-blocklists-sing-box?label=jsDelivr&logo=jsdelivr)](https://www.jsdelivr.com/package/gh/razaxq/dns-blocklists-sing-box?tab=stats)

[中文说明](README_zh.md) | English

This repository automatically converts various popular DNS Blocklists (AdGuard Home format) into **Sing-box Rule Set (`.srs`)** format.

> **Distribution branch migrated to `rule-set`.**
> Generated `.srs` files are published to the orphan [`rule-set`](../../tree/rule-set) branch (force-reset on every update) so `main` stays small. Update any cached URLs: `@main/rule-set/<name>.srs` → `@rule-set/<name>.srs`.

## Available Rule Sets

The following rule sets are automatically updated daily. All files are hosted on GitHub for fast access, with jsDelivr acceleration available.

### 🌟 HaGeZi Multi-Purpose
| Rule set | Description | Download |
| :--- | :--- | :--- |
| [`hagezi-light.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/light.txt) | Basic protection, low false positive rate. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-light.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-light.srs) |
| [`hagezi-normal.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/multi.txt) | Recommended for most users. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-normal.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-normal.srs) |
| [`hagezi-pro.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/pro.txt) | Better protection, slightly higher chance of false positives. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-pro.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-pro.srs) |
| [`hagezi-pro-mini.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/pro.mini.txt) | HaGeZi: Pro Mini. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-pro-mini.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-pro-mini.srs) |
| [`hagezi-pro-plus.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/pro.plus.txt) | Pro + more extensive lists. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-pro-plus.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-pro-plus.srs) |
| [`hagezi-pro-plus-mini.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/pro.plus.mini.txt) | HaGeZi: Pro++ Mini. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-pro-plus-mini.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-pro-plus-mini.srs) |
| [`hagezi-ultimate.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/ultimate.txt) | Maximum protection, for advanced users. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-ultimate.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-ultimate.srs) |
| [`hagezi-ultimate-mini.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/ultimate.mini.txt) | HaGeZi: Ultimate Mini. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-ultimate-mini.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-ultimate-mini.srs) |

### 📦 Conventional & Ads
| Rule set | Description | Download |
| :--- | :--- | :--- |
| [`1hosts-lite.srs`](https://cdn.jsdelivr.net/gh/badmojr/1Hosts@master/Lite/adblock.txt) | 1Hosts Lite: Lightweight, low false positives. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/1hosts-lite.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/1hosts-lite.srs) |
| [`1hosts-xtra.srs`](https://cdn.jsdelivr.net/gh/badmojr/1Hosts@master/Xtra/adblock.txt) | 1Hosts Xtra: Aggressive protection. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/1hosts-xtra.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/1hosts-xtra.srs) |
| [`adaway.srs`](https://adaway.org/hosts.txt) | AdAway: Mobile-focused hosts file. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/adaway.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/adaway.srs) |
| [`adguard-dns-filter.srs`](https://adguardteam.github.io/AdGuardSDNSFilter/Filters/filter.txt) | AdGuard DNS Filter: Standard protection. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/adguard-dns-filter.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/adguard-dns-filter.srs) |
| [`aw-avenue-ads.srs`](https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/main/AWAvenue-Ads-Rule.txt) | AW Avenue Ads Rule. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/aw-avenue-ads.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/aw-avenue-ads.srs) |
| [`dan-pollock.srs`](https://someonewhocares.org/hosts/zero/hosts) | Dan Pollock’s List. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/dan-pollock.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/dan-pollock.srs) |
| [`disconnect-ads.srs`](https://s3.amazonaws.com/lists.disconnect.me/simple_ad.txt) | Disconnect: Curated ad domains. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/disconnect-ads.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/disconnect-ads.srs) |
| [`frogeye-firstparty.srs`](https://hostfiles.frogeye.fr/firstparty-trackers-hosts.txt) | Frogeye: First-party trackers. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/frogeye-firstparty.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/frogeye-firstparty.srs) |
| [`goodbye-ads.srs`](https://raw.githubusercontent.com/jerryn70/GoodbyeAds/master/Hosts/GoodbyeAds.txt) | Goodbye Ads: Mobile / YouTube focus. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/goodbye-ads.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/goodbye-ads.srs) |
| [`oisd-big.srs`](https://big.oisd.nl/) | OISD Big: Comprehensive blocklist. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/oisd-big.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/oisd-big.srs) |
| [`oisd-small.srs`](https://small.oisd.nl/) | OISD Small: Basic ad blocking. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/oisd-small.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/oisd-small.srs) |
| [`peter-lowe.srs`](https://pgl.yoyo.org/adservers/serverlist.php?hostformat=adblockplus&showintro=1&mimetype=plaintext) | Peter Lowe’s Blocklist. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/peter-lowe.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/peter-lowe.srs) |
| [`shadowwhisperer-tracking.srs`](https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Tracking) | ShadowWhisperer Tracking List. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/shadowwhisperer-tracking.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/shadowwhisperer-tracking.srs) |
| [`steven-black.srs`](https://raw.githubusercontent.com/StevenBlack/hosts/master/hosts) | Steven Black’s List. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/steven-black.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/steven-black.srs) |

### 🛡️ Security & Privacy
| Rule set | Description | Download |
| :--- | :--- | :--- |
| [`big-list-hacked-malware.srs`](https://raw.githubusercontent.com/mitchellkrogza/The-Big-List-of-Hacked-Malware-Web-Sites/master/hosts) | The Big List of Hacked Malware Web Sites. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/big-list-hacked-malware.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/big-list-hacked-malware.srs) |
| [`dandelion-sprout-anti-malware.srs`](https://raw.githubusercontent.com/DandelionSprout/adfilt/master/Alternate%20versions%20Anti-Malware%20List/AntiMalwareAdGuardHome.txt) | Dandelion Sprout’s Anti-Malware. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/dandelion-sprout-anti-malware.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/dandelion-sprout-anti-malware.srs) |
| [`hagezi-abused-tlds.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/spam-tlds.txt) | HaGeZi: Most Abused TLDs. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-abused-tlds.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-abused-tlds.srs) |
| [`hagezi-abused-tlds-aggressive.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/spam-tlds-adblock-aggressive.txt) | HaGeZi: All listed suffixes, no exceptions. High false-positive risk. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-abused-tlds-aggressive.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-abused-tlds-aggressive.srs) |
| [`hagezi-abused-tlds-adblock.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/spam-tlds-adblock.txt) | HaGeZi: Only suffixes without exceptions. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-abused-tlds-adblock.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-abused-tlds-adblock.srs) |
| [`hagezi-badware-hoster.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/hoster.txt) | HaGeZi: Badware Hoster. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-badware-hoster.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-badware-hoster.srs) |
| [`hagezi-bypass.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/doh-vpn-proxy-bypass.txt) | HaGeZi: DoH/VPN/Proxy Bypass. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-bypass.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-bypass.srs) |
| [`hagezi-doh.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/doh.txt) | HaGeZi: DNS-over-HTTPS servers. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-doh.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-doh.srs) |
| [`hagezi-doh-top.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/doh.top.txt) | HaGeZi: Popular encrypted DNS services. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-doh-top.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-doh-top.srs) |
| [`hagezi-dyndns.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/dyndns.txt) | HaGeZi: DynDNS. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-dyndns.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-dyndns.srs) |
| [`hagezi-fake.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/fake.txt) | HaGeZi: Fake stores & scam sites. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-fake.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-fake.srs) |
| [`hagezi-tif.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/tif.txt) | HaGeZi: Threat Intelligence Feeds. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tif.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tif.srs) |
| [`hagezi-tif-medium.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/tif.medium.txt) | HaGeZi: Threat intelligence, Medium. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tif-medium.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tif-medium.srs) |
| [`hagezi-tif-mini.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/tif.mini.txt) | HaGeZi: Threat intelligence, Mini. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tif-mini.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tif-mini.srs) |
| [`hagezi-url-shortener.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/urlshortener.txt) | HaGeZi: URL Shortener. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-url-shortener.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-url-shortener.srs) |
| [`mullvad-privacy.srs`](https://raw.githubusercontent.com/mullvad/dns-blocklists/main/output/relay/relay_privacy.txt) | Mullvad: Privacy / tracker domains. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/mullvad-privacy.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/mullvad-privacy.srs) |
| [`nocoin.srs`](https://raw.githubusercontent.com/hoshsadiq/adblock-nocoin-list/master/hosts.txt) | NoCoin Filter List. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/nocoin.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/nocoin.srs) |
| [`phishing-army.srs`](https://phishing.army/download/phishing_army_blocklist_extended.txt) | Phishing Army. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/phishing-army.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/phishing-army.srs) |
| [`scam-blocklist.srs`](https://raw.githubusercontent.com/durablenapkin/scamblocklist/master/adguard.txt) | Scam Blocklist. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/scam-blocklist.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/scam-blocklist.srs) |
| [`security-phishing.srs`](https://malware-filter.gitlab.io/malware-filter/phishing-filter-agh.txt) | Phishing URL Blocklist. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/security-phishing.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/security-phishing.srs) |
| [`shadowwhisperer-malware.srs`](https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Malware) | ShadowWhisperer Malware List. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/shadowwhisperer-malware.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/shadowwhisperer-malware.srs) |
| [`shadowwhisperer-typo.srs`](https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Typo) | ShadowWhisperer typosquatting. Includes inactive domains. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/shadowwhisperer-typo.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/shadowwhisperer-typo.srs) |
| [`shadowwhisperer-scam.srs`](https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Scam) | ShadowWhisperer scam sites. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/shadowwhisperer-scam.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/shadowwhisperer-scam.srs) |
| [`stalkerware.srs`](https://raw.githubusercontent.com/AssoEchap/stalkerware-indicators/master/generated/hosts) | Stalkerware Indicators. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/stalkerware.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/stalkerware.srs) |
| [`ublock-badware.srs`](https://adguardteam.github.io/HostlistsRegistry/assets/filter_50.txt) | uBlock Origin: Badware risks. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/ublock-badware.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/ublock-badware.srs) |
| [`urlhaus.srs`](https://adguardteam.github.io/HostlistsRegistry/assets/filter_11.txt) | URLhaus malware domains via AdGuard. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/urlhaus.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/urlhaus.srs) |

### 🌍 Regional Lists
| Rule set | Description | Download |
| :--- | :--- | :--- |
| [`chn-adrules.srs`](https://raw.githubusercontent.com/Cats-Team/AdRules/main/dns.txt) | 🇨🇳 CHN: AdRules DNS List. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/chn-adrules.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/chn-adrules.srs) |
| [`chn-anti-ad.srs`](https://anti-ad.net/adguard.txt) | 🇨🇳 CHN: anti-AD. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/chn-anti-ad.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/chn-anti-ad.srs) |
| [`chn-10007.srs`](https://raw.githubusercontent.com/lingeringsound/10007_auto/master/adb.txt) | 10007 Auto, DNS-compatible subset. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/chn-10007.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/chn-10007.srs) |
| [`chn-217heidai.srs`](https://raw.githubusercontent.com/217heidai/adblockfilters/dist/adblockdns.txt) | 217heidai combined DNS filters. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/chn-217heidai.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/chn-217heidai.srs) |
| [`hun-hufilter.srs`](https://cdn.jsdelivr.net/gh/hufilter/hufilter@gh-pages/hufilter-dns.txt) | 🇭🇺 HUN: Hufilter. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hun-hufilter.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hun-hufilter.srs) |
| [`idn-abpindo.srs`](https://raw.githubusercontent.com/ABPindo/indonesianadblockrules/master/subscriptions/aghome.txt) | 🇮🇩 IDN: ABPindo. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/idn-abpindo.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/idn-abpindo.srs) |
| [`irn-persianblocker.srs`](https://raw.githubusercontent.com/MasterKia/PersianBlocker/main/PersianBlockerHosts.txt) | 🇮🇷 IRN: PersianBlocker. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/irn-persianblocker.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/irn-persianblocker.srs) |
| [`isr-easylist-hebrew.srs`](https://raw.githubusercontent.com/easylist/EasyListHebrew/master/hosts.txt) | 🇮🇱 ISR: EasyList Hebrew. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/isr-easylist-hebrew.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/isr-easylist-hebrew.srs) |
| [`kor-list-kr.srs`](https://cdn.jsdelivr.net/gh/adguardteam/HostlistsRegistry@main/assets/filter_25.txt) | 🇰🇷 KOR: List-KR DNS (AdGuard HLR). | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/kor-list-kr.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/kor-list-kr.srs) |
| [`kor-youlist.srs`](https://raw.githubusercontent.com/yous/YousList/master/hosts.txt) | 🇰🇷 KOR: YouList. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/kor-youlist.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/kor-youlist.srs) |
| [`mkd-macedonian.srs`](https://raw.githubusercontent.com/cchevy/macedonian-pi-hole-blocklist/master/hosts.txt) | 🇲🇰 MKD: Macedonian Blocklist. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/mkd-macedonian.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/mkd-macedonian.srs) |
| [`nor-dandelion-sprout.srs`](https://raw.githubusercontent.com/DandelionSprout/adfilt/master/NorwegianExperimentalList%20alternate%20versions/NordicFiltersAdGuardHome.txt) | 🇳🇴 NOR: Dandelion Sprouts. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/nor-dandelion-sprout.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/nor-dandelion-sprout.srs) |
| [`pol-cert-polska.srs`](https://adguardteam.github.io/HostlistsRegistry/assets/filter_41.txt) | 🇵🇱 POL: CERT Polska malicious domains. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/pol-cert-polska.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/pol-cert-polska.srs) |
| [`pol-filters.srs`](https://raw.githubusercontent.com/MajkiIT/polish-ads-filter/master/polish-pihole-filters/hostfile.txt) | 🇵🇱 POL: Polish filters. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/pol-filters.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/pol-filters.srs) |
| [`swe-frellwits.srs`](https://raw.githubusercontent.com/lassekongo83/Frellwits-filter-lists/master/Frellwits-Swedish-Hosts-File.txt) | 🇸🇪 SWE: Frellwit's Swedish Hosts. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/swe-frellwits.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/swe-frellwits.srs) |
| [`tur-turkish-ad-hosts.srs`](https://raw.githubusercontent.com/symbuzzer/Turkish-Ad-Hosts/main/adguard/filter.txt) | 🇹🇷 TUR: Turkish Ad Hosts. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/tur-turkish-ad-hosts.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/tur-turkish-ad-hosts.srs) |
| [`vnm-abpvn.srs`](https://abpvn.com/android/abpvn.txt) | 🇻🇳 VNM: ABPVN List. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/vnm-abpvn.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/vnm-abpvn.srs) |

### 🔧 Specific & Other
| Rule set | Description | Download |
| :--- | :--- | :--- |
| [`dandelion-sprout-push.srs`](https://raw.githubusercontent.com/DandelionSprout/adfilt/master/AdGuard%20Home%20Compilation%20List/AdGuardHomeCompilationList-Notifications.txt) | Anti Push Notifications. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/dandelion-sprout-push.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/dandelion-sprout-push.srs) |
| [`hagezi-anti-piracy.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/anti.piracy.txt) | HaGeZi: Anti-Piracy. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-anti-piracy.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-anti-piracy.srs) |
| [`hagezi-gambling.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/gambling.txt) | HaGeZi: Gambling. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-gambling.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-gambling.srs) |
| [`hagezi-gambling-medium.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/gambling.medium.txt) | HaGeZi: Gambling Medium. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-gambling-medium.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-gambling-medium.srs) |
| [`hagezi-gambling-mini.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/gambling.mini.txt) | HaGeZi: Gambling Mini. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-gambling-mini.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-gambling-mini.srs) |
| [`hagezi-nsfw.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/nsfw.txt) | HaGeZi: Adult content. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-nsfw.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-nsfw.srs) |
| [`hagezi-popup-ads.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/popupads.txt) | HaGeZi: Pop-Up Ads. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-popup-ads.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-popup-ads.srs) |
| [`hagezi-referral-native.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/blocklist-referral-native.txt) | HaGeZi: Blocks referral links. May break redirects. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-referral-native.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-referral-native.srs) |
| [`hagezi-safesearch.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/nosafesearch.txt) | HaGeZi: Safe search enforcement. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-safesearch.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-safesearch.srs) |
| [`hagezi-social.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/social.txt) | HaGeZi: Social media domains. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-social.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-social.srs) |
| [`hagezi-tracker-amazon.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.amazon.txt) | HaGeZi: Amazon Tracker. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-amazon.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-amazon.srs) |
| [`hagezi-tracker-apple.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.apple.txt) | HaGeZi: Apple Tracker. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-apple.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-apple.srs) |
| [`hagezi-tracker-huawei.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.huawei.txt) | HaGeZi: Huawei Tracker. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-huawei.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-huawei.srs) |
| [`hagezi-tracker-lg-webos.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.lgwebos.txt) | HaGeZi: LG webOS Tracker. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-lg-webos.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-lg-webos.srs) |
| [`hagezi-tracker-oppo-realme.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.oppo-realme.txt) | HaGeZi: OPPO/Realme Tracker. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-oppo-realme.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-oppo-realme.srs) |
| [`hagezi-tracker-roku.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.roku.txt) | HaGeZi: Roku Tracker. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-roku.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-roku.srs) |
| [`hagezi-tracker-samsung.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.samsung.txt) | HaGeZi: Samsung Tracker. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-samsung.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-samsung.srs) |
| [`hagezi-tracker-tiktok.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.tiktok.txt) | HaGeZi: TikTok Tracker. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-tiktok.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-tiktok.srs) |
| [`hagezi-tracker-tiktok-extended.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.tiktok.extended.txt) | HaGeZi: TikTok trackers, extended. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-tiktok-extended.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-tiktok-extended.srs) |
| [`hagezi-tracker-vivo.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.vivo.txt) | HaGeZi: Vivo Tracker. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-vivo.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-vivo.srs) |
| [`hagezi-tracker-windows.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.winoffice.txt) | HaGeZi: Windows/Office Tracker. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-windows.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-windows.srs) |
| [`hagezi-tracker-xiaomi.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.xiaomi.txt) | HaGeZi: Xiaomi Tracker. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-xiaomi.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-xiaomi.srs) |
| [`mullvad-social.srs`](https://raw.githubusercontent.com/mullvad/dns-blocklists/main/output/relay/relay_social.txt) | Mullvad: Social media domains. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/mullvad-social.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/mullvad-social.srs) |
| [`no-google.srs`](https://raw.githubusercontent.com/nickspaargaren/no-google/master/pihole-google-adguard.txt) | No Google. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/no-google.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/no-google.srs) |
| [`oisd-nsfw-small.srs`](https://nsfw-small.oisd.nl/) | OISD NSFW Small: Lightweight adult content. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/oisd-nsfw-small.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/oisd-nsfw-small.srs) |
| [`oisd-nsfw.srs`](https://nsfw.oisd.nl/) | OISD NSFW: Adult content. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/oisd-nsfw.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/oisd-nsfw.srs) |
| [`shadowwhisperer-dating.srs`](https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Dating) | ShadowWhisperer Dating List. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/shadowwhisperer-dating.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/shadowwhisperer-dating.srs) |
| [`smart-tv.srs`](https://raw.githubusercontent.com/Perflyst/PiHoleBlocklist/master/SmartTV-AGH.txt) | Smart TV Blocklist. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/smart-tv.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/smart-tv.srs) |
| [`windows-spy-blocker.srs`](https://raw.githubusercontent.com/crazy-max/WindowsSpyBlocker/master/data/hosts/spy.txt) | WindowsSpyBlocker: Windows telemetry. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/windows-spy-blocker.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/windows-spy-blocker.srs) |

### ✅ Allowlists (allow only)
| Rule set | Description | Download |
| :--- | :--- | :--- |
| [`hagezi-allowlist-referral.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/whitelist-referral.txt) | HaGeZi: Referral allowlist. Use only in an allow rule. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-allowlist-referral.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-allowlist-referral.srs) |
| [`hagezi-allowlist-referral-native.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/whitelist-referral-native.txt) | HaGeZi: Referral exceptions for the native list. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-allowlist-referral-native.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-allowlist-referral-native.srs) |
| [`hagezi-allowlist-url-shortener.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/whitelist-urlshortener.txt) | HaGeZi: Allow link shorteners. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-allowlist-url-shortener.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-allowlist-url-shortener.srs) |
| [`hagezi-allowlist-tlds.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/spam-tlds-adblock-allow.txt) | HaGeZi: Exceptions for the aggressive suffix list. | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-allowlist-tlds.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-allowlist-tlds.srs) |

## Usage in sing-box

- **General filtering**. Pick one HaGeZi tier such as Normal or Pro++. Use Mini on memory-constrained devices. For Chinese sites, consider AdRules, anti-AD, 217heidai or 10007. They overlap.
- **Threat intelligence**. Add TIF alongside a general list if needed. For TIF and gambling filters, choose one size per family (full, Medium or Mini). URLhaus adds malware distribution domains.
- **Domain suffixes**. Choose one variant. `hagezi-abused-tlds-adblock` lists suffixes without exceptions. `hagezi-abused-tlds-aggressive` covers entire suffixes. Exclude `hagezi-allowlist-tlds` from that rule to honor the published exceptions.
- **Allowlists**. The `hagezi-allowlist-*` files are positive matchers for allowing or excluding domains. Never apply `reject` directly to them. Scope exceptions to their corresponding block rule to preserve other checks. `hagezi-referral-native` and its matching allowlist cover the same domains for opposite purposes.

Merge this DNS filtering example into a sing-box 1.14 configuration that sends DNS queries to sing-box. The empty `http_client` uses default dial settings.

```json
{
  "dns": {
    "rules": [
      {
        "rule_set": "geosite-hagezi",
        "action": "reject"
      }
    ]
  },
  "route": {
    "rule_set": [
      {
        "tag": "geosite-hagezi",
        "type": "remote",
        "format": "binary",
        "url": "https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-normal.srs",
        "http_client": {}
      }
    ]
  }
}
```

For connection blocking, keep the same `route.rule_set` and add this entry to `route.rules`. The destination domain must be available at routing time.

```json
{
  "rule_set": "geosite-hagezi",
  "action": "reject"
}
```

Remove `http_client` on clients before 1.14. Version 1.11.4 loaded these SRS v2 files, but wildcard behavior can differ. For example, the older client missed `example.actor`. We recommend 1.14.11.

## Automation

Scheduled daily at 02:00 UTC, subject to GitHub queue delays. [Status](../../raw/rule-set/status.json) records each last successful UTC date, counts and errors. Failed downloads, invalid or empty results and output drops above 30% retain the previous file. Publication stops if all conversions fail or a fallback is missing.

[Release statistics](../../releases/latest) cover successful updates only. Source excludes blanks, comments, headers and RPZ IP records. Output counts standard domain entries or accepted filter lines including exceptions. It does not count unique domains.

Edit [rules.tsv](rules.tsv) for sources, descriptions and individual drop thresholds. Run `python3 docs.py` to refresh both READMEs. CI flags newer stable versions. Test compatibility and update the version and both SHA256 digests in `update.sh` when upgrading.

## Manual Build

Requires Linux amd64 or arm64, Bash, Python 3.9+, curl, tar and sha256sum.

1.  Clone this repository.
2.  Run the update script:
    ```bash
    chmod +x update.sh
    ./update.sh
    ```
3.  The converted `.srs` files will be in the `rule-set/` directory.

## Credits

-   **Blocklists:**
    -   [10007 Auto](https://github.com/lingeringsound/10007_auto)
    -   [217heidai AdBlock DNS Filters](https://github.com/217heidai/adblockfilters)
    -   [1Hosts](https://github.com/badmojr/1Hosts)
    -   [ABPVN](https://abpvn.com/)
    -   [ABPindo](https://github.com/ABPindo/indonesianadblockrules)
    -   [AdAway](https://github.com/AdAway/adaway.github.io)
    -   [AdGuard DNS Filter](https://github.com/AdguardTeam/AdGuardSDNSFilter)
    -   [AdGuard HostlistsRegistry](https://github.com/AdguardTeam/HostlistsRegistry) / [URLhaus](https://urlhaus.abuse.ch/)
    -   [AdRules](https://github.com/Cats-Team/AdRules)
    -   [anti-AD](https://github.com/privacy-protection-tools/anti-AD)
    -   [AW Avenue Ads Rule](https://github.com/TG-Twilight/AWAvenue-Ads-Rule)
    -   [Big List of Hacked Malware Web Sites](https://github.com/mitchellkrogza/The-Big-List-of-Hacked-Malware-Web-Sites)
    -   [CERT Polska](https://cert.pl/)
    -   [Dan Pollock](https://someonewhocares.org/hosts/)
    -   [Dandelion Sprout](https://github.com/DandelionSprout/adfilt)
    -   [Disconnect](https://disconnect.me/)
    -   [EasyList Hebrew](https://github.com/easylist/EasyListHebrew)
    -   [Frellwit's Swedish Hosts](https://github.com/lassekongo83/Frellwits-filter-lists)
    -   [Frogeye](https://hostfiles.frogeye.fr/)
    -   [Goodbye Ads](https://github.com/jerryn70/GoodbyeAds)
    -   [HaGeZi's DNS Blocklists](https://github.com/hagezi/dns-blocklists)
    -   [Hufilter](https://github.com/hufilter/hufilter)
    -   [List-KR](https://github.com/List-KR/List-KR)
    -   [Macedonian Pi-hole Blocklist](https://github.com/cchevy/macedonian-pi-hole-blocklist)
    -   [Mullvad DNS Blocklists](https://github.com/mullvad/dns-blocklists)
    -   [No Google](https://github.com/nickspaargaren/no-google)
    -   [NoCoin](https://github.com/hoshsadiq/adblock-nocoin-list)
    -   [OISD](https://oisd.nl/)
    -   [Perflyst (Smart TV)](https://github.com/Perflyst/PiHoleBlocklist)
    -   [PersianBlocker](https://github.com/MasterKia/PersianBlocker)
    -   [Peter Lowe](https://pgl.yoyo.org/adservers/)
    -   [Phishing Army](https://phishing.army/)
    -   [Polish filters for Pi-hole](https://github.com/MajkiIT/polish-ads-filter)
    -   [Scam Blocklist](https://github.com/durablenapkin/scamblocklist)
    -   [ShadowWhisperer](https://github.com/ShadowWhisperer/BlockLists)
    -   [Stalkerware Indicators](https://github.com/AssoEchap/stalkerware-indicators)
    -   [Steven Black](https://github.com/StevenBlack/hosts)
    -   [Turk Adlist](https://github.com/bkrucarci/turk-adlist)
    -   [Turkish Ad Hosts](https://github.com/symbuzzer/Turkish-Ad-Hosts)
    -   [uBlock Origin](https://github.com/uBlockOrigin/uAssets)
    -   [URLHaus](https://urlhaus.abuse.ch/)
    -   [WindowsSpyBlocker](https://github.com/crazy-max/WindowsSpyBlocker)
    -   [YouList](https://github.com/yous/YousList)
-   **Tool:** [Sing-box](https://github.com/SagerNet/sing-box)