# Colorectal cancer · From RNA changes to protein associations

Of the 100 leading differentially expressed genes, 86 mapped to human STRING proteins. At a score of 0.40, 41 proteins had a connection and 45 had none. Raising the threshold to 0.70 reduced the largest connected group from 11 proteins to four.

[Kim et al., Molecular Oncology](https://doi.org/10.1016/j.molonc.2014.06.016) · [GSE50760](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE50760) · [STRING 12.5 API](https://string-db.org/help/api/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Reproduce the study

From the repository root on macOS or Linux, run the following in a shell with Python 3.12 available.

```bash
cd examples/colorectal-cancer-network
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python reproduce.py
```

The verifier checks SHA-256 digests, rebuilds in a temporary directory without downloads, compares every result table with numeric tolerance and checks that PNG and SVG files render. To regenerate the working files in this directory, run `python run.py`.

## Inputs and provenance

[Data](data/) · [Input digests](inputs.json) · [Sources and usage terms](sources.json)

Functional associations, score >=400, no added nodes. Single preferred mapping per symbol. Retained identifiers and scores only. The frozen inputs include the ranked RNA table and selected fields from the two linked STRING queries.

## 1. Which proteins appear together?

Start with the [paired RNA study](https://github.com/Mehdi-Kn/RNAseq-Pipeline/tree/main/examples/colorectal-cancer). Its top 100 genes are ranked by adjusted P value, then raw P value and GeneID. We use the first STRING match per human symbol (species 9606) and allow no additional neighbors. Open the mapping audit before interpreting a network. BMAL2 maps to ARNTL2. Fourteen symbols had no returned match.

The diagram shows the largest connected group. Color comes from tumor versus normal RNA. An edge is evidence for a functional association in STRING, which can include indirect relationships. Neither protein abundance nor physical binding was measured in these tumors.

![Which proteins appear together?](results/figures/network.png)

[Open scalable figure](results/figures/network.svg)

## 2. How much depends on confidence?

Build an undirected graph on all 86 mapped proteins, including isolates. At 0.40 there are 37 edges. At 0.70 only 14 edges remain and 67 mapped proteins are isolated. A missing mapping means we could not test connectivity for that symbol. An isolate has a mapping but no qualifying partner in this list.

**Try it.** Find OTOP3 and UNC5C in the audit. They rank first and second for RNA evidence but have one and zero edges respectively at 0.40. Degree depends on the query list and database coverage. A network enrichment test would also need a defensible background drawn from the tested genes.

![How much depends on confidence?](results/figures/thresholds.png)

[Open scalable figure](results/figures/thresholds.svg)

## Result tables

[mapping audit](results/tables/mapping_audit.tsv) · [sensitivity](results/tables/sensitivity.tsv)

This educational reanalysis addresses a specific question using public data. It is separate from the original authors’ full analyses and is unsuitable for clinical decisions.
