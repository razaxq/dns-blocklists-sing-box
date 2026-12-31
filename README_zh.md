# Sing-box DNS 拦截规则集 (DNS Blocklists)

[![jsDelivr CDN 月请求量](https://img.shields.io/jsdelivr/gh/hm/razaxq/dns-blocklists-sing-box?label=jsDelivr&logo=jsdelivr)](https://www.jsdelivr.com/package/gh/razaxq/dns-blocklists-sing-box?tab=stats)

[中文说明](README_zh.md) | [English](README.md)

本项目自动将各种流行的 DNS 拦截列表 (AdGuard Home 格式) 转换为 **Sing-box Rule Set (`.srs`)** 格式。

> **分发分支已迁移至 `rule-set`。**
> 生成的 `.srs` 文件发布到孤立分支 [`rule-set`](../../tree/rule-set)（每次更新强制覆盖），`main` 分支不再承载规则文件，仓库体积保持最小。请更新已缓存的 URL：`@main/rule-set/<name>.srs` → `@rule-set/<name>.srs`。

## 可用规则集

以下规则集每天自动更新。所有文件均托管在 GitHub 上，并提供 jsDelivr CDN 加速下载。

### 🌟 HaGeZi 多用途规则
| 规则集 | 描述 | 下载 |
| :--- | :--- | :--- |
| [`hagezi-light.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/light.txt) | 基础保护，误报率低。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-light.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-light.srs) |
| [`hagezi-normal.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/multi.txt) | 推荐大多数用户使用。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-normal.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-normal.srs) |
| [`hagezi-pro.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/pro.txt) | 更好的保护，误报率稍高。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-pro.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-pro.srs) |
| [`hagezi-pro-mini.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/pro.mini.txt) | HaGeZi: Pro 精简版。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-pro-mini.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-pro-mini.srs) |
| [`hagezi-pro-plus.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/pro.plus.txt) | Pro 版本 + 更广泛的列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-pro-plus.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-pro-plus.srs) |
| [`hagezi-pro-plus-mini.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/pro.plus.mini.txt) | HaGeZi: Pro++ 精简版。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-pro-plus-mini.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-pro-plus-mini.srs) |
| [`hagezi-ultimate.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/ultimate.txt) | 最大程度的保护，适合高级用户。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-ultimate.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-ultimate.srs) |
| [`hagezi-ultimate-mini.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/ultimate.mini.txt) | HaGeZi: Ultimate 精简版。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-ultimate-mini.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-ultimate-mini.srs) |

### 📦 常规与广告
| 规则集 | 描述 | 下载 |
| :--- | :--- | :--- |
| [`1hosts-lite.srs`](https://cdn.jsdelivr.net/gh/badmojr/1Hosts@master/Lite/adblock.txt) | 1Hosts Lite: 轻量级，误报少。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/1hosts-lite.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/1hosts-lite.srs) |
| [`1hosts-xtra.srs`](https://cdn.jsdelivr.net/gh/badmojr/1Hosts@master/Xtra/adblock.txt) | 1Hosts Xtra: 强力保护。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/1hosts-xtra.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/1hosts-xtra.srs) |
| [`adaway.srs`](https://adaway.org/hosts.txt) | AdAway: 移动端 hosts 文件。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/adaway.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/adaway.srs) |
| [`adguard-dns-filter.srs`](https://adguardteam.github.io/AdGuardSDNSFilter/Filters/filter.txt) | AdGuard DNS Filter: 标准 AdGuard 保护。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/adguard-dns-filter.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/adguard-dns-filter.srs) |
| [`aw-avenue-ads.srs`](https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/main/AWAvenue-Ads-Rule.txt) | AW Avenue 广告规则。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/aw-avenue-ads.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/aw-avenue-ads.srs) |
| [`dan-pollock.srs`](https://someonewhocares.org/hosts/zero/hosts) | Dan Pollock 的列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/dan-pollock.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/dan-pollock.srs) |
| [`disconnect-ads.srs`](https://s3.amazonaws.com/lists.disconnect.me/simple_ad.txt) | Disconnect: 精选广告域名。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/disconnect-ads.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/disconnect-ads.srs) |
| [`frogeye-firstparty.srs`](https://hostfiles.frogeye.fr/firstparty-trackers-hosts.txt) | Frogeye: 第一方追踪器。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/frogeye-firstparty.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/frogeye-firstparty.srs) |
| [`goodbye-ads.srs`](https://raw.githubusercontent.com/jerryn70/GoodbyeAds/master/Hosts/GoodbyeAds.txt) | Goodbye Ads: 移动端/YouTube 重点。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/goodbye-ads.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/goodbye-ads.srs) |
| [`oisd-big.srs`](https://big.oisd.nl/) | OISD Big: 综合拦截列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/oisd-big.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/oisd-big.srs) |
| [`oisd-small.srs`](https://small.oisd.nl/) | OISD Small: 基础广告拦截。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/oisd-small.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/oisd-small.srs) |
| [`peter-lowe.srs`](https://pgl.yoyo.org/adservers/serverlist.php?hostformat=adblockplus&showintro=1&mimetype=plaintext) | Peter Lowe 的拦截列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/peter-lowe.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/peter-lowe.srs) |
| [`shadowwhisperer-tracking.srs`](https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Tracking) | ShadowWhisperer 跟踪列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/shadowwhisperer-tracking.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/shadowwhisperer-tracking.srs) |
| [`steven-black.srs`](https://raw.githubusercontent.com/StevenBlack/hosts/master/hosts) | Steven Black 的列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/steven-black.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/steven-black.srs) |

### 🛡️ 安全与隐私
| 规则集 | 描述 | 下载 |
| :--- | :--- | :--- |
| [`big-list-hacked-malware.srs`](https://raw.githubusercontent.com/mitchellkrogza/The-Big-List-of-Hacked-Malware-Web-Sites/master/hosts) | 被黑恶意软件网站大列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/big-list-hacked-malware.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/big-list-hacked-malware.srs) |
| [`dandelion-sprout-anti-malware.srs`](https://raw.githubusercontent.com/DandelionSprout/adfilt/master/Alternate%20versions%20Anti-Malware%20List/AntiMalwareAdGuardHome.txt) | Dandelion Sprout 的反恶意软件列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/dandelion-sprout-anti-malware.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/dandelion-sprout-anti-malware.srs) |
| [`hagezi-abused-tlds.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/spam-tlds.txt) | HaGeZi: 滥用最严重的顶级域名。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-abused-tlds.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-abused-tlds.srs) |
| [`hagezi-abused-tlds-aggressive.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/spam-tlds-adblock-aggressive.txt) | HaGeZi: 拦截清单内全部后缀，不保留例外，误拦风险高。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-abused-tlds-aggressive.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-abused-tlds-aggressive.srs) |
| [`hagezi-abused-tlds-adblock.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/spam-tlds-adblock.txt) | HaGeZi: 仅拦截不含例外的高风险域名后缀。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-abused-tlds-adblock.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-abused-tlds-adblock.srs) |
| [`hagezi-badware-hoster.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/hoster.txt) | HaGeZi: 恶意软件托管商。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-badware-hoster.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-badware-hoster.srs) |
| [`hagezi-bypass.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/doh-vpn-proxy-bypass.txt) | HaGeZi: DoH/VPN/代理绕过。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-bypass.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-bypass.srs) |
| [`hagezi-doh.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/doh.txt) | HaGeZi: DNS-over-HTTPS 服务器。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-doh.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-doh.srs) |
| [`hagezi-doh-top.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/doh.top.txt) | HaGeZi: 常用加密 DNS 服务。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-doh-top.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-doh-top.srs) |
| [`hagezi-dyndns.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/dyndns.txt) | HaGeZi: 动态 DNS (DynDNS)。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-dyndns.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-dyndns.srs) |
| [`hagezi-fake.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/fake.txt) | HaGeZi: 假冒商店与诈骗站点。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-fake.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-fake.srs) |
| [`hagezi-tif.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/tif.txt) | HaGeZi: 威胁情报源 (TIF)。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tif.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tif.srs) |
| [`hagezi-tif-medium.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/tif.medium.txt) | HaGeZi: 威胁情报中等版。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tif-medium.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tif-medium.srs) |
| [`hagezi-tif-mini.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/tif.mini.txt) | HaGeZi: 威胁情报精简版。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tif-mini.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tif-mini.srs) |
| [`hagezi-url-shortener.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/urlshortener.txt) | HaGeZi: 短链接拦截。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-url-shortener.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-url-shortener.srs) |
| [`mullvad-privacy.srs`](https://raw.githubusercontent.com/mullvad/dns-blocklists/main/output/relay/relay_privacy.txt) | Mullvad: 隐私/跟踪器域名。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/mullvad-privacy.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/mullvad-privacy.srs) |
| [`nocoin.srs`](https://raw.githubusercontent.com/hoshsadiq/adblock-nocoin-list/master/hosts.txt) | NoCoin 挖矿拦截列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/nocoin.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/nocoin.srs) |
| [`phishing-army.srs`](https://phishing.army/download/phishing_army_blocklist_extended.txt) | Phishing Army 钓鱼拦截。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/phishing-army.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/phishing-army.srs) |
| [`scam-blocklist.srs`](https://raw.githubusercontent.com/durablenapkin/scamblocklist/master/adguard.txt) | 诈骗网站拦截列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/scam-blocklist.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/scam-blocklist.srs) |
| [`security-phishing.srs`](https://malware-filter.gitlab.io/malware-filter/phishing-filter-agh.txt) | 钓鱼 URL 拦截列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/security-phishing.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/security-phishing.srs) |
| [`shadowwhisperer-malware.srs`](https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Malware) | ShadowWhisperer 恶意软件列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/shadowwhisperer-malware.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/shadowwhisperer-malware.srs) |
| [`shadowwhisperer-typo.srs`](https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Typo) | ShadowWhisperer 拼写仿冒网站，含失效域名。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/shadowwhisperer-typo.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/shadowwhisperer-typo.srs) |
| [`shadowwhisperer-scam.srs`](https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Scam) | ShadowWhisperer 诈骗网站。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/shadowwhisperer-scam.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/shadowwhisperer-scam.srs) |
| [`stalkerware.srs`](https://raw.githubusercontent.com/AssoEchap/stalkerware-indicators/master/generated/hosts) | 跟踪软件指标。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/stalkerware.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/stalkerware.srs) |
| [`ublock-badware.srs`](https://adguardteam.github.io/HostlistsRegistry/assets/filter_50.txt) | uBlock Origin: 恶意软件风险。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/ublock-badware.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/ublock-badware.srs) |
| [`urlhaus.srs`](https://adguardteam.github.io/HostlistsRegistry/assets/filter_11.txt) | AdGuard 整理的 URLhaus 恶意软件域名。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/urlhaus.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/urlhaus.srs) |

### 🌍 区域列表
| 规则集 | 描述 | 下载 |
| :--- | :--- | :--- |
| [`chn-adrules.srs`](https://raw.githubusercontent.com/Cats-Team/AdRules/main/dns.txt) | 🇨🇳 CHN: AdRules DNS 列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/chn-adrules.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/chn-adrules.srs) |
| [`chn-anti-ad.srs`](https://anti-ad.net/adguard.txt) | 🇨🇳 CHN: anti-AD。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/chn-anti-ad.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/chn-anti-ad.srs) |
| [`chn-10007.srs`](https://raw.githubusercontent.com/lingeringsound/10007_auto/master/adb.txt) | 10007 自动版，仅含可转换的 DNS 规则。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/chn-10007.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/chn-10007.srs) |
| [`chn-217heidai.srs`](https://raw.githubusercontent.com/217heidai/adblockfilters/dist/adblockdns.txt) | 217heidai 综合 DNS 广告过滤。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/chn-217heidai.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/chn-217heidai.srs) |
| [`hun-hufilter.srs`](https://cdn.jsdelivr.net/gh/hufilter/hufilter@gh-pages/hufilter-dns.txt) | 🇭🇺 HUN: Hufilter。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hun-hufilter.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hun-hufilter.srs) |
| [`idn-abpindo.srs`](https://raw.githubusercontent.com/ABPindo/indonesianadblockrules/master/subscriptions/aghome.txt) | 🇮🇩 IDN: ABPindo。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/idn-abpindo.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/idn-abpindo.srs) |
| [`irn-persianblocker.srs`](https://raw.githubusercontent.com/MasterKia/PersianBlocker/main/PersianBlockerHosts.txt) | 🇮🇷 IRN: PersianBlocker。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/irn-persianblocker.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/irn-persianblocker.srs) |
| [`isr-easylist-hebrew.srs`](https://raw.githubusercontent.com/easylist/EasyListHebrew/master/hosts.txt) | 🇮🇱 ISR: EasyList Hebrew。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/isr-easylist-hebrew.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/isr-easylist-hebrew.srs) |
| [`kor-list-kr.srs`](https://cdn.jsdelivr.net/gh/adguardteam/HostlistsRegistry@main/assets/filter_25.txt) | 🇰🇷 KOR: List-KR DNS (AdGuard HLR)。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/kor-list-kr.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/kor-list-kr.srs) |
| [`kor-youlist.srs`](https://raw.githubusercontent.com/yous/YousList/master/hosts.txt) | 🇰🇷 KOR: YouList。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/kor-youlist.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/kor-youlist.srs) |
| [`mkd-macedonian.srs`](https://raw.githubusercontent.com/cchevy/macedonian-pi-hole-blocklist/master/hosts.txt) | 🇲🇰 MKD: 马其顿拦截列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/mkd-macedonian.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/mkd-macedonian.srs) |
| [`nor-dandelion-sprout.srs`](https://raw.githubusercontent.com/DandelionSprout/adfilt/master/NorwegianExperimentalList%20alternate%20versions/NordicFiltersAdGuardHome.txt) | 🇳🇴 NOR: Dandelion Sprouts。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/nor-dandelion-sprout.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/nor-dandelion-sprout.srs) |
| [`pol-cert-polska.srs`](https://adguardteam.github.io/HostlistsRegistry/assets/filter_41.txt) | 🇵🇱 POL: CERT Polska 恶意域名。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/pol-cert-polska.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/pol-cert-polska.srs) |
| [`pol-filters.srs`](https://raw.githubusercontent.com/MajkiIT/polish-ads-filter/master/polish-pihole-filters/hostfile.txt) | 🇵🇱 POL: 波兰过滤器。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/pol-filters.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/pol-filters.srs) |
| [`swe-frellwits.srs`](https://raw.githubusercontent.com/lassekongo83/Frellwits-filter-lists/master/Frellwits-Swedish-Hosts-File.txt) | 🇸🇪 SWE: Frellwit 瑞典语 Hosts。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/swe-frellwits.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/swe-frellwits.srs) |
| [`tur-turkish-ad-hosts.srs`](https://raw.githubusercontent.com/symbuzzer/Turkish-Ad-Hosts/main/adguard/filter.txt) | 🇹🇷 TUR: 土耳其广告 Hosts。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/tur-turkish-ad-hosts.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/tur-turkish-ad-hosts.srs) |
| [`vnm-abpvn.srs`](https://abpvn.com/android/abpvn.txt) | 🇻🇳 VNM: ABPVN 列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/vnm-abpvn.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/vnm-abpvn.srs) |

### 🔧 特定与其他
| 规则集 | 描述 | 下载 |
| :--- | :--- | :--- |
| [`dandelion-sprout-push.srs`](https://raw.githubusercontent.com/DandelionSprout/adfilt/master/AdGuard%20Home%20Compilation%20List/AdGuardHomeCompilationList-Notifications.txt) | 拦截推送通知。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/dandelion-sprout-push.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/dandelion-sprout-push.srs) |
| [`hagezi-anti-piracy.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/anti.piracy.txt) | HaGeZi: 反盗版。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-anti-piracy.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-anti-piracy.srs) |
| [`hagezi-gambling.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/gambling.txt) | HaGeZi: 赌博网站。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-gambling.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-gambling.srs) |
| [`hagezi-gambling-medium.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/gambling.medium.txt) | HaGeZi: 赌博网站中等版。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-gambling-medium.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-gambling-medium.srs) |
| [`hagezi-gambling-mini.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/gambling.mini.txt) | HaGeZi: 赌博网站精简版。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-gambling-mini.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-gambling-mini.srs) |
| [`hagezi-nsfw.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/nsfw.txt) | HaGeZi: 成人内容。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-nsfw.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-nsfw.srs) |
| [`hagezi-popup-ads.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/popupads.txt) | HaGeZi: 弹窗广告。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-popup-ads.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-popup-ads.srs) |
| [`hagezi-referral-native.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/blocklist-referral-native.txt) | HaGeZi: 拦截推广跳转链接，可能导致链接打不开。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-referral-native.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-referral-native.srs) |
| [`hagezi-safesearch.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/nosafesearch.txt) | HaGeZi: 强制安全搜索。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-safesearch.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-safesearch.srs) |
| [`hagezi-social.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/social.txt) | HaGeZi: 社交媒体域名。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-social.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-social.srs) |
| [`hagezi-tracker-amazon.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.amazon.txt) | HaGeZi: 亚马逊追踪器。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-amazon.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-amazon.srs) |
| [`hagezi-tracker-apple.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.apple.txt) | HaGeZi: Apple 跟踪器。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-apple.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-apple.srs) |
| [`hagezi-tracker-huawei.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.huawei.txt) | HaGeZi: 华为追踪器。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-huawei.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-huawei.srs) |
| [`hagezi-tracker-lg-webos.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.lgwebos.txt) | HaGeZi: LG webOS 追踪器。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-lg-webos.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-lg-webos.srs) |
| [`hagezi-tracker-oppo-realme.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.oppo-realme.txt) | HaGeZi: OPPO/Realme 跟踪器。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-oppo-realme.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-oppo-realme.srs) |
| [`hagezi-tracker-roku.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.roku.txt) | HaGeZi: Roku 追踪器。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-roku.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-roku.srs) |
| [`hagezi-tracker-samsung.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.samsung.txt) | HaGeZi: Samsung 跟踪器。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-samsung.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-samsung.srs) |
| [`hagezi-tracker-tiktok.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.tiktok.txt) | HaGeZi: TikTok 追踪器。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-tiktok.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-tiktok.srs) |
| [`hagezi-tracker-tiktok-extended.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.tiktok.extended.txt) | HaGeZi: TikTok 扩展追踪规则。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-tiktok-extended.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-tiktok-extended.srs) |
| [`hagezi-tracker-vivo.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.vivo.txt) | HaGeZi: Vivo 跟踪器。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-vivo.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-vivo.srs) |
| [`hagezi-tracker-windows.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.winoffice.txt) | HaGeZi: Windows/Office 跟踪器。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-windows.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-windows.srs) |
| [`hagezi-tracker-xiaomi.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/native.xiaomi.txt) | HaGeZi: Xiaomi 跟踪器。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-tracker-xiaomi.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-tracker-xiaomi.srs) |
| [`mullvad-social.srs`](https://raw.githubusercontent.com/mullvad/dns-blocklists/main/output/relay/relay_social.txt) | Mullvad: 社交媒体域名。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/mullvad-social.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/mullvad-social.srs) |
| [`no-google.srs`](https://raw.githubusercontent.com/nickspaargaren/no-google/master/pihole-google-adguard.txt) | 去 Google 列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/no-google.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/no-google.srs) |
| [`oisd-nsfw-small.srs`](https://nsfw-small.oisd.nl/) | OISD NSFW Small: 轻量成人内容。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/oisd-nsfw-small.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/oisd-nsfw-small.srs) |
| [`oisd-nsfw.srs`](https://nsfw.oisd.nl/) | OISD NSFW: 成人内容。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/oisd-nsfw.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/oisd-nsfw.srs) |
| [`shadowwhisperer-dating.srs`](https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Dating) | ShadowWhisperer 约会网站列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/shadowwhisperer-dating.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/shadowwhisperer-dating.srs) |
| [`smart-tv.srs`](https://raw.githubusercontent.com/Perflyst/PiHoleBlocklist/master/SmartTV-AGH.txt) | 智能电视拦截列表。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/smart-tv.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/smart-tv.srs) |
| [`windows-spy-blocker.srs`](https://raw.githubusercontent.com/crazy-max/WindowsSpyBlocker/master/data/hosts/spy.txt) | WindowsSpyBlocker: Windows 遥测。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/windows-spy-blocker.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/windows-spy-blocker.srs) |

### ✅ 白名单（仅用于放行）
| 规则集 | 描述 | 下载 |
| :--- | :--- | :--- |
| [`hagezi-allowlist-referral.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/whitelist-referral.txt) | HaGeZi: 跳转域名白名单，仅用于放行。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-allowlist-referral.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-allowlist-referral.srs) |
| [`hagezi-allowlist-referral-native.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/whitelist-referral-native.txt) | HaGeZi: 原生跳转列表对应的放行域名。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-allowlist-referral-native.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-allowlist-referral-native.srs) |
| [`hagezi-allowlist-url-shortener.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/whitelist-urlshortener.txt) | HaGeZi: 放行短链接服务。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-allowlist-url-shortener.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-allowlist-url-shortener.srs) |
| [`hagezi-allowlist-tlds.srs`](https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/spam-tlds-adblock-allow.txt) | HaGeZi: 激进版后缀列表的放行例外。 | [CDN](https://cdn.jsdelivr.net/gh/razaxq/dns-blocklists-sing-box@rule-set/hagezi-allowlist-tlds.srs) · [Raw](https://raw.githubusercontent.com/razaxq/dns-blocklists-sing-box/rule-set/hagezi-allowlist-tlds.srs) |

## 在 sing-box 中使用

- **综合过滤**。HaGeZi 选一档即可，例如 Normal 或 Pro++。内存有限可选 Mini。中文网站可按需补充 AdRules、anti-AD、217heidai 或 10007，列表间有重叠。
- **威胁情报**。可在综合规则之外添加 TIF。TIF 和赌博过滤各自有完整、Medium 和 Mini 三档，同系列只选一份。URLhaus 用于补充恶意软件分发域名。
- **域名后缀**。`hagezi-abused-tlds-adblock` 只收录无需例外的后缀。`hagezi-abused-tlds-aggressive` 会拦截整个后缀，可从该规则中排除 `hagezi-allowlist-tlds`，减少误拦。两者选一即可。
- **白名单**。`hagezi-allowlist-*` 是正向匹配列表，仅用于放行或排除，切勿直接配合 `reject`。建议仅对相关拦截规则应用例外，避免绕过其他安全检查。`hagezi-referral-native` 与对应的跳转白名单匹配同一批域名，作用相反。

以下是 sing-box 1.14 的 DNS 拦截配置片段。合并到已有配置，确保 DNS 请求交给 sing-box 处理。空的 `http_client` 使用默认拨号设置。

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

要按连接拦截，请保留上面的 `route.rule_set`，将以下规则加入 `route.rules`。路由阶段需要能识别目标域名。

```json
{
  "rule_set": "geosite-hagezi",
  "action": "reject"
}
```

1.14 之前的客户端请移除 `http_client`。已测试 1.11.4 能加载这些 SRS v2 文件，但通配符行为可能不同，例如旧版未命中 `example.actor`。建议使用 1.14.11。

## 自动化

每天 02:00 UTC 计划运行，实际启动时间取决于 GitHub 排队情况。[状态清单](../../raw/rule-set/status.json) 记录每份规则最后成功日期、条目数及错误。下载或验证失败、输出为空或比上次成功减少超过 30% 时沿用旧文件。全部失败或缺少回退文件时停止发布。

[发布统计](../../releases/latest) 仅汇总成功项。Source 排除空行、注释、表头和 RPZ IP 记录。Output 为标准域名条目数或转换器接受的规则行数，包含例外，不能当成唯一域名数。

编辑 [rules.tsv](rules.tsv) 可调整来源、双语说明和单项降幅阈值。运行 `python3 docs.py` 同步两个 README。CI 检查新版并提示，升级前需验证兼容性并更新 `update.sh` 中的版本和两个 SHA256。

## 手动构建

需要 Linux amd64 或 arm64、Bash、Python 3.9+、curl、tar 和 sha256sum。

1.  克隆此仓库。
2.  运行更新脚本：
    ```bash
    chmod +x update.sh
    ./update.sh
    ```
3.  转换后的 `.srs` 文件将位于 `rule-set/` 目录中。

## 鸣谢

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
