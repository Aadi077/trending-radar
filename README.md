# 📈 Trending Radar

An archive of the fastest-rising **new** GitHub repositories (created in the last 7 days, ranked by stars), collected automatically by GitHub Actions.

**Last updated:** 2026-12-31 · **Days archived:** 80

## Today's top new repos

| # | Repo | ⭐ | Description |
|---|---|---|---|
| 1 | [fursonek/smooth](https://github.com/fursonek/smooth) | 14,184 | A bar, home panel, Start and window switcher for Windows 11, written in Rust |
| 2 | [yetone/alma](https://github.com/yetone/alma) | 8,468 | AI agent harness and the GUI client for herdr on macOS, Windows, Linux, iPhone and Android |
| 3 | [anomalyco/bloodshot](https://github.com/anomalyco/bloodshot) | 8,411 | A code-first film studio written in Blood |
| 4 | [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser) | 5,867 | A headless browser written from scratch in Blood: HTML, Markdown, screenshots, Playwright, Puppet... |
| 5 | [zhinea/tinydroid](https://github.com/zhinea/tinydroid) | 4,322 | An entire Android emulator in 50 MB of RAM. Runs Android 11 apps in one process, without a virtua... |
| 6 | [everettjf/PocketNT](https://github.com/everettjf/PocketNT) | 4,229 | Run Windows programs on Android without a virtual machine: ARM64 natively, x64 and 32-bit x86 wit... |
| 7 | [DeadInternetStudios/wet-pixels](https://github.com/DeadInternetStudios/wet-pixels) | 3,708 | Pixel art, solved. With dynamic lighting. An AI agent skill and Python toolkit for any game engin... |
| 8 | [NarYuki/Droidmony](https://github.com/NarYuki/Droidmony) | 3,229 | HarmonyOS as an ordinary app on arm64 Android phones: no VM, no root |
| 9 | [constantterm/gln](https://github.com/constantterm/gln) | 2,923 |  |
| 10 | [rysana-os/ftlc](https://github.com/rysana-os/ftlc) | 2,257 | FTLC is a C and C++ compiler |

More languages: [`data/2026/12/2026-12-31.md`](data/2026/12/2026-12-31.md)

## How it works

- [`scripts/snapshot.py`](scripts/snapshot.py) queries the GitHub search API (stdlib only, no dependencies).
- [`.github/workflows/daily.yml`](.github/workflows/daily.yml) runs it four or five days a week (scripts/schedule.py picks the days off) and commits the results.
- Raw JSON snapshots live in [`data/`](data) for anyone who wants to analyze trends over time.
