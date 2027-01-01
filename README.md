# Quantum Machine Learning in Agriculture

Companion data for *Quantum Machine Learning in Agriculture: A Bibliometric and Science-Mapping Analysis of an Emerging Research Field*.

[Explore the application and method classifications](data/S1/QML_Applications_and_Methods.csv) for all 65 core studies. Each row lists one study's assigned domains, methods, components and the specific associations counted in Figure 15.

## Data guide

| File | Scope |
| --- | --- |
| [Screening decisions](data/corpus.csv) | 224 distinct study IDs, relevance classes and inclusion decisions |
| [Database overlap](data/overlap_counts.csv) | Counts by relevance class for the seven mutually exclusive combinations of retrieval databases used in Figure 4 |
| [Supplementary Data S1](data/S1/README.txt) | Multi-label coding tables, coding notes, pairing audit and counts for Figures 14 and 15 |
| [Supplementary Data S2](data/Supplementary_Data_S2.csv) | 132 exclusions by internal ID and relevance class |
| [Supplementary Data S3](data/S3/README.md) | Reference normalization, coded co-citation data, Figure 11 and Table 10 |
| [Verification script](scripts/verify.py) | Offline checks and database comparisons |

### Screening and overlap

Join the screening and exclusion files on Publication_ID, which corresponds to ID in S1. These are study-specific identifiers. The Included column uses 1 for retained records and 0 for excluded records.

| Class | Interpretation | Count |
| --- | --- | ---: |
| A | Core studies retained for bibliometrics and application coding | 65 |
| B | Related studies retained for bibliometrics | 27 |
| C | Excluded for peripheral relevance | 54 |
| D | Excluded as irrelevant or search noise | 78 |

In the aggregate overlap table, 1 indicates retrieval by the named database and 0 indicates absence from its search results. Each study contributes to one row. The A, B, C and D columns give counts. Use all classes for retrieval, A and B for the final corpus, and A for the core corpus. The verification script computes the Jaccard coefficient, directional coverage and the proportion lost on removal of each database.

### Classification

Figure 14 uses 65 studies as the denominator for every category. A study may have multiple labels. For Figure 15, count distinct study, application and method combinations marked for inclusion. The 58 associations across 47 studies include six provisional associations from S85. Excluding those six leaves 52. The [pairing audit](data/S1/RQ4_Pairing_Audit.csv) records the decisions and caveats.

### Co-citation analysis

Of the 92 included publications, 84 provided bibliographies. Each retained reference appears in at least two publications. The [coded map](data/S3/CoCitation_Map.txt) and [weighted network](data/S3/CoCitation_Network.txt) represent 190 cited references and 2,569 links in nine clusters. Of these links, 706 recur in at least two publications. [Table 10](data/S3/Table_10.csv) lists the 11 references cited by at least six publications.

## Run the checks

Run these commands from the repository root with Python 3.9 or later. Both scripts work offline using the standard library and leave the data unchanged.

```sh
python3 scripts/verify.py
python3 data/S3/verify_cocitation.py
```

The [first script](scripts/verify.py) checks screening and S2, prints the database comparisons for Figure 4 and verifies 25 category counts and 150 application–method cells for Figures 14 and 15. The [second script](data/S3/verify_cocitation.py) reconstructs co-citation links from coded occurrences, checks every edge weight and verifies the numerical values in Table 10. It checks the exported cluster count without rerunning clustering.

## Scope and limits

Original database exports and raw bibliographies are excluded. S3 uses separate document codes that cannot be joined directly to S1 or S2. Its thesaurus maps coded variants. Table 10 gives author names and years for the leading cited works. The supplied files support numerical verification. Repeating the searches, assessing the identity of matched references or reviewing classification judgments requires additional source material.
