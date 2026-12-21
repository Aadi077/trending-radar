# 📈 Trending Radar

An archive of the fastest-rising **new** GitHub repositories (created in the last 7 days, ranked by stars), collected automatically by GitHub Actions.

**Last updated:** 2026-12-21 · **Days archived:** 75

## Today's top new repos

| # | Repo | ⭐ | Description |
|---|---|---|---|
| 1 | [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 38,408 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voice + screen agent for macOS... |
| 2 | [anthropics/rattle](https://github.com/anthropics/rattle) | 29,388 |  |
| 3 | [the-shop/mitnc](https://github.com/the-shop/mitnc) | 19,299 | MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for everyone except Anthropic, PBC |
| 4 | [jonathanmuller/NoModem](https://github.com/jonathanmuller/NoModem) | 9,403 | LTE on a $5 ESP32-S3: no modem chip, no SIM card. The Wi-Fi radio becomes a software-defined LTE ... |
| 5 | [saadkamal/opensky](https://github.com/saadkamal/opensky) | 7,033 | The best open-source alternative to OpenAI Skydive for macOS, Windows and Linux. Control your des... |
| 6 | [azakhary/humanoit](https://github.com/azakhary/humanoit) | 6,191 | Open-source 3D character editor for body and face sculpting, strand-based hair grooming, garment ... |
| 7 | [lymvista/DeskDive](https://github.com/lymvista/DeskDive) | 4,948 | Open-source ~10-14 MB Rust alternative to OpenAI Skydive for Linux, Windows & macOS. <6 ms captur... |
| 8 | [Bndrwe/bob](https://github.com/Bndrwe/bob) | 2,804 | 3D modeling, lighting and path tracing for AI agents. 194x faster than Blender on average across ... |
| 9 | [GuangYiDing/OPPO-Pad-Mini-macOS-Release](https://github.com/GuangYiDing/OPPO-Pad-Mini-macOS-Release) | 2,564 | Native macOS 27.3 on OPPO Pad Mini (OPD2515, 8.8-inch 2.5K 144Hz OLED) with iPadOS-grade touch UX... |
| 10 | [SirilLM/siri-llm](https://github.com/SirilLM/siri-llm) | 2,500 | Siri 大模型：把 Siri 的通用问答和画图改成你自己的大模型 |

More languages: [`data/2026/12/2026-12-21.md`](data/2026/12/2026-12-21.md)

## How it works

- [`scripts/snapshot.py`](scripts/snapshot.py) queries the GitHub search API (stdlib only, no dependencies).
- [`.github/workflows/daily.yml`](.github/workflows/daily.yml) runs it four or five days a week (scripts/schedule.py picks the days off) and commits the results.
- Raw JSON snapshots live in [`data/`](data) for anyone who wants to analyze trends over time.
