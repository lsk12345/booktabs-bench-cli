# Booktabs Bench CLI

[English](README.md) · [免费在线使用](https://lsk12345.github.io/tools/csv-to-latex-booktabs.html) · [MIT](LICENSE)

把一个 CSV 转为可直接插入论文的 LaTeX 三线表。仅用 Python 标准库，离线运行，不采集数据。

![CSV → LaTeX · One table per run](docs/preview.svg)

**[PaperFig & Booktabs Studio Pro GUI + Vector Plotter ($4.99) ↗](https://lsk12345.itch.io/paperfig-booktabs-studio)** · [十一合一全套合集 ($19.99)](https://itch.io/s/233674/indie-creator-developer-toolkit-launch-bundle)

## 快速开始

在仓库根目录用 Python 3.9 或更高版本运行。

```sh
python3 booktabs.py examples/bench.csv
python3 booktabs.py examples/bench.csv --align lcr -o result.tex
python3 -m unittest -v
```

导言区加上 `\usepackage{booktabs}`，正文用 `\input{result.tex}` 引入。对照[示例数据](examples/bench.csv)和[预期结果](examples/bench.tex)。

- 支持 UTF-8 文件和标准输入。表头不重复，2 至 40 列，最多 2,000 条记录，文件上限 2 MiB。
- 支持引号内逗号与跨行单元格。合并空白并转义特殊符号，中文内容请使用合适的排版引擎。
- 默认首列靠左，其余靠右。也可按列传入 `l`、`c` 或 `r`。指定的新文件不会覆盖现有文件。
- 成功退出码为 `0`，用法或输入错误为 `2`。

## 基础版与专业版

| 功能 | 基础版 | Pro ($4.99) |
| --- | --- | --- |
| CSV 转三线表 | 支持 | 支持 |
| 工作流 | 单文件或标准输入 | 离线图形界面及批处理 CLI |
| 格式 | CSV | CSV、TSV、Markdown、JSON |
| 第一名加粗、第二名下划线与基线加速比 | — | 自动计算 |
| 绘图 | — | SVG、300 DPI PNG、Matplotlib 脚本 |
| 模板 | — | 五套排版与绘图模板 |

**[购买 PaperFig & Booktabs Studio Pro GUI + Vector Plotter ($4.99)](https://lsk12345.itch.io/paperfig-booktabs-studio)**

本仓库按 [MIT 许可](LICENSE) 发布。商店下载内容适用各自的许可。

## Micky

[十一合一全套合集 · ~~$58+~~ $19.99](https://itch.io/s/233674/indie-creator-developer-toolkit-launch-bundle) · [免费工具](https://lsk12345.github.io/tools/) · [itch.io](https://lsk12345.itch.io)

[TokenTrace & InferenceBench Studio Pro ($9.99)](https://lsk12345.itch.io/tokentrace-inferencebench-pro) · [LitMatrix & BibClean Studio Pro ($7.99)](https://lsk12345.itch.io/litmatrix-bibclean-studio) · [TableSnap & CiteClean MV3 Extension ($5.99)](https://lsk12345.itch.io/tablesnap-citeclean) · [i18nGuard JSON Localization QA ($3.99)](https://lsk12345.itch.io/i18nguard) · [Godot 4 Juicy 2D & UI 16 Shaders ($4.99)](https://lsk12345.itch.io/godot4-juicy-2d-ui-shaders) · [HyperUI & Arcade 120 SFX Suite ($4.99)](https://lsk12345.itch.io/hyperui-arcade-120-sfx) · [Porcelain Post 24 Studio SFX ($4.99)](https://lsk12345.itch.io/porcelain-post) · [Framebatch Offline Image Cropper ($3.99)](https://lsk12345.itch.io/framebatch) · [LaunchQA HTML Accessibility Audit ($2.99)](https://lsk12345.itch.io/launchqa)
