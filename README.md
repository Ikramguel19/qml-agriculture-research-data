# Quantum Machine Learning in Agriculture

Companion data for *Quantum Machine Learning in Agriculture: A Bibliometric and Science-Mapping Analysis of an Emerging Research Field*.

[Explore the application and method classifications](data/S1/QML_Applications_and_Methods.csv) for all 65 core studies. Each row lists one study's assigned domains, methods, components and the specific associations counted in Figure 10.

## Data guide

| File | Scope |
| --- | --- |
| [Screening decisions](data/corpus.csv) | 224 distinct study IDs, relevance classes and inclusion decisions |
| [Database overlap](data/overlap_counts.csv) | Counts by relevance class for the seven mutually exclusive combinations of retrieval databases used in Figure 3 |
| [Supplementary Data S1](data/S1/README.txt) | Multi-label coding tables, coding notes, pairing audit and counts for Figures 9 and 10 |
| [Supplementary Data S2](data/Supplementary_Data_S2.csv) | 132 exclusions by internal ID and relevance class |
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

Figure 9 uses 65 studies as the denominator for every category. A study may have multiple labels. For Figure 10, count distinct study, application and method combinations marked for inclusion. The 58 associations across 47 studies include six provisional associations from S85. Excluding those six leaves 52. The [pairing audit](data/S1/RQ4_Pairing_Audit.csv) records the decisions and caveats.

## Verify the tables

From the project folder, run the following command with Python 3.9 or later. No extra packages or internet connection are required.

```sh
python3 scripts/verify.py
```

The script checks screening totals and exclusions, prints Figure 3 comparisons, verifies the 25 categories in Figure 9 and all 150 cells in Figure 10, and checks the combined classification table. It reads the CSVs without modifying them.

## Data availability and limits

This release shares derived screening decisions, classifications and summary counts. To respect database redistribution restrictions, the original database exports, including the Dimensions export, are withheld. Publication titles, DOIs, years, source links, abstracts, authors, affiliations and publication-level database membership columns are omitted.

The internal IDs allow comparison across the supplied files. They do not provide a public crosswalk to the original publications. The files support numerical checks of the reported tables and figures. They do not independently reproduce the literature search, record matching, citation analysis, classification judgments or VOSviewer maps.
