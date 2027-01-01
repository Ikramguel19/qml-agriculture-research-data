"""Rebuild local citation counts and co-citation edges using coded occurrences."""
import csv
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t" if name.endswith(".txt") else ","))

def check(test, message):
    if not test:
        raise SystemExit("FAIL: " + message)

audit = read("Reference_Normalization_Audit.csv")
docs = {r["document"]: [] for r in audit}
check(len(docs) == len(audit) == 92 and sum(int(r["changed"]) for r in audit) == 31, "audit")
rules = read("Thesaurus_V3.txt")
t = {r["label"]: r["replace by"] for r in rules}
check(len(t) == len(rules) == 237 and not set(t).intersection(t.values()), "rule structure")
check({r["variant"] for r in read("Rule_types.csv")} == set(t), "rule index")
for r in read("Reference_occurrences.csv"):
    v = r["variant"]
    docs[r["document"]].append(t.get(v, v))
for r in audit:
    items = docs[r["document"]]
    check(len(items) == len(set(items)) == int(r["parsed_entries"]), r["document"])
freq = Counter(x for items in docs.values() for x in items)
check(sum(bool(l) for l in docs.values()) == 84 and sum(freq.values()) == 2980, "coverage")
nodes = read("CoCitation_Map.txt")
ids = {r["label"]: int(r["id"]) for r in nodes}
check(set(ids) == {x for x in freq if freq[x] >= 2}, "reference inclusion")
check(len(nodes) == len(set(ids.values())) == 190, "node IDs")
edges = Counter()
for items in docs.values():
    edges.update(combinations(sorted(ids[x] for x in items if x in ids), 2))
saved = {}
for line in (ROOT / "CoCitation_Network.txt").read_text().splitlines():
    a, b, w = map(int, line.split())
    pair = tuple(sorted((a, b)))
    check(pair not in saved, "duplicate link")
    saved[pair] = w
check(edges == saved, "exported link weights")
adj = defaultdict(set)
tls = Counter()
for (a, b), w in edges.items():
    adj[a].add(b)
    adj[b].add(a)
    tls.update({a:w, b:w})
seen = set()
stack = [next(iter(ids.values()))]
while stack:
    i = stack.pop()
    if i not in seen:
        seen.add(i)
        stack.extend(adj[i] - seen)
check(seen == set(ids.values()), "connectivity")
table = {}
for r in nodes:
    i = int(r["id"])
    metrics = (freq[r["label"]], len(adj[i]), tls[i])
    check(metrics == tuple(int(r["weight<" + k + ">"]) for k in ("Citations","Links","Total link strength")), str(i))
    if metrics[0] >= 6:
        table[i] = metrics
check(table == {int(r["id"]):tuple(int(r[k]) for k in ("local_citations","links","TLS")) for r in read("Table_10.csv")}, "Table 10")
repeated = sum(w >= 2 for w in edges.values())
check((len(edges), sum(edges.values()), repeated) == (2569,3340,706), "summary")
check(len({r["cluster"] for r in nodes}) == 9, "exported cluster count")
print("PASS | 84/92 bibliographies | 190 references | 1 component | 9 exported clusters")
print(f"{len(edges)} links | sum of edge weights {sum(edges.values())} | {repeated} recurrent pairs ({100*repeated/len(edges):.2f}%)")
print(f"Table 10: {len(table)} rows verified by node ID. Link weights: {dict(sorted(Counter(edges.values()).items()))}")
