# 📚 超越人性 · AI 投资研读 Skill

> 将李大霄、贾肖明《超越人性——穿越牛熊的投资智慧》重排版的阅读笔记、主题索引与本地全文检索结合起来。

[![Release](https://img.shields.io/github/v/release/Fzufixer/chaoyue-renxing)](https://github.com/Fzufixer/chaoyue-renxing/releases/latest)
[![Star](https://img.shields.io/github/stars/Fzufixer/chaoyue-renxing?style=social)](https://github.com/Fzufixer/chaoyue-renxing/stargazers)
[![Follow](https://img.shields.io/github/followers/Fzufixer?style=social)](https://github.com/Fzufixer)

**如果这个 Skill 对你有帮助，欢迎点个 ⭐ Star，并 [关注我的 GitHub](https://github.com/Fzufixer)。** 我会继续分享 AI × 金融、投研与自动化工具。

## 功能

| 功能 | 说明 |
|---|---|
| 核心观点蒸馏 | 七部分阅读笔记、市场情绪、估值、风险控制及复盘问题 |
| 精选金句 | 21 处主题定位，从本地 PDF 还原原文 |
| 全文检索 | 关键词或原句匹配，忽略空白和全半角差异，支持跨页 |
| 页码查询 | 支持单页、连续页及目录定位（263 页重排版的物理页码） |
| 观点对读 | 对照各阶段的历史市场环境，不把历史判断直接当作当前投资建议 |

## 快速开始

1. 在 [Releases](https://github.com/Fzufixer/chaoyue-renxing/releases/latest) 下载 `chaoyue-renxing-v1.0.1.zip` 并解压。
2. 将解压后的 `chaoyue-renxing` 文件夹导入支持 Agent Skills 的客户端，或通过 Python 3.8+ 在终端运行。
3. **完整版 Release 已附原书 PDF 和全文索引，解压即可使用全部功能，无需额外下载、安装 Poppler 或调用 API。** 若仅克隆源码、需要重建索引，可安装 Poppler（确保 `pdftotext` 在 PATH 中）并运行：

```bash
python scripts/import_book.py "/path/to/your/book.pdf"
```

导入会验证版本并本地生成全文索引，不需要 API、联网或上传文档。其他版本页码可能不同，导入时会明确拒绝不匹配的文件。

### 可以直接向 AI 提问

- 用 $chaoyue-renxing 整理书中关于风险控制的核心观点。
- 查找有关现金、估值和止损的原文，标明页码。
- 对照 PDF 第 93 页和第 149 页，解释作者的判断为何改变。
- 根据书中观点设计一份投资决策复盘清单。

### 命令行

```bash
python scripts/book.py ideas 风险
python scripts/book.py toc
python scripts/book.py quotes 止损
python scripts/book.py search 估值
python scripts/book.py page 93
python scripts/book.py page 218-220
```

## 来源与边界

书籍为李大霄、贾肖明著《超越人性——穿越牛熊的投资智慧》，经济日报出版社，2010 年，ISBN 978-7-80257-110-5。项目为非官方研读辅助工具，书籍权利归原权利人；原书版权保留，发布者已确认该版本可随 Skill 公开分发；仓库不声明对原书的权利或其他再传播许可。笔记是学习归纳，不代表原文或投资建议。

## 支持项目

⭐ [Star 本项目](https://github.com/Fzufixer/chaoyue-renxing) · 👤 [Follow @Fzufixer](https://github.com/Fzufixer)

欢迎反馈使用体验或提出改进建议！
