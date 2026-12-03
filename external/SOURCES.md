# External evaluation sources

Fetched 2026-11-26 with `git clone --depth 1` (shallow, no submodules, symlinks disabled, hooks disabled).
These repositories are **intentionally vulnerable and untrusted**. They are kept here as read-only text for
ground-truth labeling. Nothing in them has been installed, built, imported or executed. Do not run them.

| Repo (dir) | Upstream URL | Commit (HEAD) | Commit date | License | Working-tree size (excl. .git) | .git size |
|---|---|---|---|---|---|---|
| `BenchmarkJava/` | https://github.com/OWASP-Benchmark/BenchmarkJava | `10dfcc54ad02dcfcb358b0ba4a0fef8c919a6d17` | 2026-11-19 | GPL-2.0 (`LICENSE`) | 232 MB | 12 MB |
| `vulpy/` | https://github.com/fportantier/vulpy | `5249cc8b05a1c37f6b2f757b1cf16a509c327122` | 2020-09-14 | MIT (`LICENSE`, (c) 2019 Fabian Martinez Portantier) | 4.9 MB | 2.3 MB |
| `dvpwa/` | https://github.com/anxolerd/dvpwa | `4a8f4a43fafcc1b304f1b97d0f0a8dea755a7756` | 2026-11-09 | MIT-style (`LICENSE`, (c) 2017 Oleksandr Kovalchuk) | 1.9 MB | 1.1 MB |
| `pygoat/` | https://github.com/adeyosemanputra/pygoat | `2aa4cc14f251e4a780e94e200aed6b36a5b15c21` | 2026-11-01 | MIT (`LICENSE.md`, (c) 2020 pygoat) | 2.8 MB | 0.9 MB |
| `dvna/` | https://github.com/appsecco/dvna | `9ba473add536f66ac9007966acb2a775dd31277a` | 2023-11-08 | MIT (`LICENSE`, (c) 2023 Appsecco Ltd.) | 4.2 MB | 3.1 MB |

Notes
- OWASP Benchmark: the repo is still at the official `OWASP-Benchmark/BenchmarkJava` location; `pom.xml` declares
  version 1.2 and the ground-truth file used is `expectedresults-1.2.csv` (header: "Benchmark version: 1.2, 2016-06-1").
- Sizes are `du -sh` on the checkout (Windows/NTFS, so approximate).

## Docker image

| Image | Digest | Local size |
|---|---|---|
| `postgres:16-alpine` | `sha256:f2f98726820d0342055351c6e9d36e705f5bfffb3dd53ff556325114b08afb6d` | 419.6 MB (419,573,469 bytes) |

Pulled 2026-11-26 with `docker pull postgres:16-alpine` (Docker Desktop 4.97.0, engine 29.9.2 was already running).
