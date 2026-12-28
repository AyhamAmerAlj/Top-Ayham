import json,pathlib
here=pathlib.Path(__file__).parent
exec((here/'base.py').read_text())
for f in ('more.py','big.py','big2.py','big3.py','emoji.py','rank.py'): exec((here/f).read_text())
exec((here/'synonyms.py').read_text())
out=(here/'app.html').read_text().replace('__SYN__',json.dumps(GROUPS,ensure_ascii=False)).replace('__MATCH__',(here/'match.js').read_text()).replace('__EXTRA__',(here/'extra.js').read_text()).replace('__LIA__',(here/'lia.js').read_text()).replace('__DATA__',json.dumps(P,ensure_ascii=False,separators=(',',':')))
(here.parent/'www'/'index.html').write_text(out)
print(len(P),'rounds',sum(r['c']=='f' for r in P),'football',sum(r['c']=='g' for r in P),'games',sum(len(r['a']) for r in P),'items')
