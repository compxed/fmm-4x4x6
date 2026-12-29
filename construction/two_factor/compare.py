"""Recompute the complete closure up to dimension 32 for the comparison data."""
import csv
import json
import io
from pathlib import Path
from closure import key, name, close, diff, shapes

root = Path(__file__).resolve().parent
with (root/'comparison.csv').open() as f:
    data = {key(r['format']):r for r in csv.DictReader(f)}
if set(data) != set(shapes):
    raise ValueError('Incomplete comparison')
def values(field):
    return {t:int(x[field]) for t,x in data.items() if x[field]}

base = close(values('Lille'), values('MMC_Q'), values('GitHub'))[0]
after, why = close(base, {(4,4,16):184})
improvements = diff(base,after)
# Later releases retain these coefficients for reproducibility.
import sys
sys.path.insert(0,str(root.parents[1]))
from verify import TWO_FACTOR
published = {(m,k,n):r for m,k,n,r in TWO_FACTOR}
if len(improvements) != 5 or any(published.get(t) != b for t, (a, b) in improvements.items()):
    raise ValueError('Two-factor counts and comparison disagree')
with io.StringIO() as f:
    w = csv.writer(f,lineterminator='\n')
    w.writerow(['format','Lille','MMC_Q','GitHub','baseline','products','saved','status','equations','method'])
    for t,(a,b) in improvements.items():
        row=data[t]
        status='updated' if row['GitHub'] else 'new'
        w.writerow([name(t),row['Lille'],row['MMC_Q'],row['GitHub'],a,b,a-b,
                    status,(t[0]*t[1]*t[2])**2,why.get(t,'given')])
        print(name(t),a,'->',b,status)
    if f.getvalue() != (root/'results.csv').read_text():
        raise ValueError('Recomputed comparison differs from results.csv')
print(len(shapes),'formats,',len(improvements),'improvements.')
