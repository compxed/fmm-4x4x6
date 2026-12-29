"""Recompute the finite comparison from local data, independently of the generator."""
from pathlib import Path
from closure import key, name, close, conv
import csv
import json

HERE = Path(__file__).resolve().parent


def read(name):
    return conv(json.loads((HERE / (name + '.json')).read_bytes()))


with (HERE.parents[1] / 'projected_grids' / 'comparison.csv').open() as f:
    data = {key(r['format']):r for r in csv.DictReader(f)}


def values(label):
    return {t:int(x[label]) for t,x in data.items() if x[label]}


from sys import path
path.insert(0, str(HERE.parents[1]))
from comparisons import with_reference

results = {key(r['format']):r for r in with_reference(HERE.parent / 'results.csv', 'quotients')}

repo = read('repo606')
lille, mmc = values('Lille'), values('MMC_Q')
witnesses = {t:int(row['products']) for t,row in results.items()}
direct = {t:r for t,r in witnesses.items() if results[t]['method'] != 'sum'}
base = close(lille, mmc, values('earlier_audit'), repo, read('external'), read('changelog'), read('putum'))[0]
after = close(base, direct)[0]
scope = {t for t in base if max(t)<=32 or (t[:2]==(4,7) and 37<=t[-1]<=49)}
changed = {t:after[t] for t in scope if after[t]<base[t]}
if len(repo)!=606 or changed!=witnesses or base[3,4,8]!=72:
    raise ValueError('inconsistent reference or scheme counts')
path.insert(0,str(HERE.parents[2]))
from verify import QUOTIENTS
if {(*t,r):int(results[t]['denominator_lcm']) for t,r in changed.items()} != QUOTIENTS:
    raise ValueError("specifications differ from verify.py")
for t,r in sorted(changed.items()):
    x = results[t]
    for label,ref in [('repo_606',repo),('Lille',lille),('MMC_Q',mmc),('baseline',base)]:
        if str(ref.get(t,'')) != x[label] or ref.get(t,r+1)<=r:
            raise ValueError((name(t),label,ref.get(t),r))
    if int(x['saved'])!=base[t]-r:
        raise ValueError(name(t))
print('Checked', len(changed), 'improvements against closure up to 52, restricted reporting scope.')
print('New to the repository',len(changed.keys()-repo.keys()),'reduced in the repository',len(changed.keys()&repo.keys()))
print('Covered by Lille and MMC',len(changed.keys()&lille.keys()&mmc.keys()))
print('Geometric',len(direct),'derived',len(changed)-len(direct))
print('Excluded 3x4x8',base[3,4,8],'4x6x28',base[4,6,28],'3x8x17',base[3,8,17])
