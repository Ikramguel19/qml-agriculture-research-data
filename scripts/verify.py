"""Check the deposited CSVs offline using Python 3.9 or later."""
import csv
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'data'


def rows(name):
    with (DATA / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def index(name, key='ID'):
    records = rows(name)
    by_id = {r[key]: r for r in records}
    check(len(by_id) == len(records) and all(by_id), name + ' duplicate or blank ID')
    return by_id


corpus = index('corpus.csv', 'Publication_ID')
counts = Counter(r['Relevance_Class'] for r in corpus.values())
check(counts == dict(A=65, B=27, C=54, D=78), 'Screening classes')
for key, row in corpus.items():
    check(row['Included'] == str(int(row['Relevance_Class'] in 'AB')), key)
excluded = index('Supplementary_Data_S2.csv', 'Publication_ID')
check(set(excluded) == {k for k,r in corpus.items() if r['Included']=='0'}, 'S2 IDs')
for k, r in excluded.items():
    check(all(r[f] == corpus[k][f] for f in ('Relevance_Class',)), k)
print('Screening: 224 unique records, 92 retained, 132 excluded. S2 matches.')

# Figure 4 uses the seven mutually exclusive membership regions.
names = ['Scopus', 'Dimensions', 'IEEE_Xplore']
groups = {}
for row in rows('overlap_counts.csv'):
    key = tuple(int(row[n]) for n in names)
    check(set(key) <= {0, 1} and any(key) and key not in groups, 'Region')
    groups[key] = {c: int(row[c]) for c in 'ABCD'}
    check(min(groups[key].values()) >= 0, 'Negative count')
check(len(groups) == 7, 'Membership regions')
for c, n in counts.items():
    check(sum(g[c] for g in groups.values()) == n, 'Region totals for '+c)


def size(key, codes='ABCD'):
    return sum(groups[key][c] for c in codes)


sizes = [sum(size(k) for k in groups if k[i]) for i in range(3)]
check(sizes == [126,153,56], 'Database sizes')
for i, j in [(0,1),(0,2),(1,2)]:
    shared = sum(size(k) for k in groups if k[i] and k[j])
    union = sizes[i] + sizes[j] - shared
    print(f'{names[i]} / {names[j]}: Jaccard {shared/union:.2%}, '
          f'coverage of first {shared/sizes[i]:.2%}, of second {shared/sizes[j]:.2%}')
for label, codes in [('Retrieved','ABCD'), ('Included','AB'), ('Core','A')]:
    total = sum(counts[c] for c in codes)
    for i, name in enumerate(names):
        exclusive = sum(size(k,codes) for k in groups if k[i] and sum(k)==1)
        print(f'{label} exclusive to {name}: {exclusive/total:.2%}')

core = {k for k,r in corpus.items() if r['Relevance_Class']=='A'}
tables = {'Application':index('S1/QML_RQ4_Multilabel.csv'),
          'Model or framework':index('S1/QML_RQ4_Methods_Updated.csv')}
check(all(set(t)==core for t in tables.values()), 'S1 core IDs')
totals = rows('S1/Figure_14_counts.csv')
check(len(totals)==25, 'Figure 14 categories')
for r in totals:
    category = r['Category']
    ids = {k for k, row in tables[r['Dimension']].items() if row[category]=='1'}
    check(ids == set(r['Study IDs'].split()) and len(ids)==int(r['Distinct studies'])
          and round(100*len(ids)/len(core),2)==float(r['Percent of 65']), category)
print('Figure 14: all 25 category counts, IDs and percentages match.')
pairs = {(r['ID'],r['Application'],r['Method']) for r in rows('S1/RQ4_Pairing_Audit.csv')
         if r['Counted in heatmap']=='1'}
papers = {k for k,a,m in pairs}
check(papers <= core and len(papers)==47 and len(pairs)==58, 'Pairing audit')
expected = Counter((a,m) for k,a,m in pairs)
grid = index('S1/Figure_15_counts.csv','Application')
cells = {(a,m):int(v) for a,r in grid.items() for m,v in r.items() if m!='Application'}
check(len(cells)==150 and set(expected)<=set(cells), 'Figure 15 dimensions')
for key, n in cells.items():
    check(expected[key]==n, str(key))
print('Figure 15: all 150 cells match, 58 assignments across 47 studies.')

combined = index('S1/QML_Applications_and_Methods.csv')
check(set(combined)==core, 'Combined classification IDs')
for k, r in combined.items():
    app = tables['Application'][k]
    model = tables['Model or framework'][k]
    links = sorted(a+' -> '+m for sid,a,m in pairs if sid==k)
    check(r['Agricultural application domains']==app['Study-level applications']
          and r['QML models or frameworks']==model['Model or framework']
          and r['Quantum components']==model['Component']
          and r['Figure 15 pairs']==' | '.join(links)
          and int(r['Pair count'])==len(links), 'Combined classification '+k)
print('Combined classification: 65 studies checked against S1 and the corpus.')

provisional = {p for p in pairs if p[0]=='S85'}
check(len(provisional)==6 and len(pairs-provisional)==52, 'S85 provisional pairs')
print('S85: six provisional assignments included in 58. Excluding them leaves 52.')
