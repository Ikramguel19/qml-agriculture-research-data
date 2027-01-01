# Supplementary Data S3
## Reference normalization and co-citation analysis of QML in agriculture

This supplement supports Sections 3.6.3 and 4.4, Figure 11 and Table 10. It contains coded data derived from the corrected corpus and the final VOSviewer exports. The original bibliographic files and reference strings are excluded.

### Reproduce the checks

From the repository root, run the following with Python 3.9 or later. Only the standard library is required.

```bash
python3 data/S3/verify_cocitation.py
```

The script reads files relative to its own location. It reconstructs the network from the coded lists, checks every exported edge and its weight, and verifies node metrics and the numeric columns of Table 10 by ID. It checks the exported cluster count. It does not repeat the original searches, validate bibliographic identities or recalculate the VOSviewer layout or clustering.

### From bibliographies to nodes

Of 92 publications, 84 supplied cited references. Preprocessing affected the References field in 31 records. The audit includes one final whitespace correction in addition to the 30 records in the initial correction log.

1. Parsing separated 47 concatenated strings into 108 parts. Publication years were recovered for 38 parts. Twenty-four undated parts were moved to the ends of their lists. Some may still be read together. The 2,980 parsed occurrences therefore reflect this processing convention.
2. Eleven repeated listings were removed within bibliographies. Matching used titles, first authors, years and DOI metadata where available. Uncertain matches were left separate.
3. The 237 rules comprise 112 carried forward, 90 additional variant rules and 35 DOI-based rules. These counts describe final mappings. Candidate matches may involve several variants and do not translate one-for-one into rules.
4. Each distinct document contributes once per standardized reference. Of 2,642 coded references, 190 occur in at least two documents. Full counting adds one unit to each unordered pair of retained works in each document citing both.

### File guide

| File | Contents |
|---|---|
| Reference_Normalization_Audit.csv | One row per document. The three SPLIT columns count output parts. DEDUP_REMOVED counts removed entries. The two FIXED columns count other corrections. |
| Reference_occurrences.csv | Document and variant codes after structural correction and deduplication, before applying the coded thesaurus. |
| Thesaurus_V3.txt | Tab-separated variant-to-target codes. Apply only to the supplied coded occurrences. Raw search and replacement text is omitted. |
| Rule_types.csv | Matching category for each source code. |
| CoCitation_Map.txt | VOSviewer node IDs, coded labels, coordinates, cluster assignments and weights. |
| CoCitation_Network.txt | Tab-separated node pairs and co-citation counts, without a header. |
| Table_10.csv | Eleven references with at least six local citations. The six-citation cutoff applies only to this table. |
| verify_cocitation.py | Offline verification script. |

Document codes beginning with P are local to S3 and cannot be joined to S1 or S2 by row number. Variant codes beginning with V identify normalized strings. The map and network use the same integer node IDs. Table 10 provides author and year labels for the leading references. Open the map and network together in VOSviewer to view the coded graph.

### Expected results

The graph has one connected component, nine exported clusters and 2,569 links. Of these, 706 pairs (27.48%) occur in two or more documents. The remaining 1,863 occur once. The sum of edge weights is 3,340 when each undirected link is counted once. Summing node total link strengths counts each link twice.
