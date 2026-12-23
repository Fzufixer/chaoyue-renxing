"""Build a private search index from your own copy of the matching PDF."""
import argparse
import hashlib
import json
import shutil
import subprocess
from pathlib import Path
from book import norm

ROOT = Path(__file__).resolve().parents[1]
META = json.loads((ROOT / "references/edition.json").read_text(encoding="utf8"))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    source = args.pdf.resolve()
    if not source.is_file():
        parser.error("PDF 不存在")
    if hashlib.sha256(source.read_bytes()).hexdigest() != META["edition_sha256"]:
        parser.error("PDF 与本 Skill 索引对应的重排版不一致；请使用对应版本，避免页码和金句错位。")
    exe = shutil.which("pdftotext")
    if not exe:
        parser.error("请先安装 Poppler，并将 pdftotext 加入 PATH")
    result = subprocess.run([exe, "-enc", "UTF-8", str(source), "-"], check=True, stdout=subprocess.PIPE)
    pages = result.stdout.decode("utf8").split("\f")
    if not pages[-1].strip():
        pages.pop()
    if len(pages) != META["page_count"]:
        parser.error("抽取页数不匹配")
    quotes = []
    for p, tag, start, length in META["quote_locators"]:
        chars = []
        offsets = []
        for c in pages[p-1]:
            k = norm(c)
            if k:
                offsets.extend([len(chars)] * len(k))
                chars.append(c)
        if start + length > len(offsets):
            parser.error("金句定位失败")
        quotes.append([p, tag, "".join(chars[offsets[start]:offsets[start+length-1]+1])])
    target = ROOT / "assets/book.pdf"
    if source != target.resolve():
        shutil.copyfile(source, target)
    index = ROOT / "references/book.json"
    temp = index.with_suffix(".tmp")
    temp.write_text(json.dumps({"pages": pages, "toc": META["toc"], "quotes": quotes}, ensure_ascii=False), encoding="utf8")
    temp.replace(index)
    print(f"导入完成：{len(pages)} 页、{len(quotes)} 条精选定位。本地文件不会自动上传。")

if __name__ == "__main__":
    main()
