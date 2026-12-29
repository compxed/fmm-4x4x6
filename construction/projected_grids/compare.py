"""Reproduce the counts from comparison.csv. Only four named formats are tested beyond 32."""
import csv
from pathlib import Path
import sys
from math import prod
from closure import key, name, close, diff
import io
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from verify import PROJECTED as TARGETS, mmc_filename

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from comparisons import with_reference

with (root/'comparison.csv').open() as f:
    data = {key(r['format']):r for r in csv.DictReader(f)}

def values(field):
    return {t:int(x[field]) for t,x in data.items() if x[field]}

main = {(4,4,16):182,(4,4,15):175,(4,5,25):350,(4,5,24):342,
        (3,8,27):462,(3,8,26):452}
outside = {(4,6,36):592,(4,6,35):583,(4,6,34):573,(4,6,33):562}
base = close(values('Lille'), values('MMC_Q'), values('GitHub'), values('earlier_audit'))[0]
after, why = close(base,main,outside)
improvements = {t:(a,b) for t,(a,b) in diff(base,after).items() if max(t)<=32 or t in outside}
# Later schemes replace 15 of these entries in the live MMC index.
# Recover the original release from its verifier specifications and plans.
with (root/'results.csv').open() as f:
    published = {key(r['format']):r for r in csv.DictReader(f)}
if {(m,k,n):r for m,k,n,r in TARGETS} != {t:b for t,(a,b) in improvements.items()}:
    raise ValueError('Verifier and comparison disagree')
with io.StringIO() as f:
    w = csv.writer(f,lineterminator='\n')
    w.writerow(['format','Lille','MMC_Q','GitHub','baseline','products','saved','status','equations',
                'denominator_lcm','method','file'])
    for t,(a,b) in sorted(improvements.items()):
        row = data.get(t,{})
        status = 'updated' if row.get('GitHub') else 'new'
        item = published[t]
        w.writerow([name(t),row.get('Lille',''),row.get('MMC_Q',''),row.get('GitHub',''),a,b,a-b,
                    status,prod(t)**2,TARGETS[t+(b,)],item['method'],'schemes/'+mmc_filename(*t,b)])
        print(name(t),a,'->',b,status)
    actual = list(csv.DictReader(io.StringIO(f.getvalue())))
    if actual != with_reference(root / 'results.csv', 'projected_grids'):
        raise ValueError('Recomputed counts differ from the saved data')
print('Up to 32:',len(improvements)-len(outside),'Beyond 32:',len(outside))
print('Updates:',sum(t in values('GitHub') for t in improvements),'of',len(improvements))
print('Distinct coefficient equations:',sum(prod(t)**2 for t in improvements))
print('Illustration:',name((2,8,8)),'reference',base[2,8,8], 'grid',97)
