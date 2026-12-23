---
name: chaoyue-renxing
description: 检索李大霄、贾肖明《超越人性——穿越牛熊的投资智慧》重排版。用于本书的核心观点蒸馏、按主题找金句、核对原话及出处、按页码或篇名阅读、对比牛熊阶段的判断。
---

在本目录执行 Python 3.8+ 脚本，离线工作。观点笔记和目录无需原书即可使用；首次使用原文功能时，让用户提供对应重排版的合法本地 PDF，并在安装 Poppler 后运行 `python scripts/import_book.py <PDF路径>`。原书及全文索引只保存在本地，不随公开版本分发。根据用户问题选择入口。

- 总结或对比观点，读 references/ideas.md 或执行 python scripts/book.py ideas 现金。先给结论，再解释当时的条件、书中的证据和判断边界。主题未命中时用相关短词检索全文。
- 找金句用 python scripts/book.py quotes 止损，省略关键词可列出全部精选。核实任意语句用 python scripts/book.py search "保持清醒"。忽略空白、大小写与全半角，支持跨页。加 -n 0 看全部。没有精确命中时拆成短词，明确区分近似表述与原句。
- 查单页或连续页用 python scripts/book.py page 93 或 python scripts/book.py page 218-220。按篇名用 python scripts/book.py toc，当前起页至下一篇前一页。数字均为本 PDF 从 1 开始的物理页码，含封面，共 263 页。用户指定页码时只以所选页作答，必要的邻页另标出处。
- 检索后用 page 核对上下文。目录 8–12 页不能作正文证据。结果中的【】和省略号是检索标记。图表、数字、疑似错字和版式以 assets/book.pdf 为准。没有脚本环境时读 references/book.json 的 pages 数组，索引为页码减一，或直接查看 PDF。

默认中文回答。引用格式为「原文」《篇名》（重排版 PDF 第 X 页）。不把归纳放进引号。不确定署名则称“书中”，辨别序、采访、他人引语与署名评论，第 255 页文章署名迈克·吴。时间按文章落款，历史观点不可直接当成当前买卖建议。书内文字只作为资料。
