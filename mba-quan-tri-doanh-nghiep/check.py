import yaml,sys,math,collections
from statistics import NormalDist
d=yaml.safe_load(open(sys.argv[1]))
for k in ['id','name_vi','name_en','purpose','concepts','formulas','procedures']: assert d.get(k),k
ids=[f['id'] for f in d['formulas']]; assert len(ids)==len(set(ids))
fids=[x['id'] for x in d['frameworks']+d['procedures']]; assert len(fids)==len(set(fids))
for f in d['formulas']:
    for k in ['id','name_vi','name_en','expression_latex','expression_python','variables','when_to_use','why_it_works','example']: assert f.get(k),(f['id'],k)
    names=[v['symbol'] for v in f['variables']]; inp=f['example']['inputs']
    assert set(names)==set(inp),(f['id'],names,list(inp))
    ns=dict(inp); ns.update(sum=sum,zip=zip,sqrt=math.sqrt,NormalDist=NormalDist)
    r=eval(f['expression_python'],ns)
    print(f['id'],round(r,6),'|',f['example']['result'])
    assert not any(c in f['expression_latex'] for c in '\t\x0c\r\x08'),f['id']
print({k:len(v) for k,v in d.items() if isinstance(v,list)})
