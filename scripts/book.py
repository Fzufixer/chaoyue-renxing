"""Offline reader for the supplied reflow edition. Python 3.8+."""
import argparse, bisect, json, re, sys, unicodedata
from pathlib import Path

root = Path(__file__).resolve().parents[1] / 'references'
meta = json.loads((root/'edition.json').read_text(encoding='utf8'))
toc = sorted(meta['toc'] + [[1,'封面',1],[1,'版权页',2],[1,'目录',8],[1,'推荐语及封底资料',261]],key=lambda x:x[2])

def norm(s):
    return re.sub(r'\s+', '', unicodedata.normalize('NFKC',s)).casefold()

def label(n):
    title = next(t for _,t,p in reversed(toc) if p<=n)
    return f'PDF {n} · {title}'

def main():
    parser=argparse.ArgumentParser(description='超越人性 · 重排版')
    parser.add_argument('mode',choices=['page','search','ideas','quotes','toc'])
    parser.add_argument('query',nargs='?',default='')
    parser.add_argument('-n','--limit',type=int,default=12,help='检索上限，0 显示全部')
    args=parser.parse_args()
    key=norm(args.query)
    if args.limit<0: parser.error('上限不能为负数')
    if args.mode in ('page','search','quotes'):
        index = root/'book.json'
        if not index.is_file():
            parser.error('请先使用 python scripts/import_book.py <PDF路径> 导入对应版本。')
        data = json.loads(index.read_text(encoding='utf8'))
        pages = data['pages']
    if args.mode=='page':
        m=re.fullmatch(r'(\d+)(?:[-–至](\d+))?',key)
        if not m: parser.error('请输入页码或范围，如 93 或 218-220')
        a,b=int(m[1]),int(m[2] or m[1])
        if not 1<=a<=b<=len(pages): parser.error(f'页码须在 1–{len(pages)} 内，起页不得超过末页')
        for n in range(a,b+1): print(label(n),pages[n-1],sep='\n')
        return
    if args.mode=='ideas':
        raw=(root/'ideas.md').read_text(encoding='utf8')
        items=re.split(r'(?m)(?=^## )',raw)
    elif args.mode=='toc':
        items=[label(n) for _,_,n in toc]
    elif args.mode=='quotes':
        items=[f'{label(n)} ｜{tag}｜「{s}」' for n,tag,s in data['quotes']]
    else:
        if not key: parser.error('请输入关键词或原句')
        chars=[]; ends=[]; offsets=[]
        for page in pages:
            for c in page:
                k=norm(c)
                if k:
                    offsets.extend([len(chars)]*len(k))
                    chars.append(c)
            ends.append(len(chars))
        raw=''.join(chars)
        hits=[]
        for match in re.finditer(re.escape(key),norm(raw)):
            a,b=offsets[match.start()],offsets[match.end()-1]
            i,j=bisect.bisect_right(ends,a),bisect.bisect_right(ends,b)
            loc=label(i+1)+(f' → {label(j+1)}' if j!=i else '')
            start=max(a-40,ends[i-1] if i else 0)
            hits.append(f'{loc}\n…{raw[start:a]}【{raw[a:b+1]}】{raw[b+1:min(b+51,ends[j])]}…')
        items=hits
        key=''
    rows=[s for s in items if key in norm(s)]
    if not rows:
        print('未找到匹配。可缩短关键词，或用 search 检索全文。')
        return
    shown=rows[:args.limit or None]
    print(*shown,sep='\n')
    if len(shown)<len(rows): print(f'显示 {len(shown)}/{len(rows)}，加 -n 0 查看全部')
if __name__=='__main__':
    if hasattr(sys.stdout,'reconfigure'): sys.stdout.reconfigure(encoding='utf8')
    main()
