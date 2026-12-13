# Booktabs Bench CLI

[简体中文](README.zh-CN.md) · [Use the free web tool](https://lsk12345.github.io/tools/csv-to-latex-booktabs.html) · [MIT](LICENSE)

Convert one CSV to a publication-ready LaTeX `tabular` fragment. No dependencies, network calls or data collection.

![CSV → LaTeX · One table per run](docs/preview.svg)

**[PaperFig & Booktabs Studio Pro GUI + Vector Plotter ($4.99) ↗](https://lsk12345.itch.io/paperfig-booktabs-studio)** · [11-in-1 all-access bundle ($19.99)](https://itch.io/s/233674/indie-creator-developer-toolkit-launch-bundle)

## Quick start

Use Python 3.9+ from the repository root.

```sh
python3 booktabs.py examples/bench.csv
python3 booktabs.py examples/bench.csv --align lcr -o result.tex
python3 -m unittest -v
```

Add `\usepackage{booktabs}` to your preamble. Insert the file with `\input{result.tex}` or paste the output into a table environment. Compare the [input](examples/bench.csv) with the [expected output](examples/bench.tex).

- Read UTF-8 from a path or stdin. Use a unique header, 2–40 columns and up to 2,000 records in 2 MiB.
- Quoted commas and multiline cells work. Whitespace collapses and LaTeX symbols are escaped. Use a suitable engine for Unicode.
- Default alignment is left, then right. Pass one `l`, `c` or `r` per column. Output files must be new.
- Exit codes are `0` for success and `2` for a usage or input error.

## Starter and Pro

| Feature | Starter | Pro ($4.99) |
| --- | --- | --- |
| CSV → booktabs | Yes | Yes |
| Workflow | One file or stdin | Offline GUI + batch CLI |
| Input | CSV | CSV, TSV, Markdown, JSON |
| Best / runner-up and baseline speedups | — | Automatic |
| Vector plots | — | SVG, 300 DPI PNG and Matplotlib scripts |
| Templates | — | Five LaTeX and plotting sets |

**[Get PaperFig & Booktabs Studio Pro GUI + Vector Plotter ($4.99)](https://lsk12345.itch.io/paperfig-booktabs-studio)**

The [MIT license](LICENSE) covers this repository. Store downloads use their respective licenses.

## Micky

[11-in-1 all-access bundle · ~~$58+~~ $19.99](https://itch.io/s/233674/indie-creator-developer-toolkit-launch-bundle) · [Free tools](https://lsk12345.github.io/tools/) · [itch.io](https://lsk12345.itch.io)

[TokenTrace & InferenceBench Studio Pro ($9.99)](https://lsk12345.itch.io/tokentrace-inferencebench-pro) · [LitMatrix & BibClean Studio Pro ($7.99)](https://lsk12345.itch.io/litmatrix-bibclean-studio) · [TableSnap & CiteClean MV3 Extension ($5.99)](https://lsk12345.itch.io/tablesnap-citeclean) · [i18nGuard JSON Localization QA ($3.99)](https://lsk12345.itch.io/i18nguard) · [Godot 4 Juicy 2D & UI 16 Shaders ($4.99)](https://lsk12345.itch.io/godot4-juicy-2d-ui-shaders) · [HyperUI & Arcade 120 SFX Suite ($4.99)](https://lsk12345.itch.io/hyperui-arcade-120-sfx) · [Porcelain Post 24 Studio SFX ($4.99)](https://lsk12345.itch.io/porcelain-post) · [Framebatch Offline Image Cropper ($3.99)](https://lsk12345.itch.io/framebatch) · [LaunchQA HTML Accessibility Audit ($2.99)](https://lsk12345.itch.io/launchqa)
