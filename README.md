# **DEG_to_ProteinInteraction**

## Worked examples

| Example | Starting data | Results |
|---|---|---|
| [Colorectal cancer network](examples/colorectal-cancer-network/README.md) | 100 ranked genes and human STRING associations | [Figure guide](examples/colorectal-cancer-network/results/README.md) · [Tables](examples/colorectal-cancer-network/results/tables/) |
| [Simulated network](examples/simulated-network/README.md) | Eight fictional labels and scored edges | [Plot](examples/simulated-network/results/figures/connectivity.png) · [Table](examples/simulated-network/results/tables/connectivity.tsv) |

[Browse both examples](examples/) · [Medical genomics course](https://mehdi-kn.github.io/genomicslab/website/medical.html)

The automated checks cover both examples. The original workflow below has separate requirements and has not been validated end to end here.

## **Pipeline Workflow**

The numbered files are independent teaching snippets. The broader steps below describe a conceptual workflow. Steps 1 and 2 currently contain identical content, so step 2 does not demonstrate identifier mapping. The offline example uses A–H consistently across both inputs and skips mapping and enrichment.

### **1. Differential Expression Analysis**
- Input: Raw RNA-Seq count data or preprocessed DEG list.
- Method: Differential expression analysis using tools like `DESeq2`, `edgeR`, or `limma` (examples provided in R).
- Output: A CSV file with significant DEGs (gene symbols, log2 fold changes, and p-values).

---

### **2. Gene-to-Protein Mapping**
- **Description:** Maps DEGs to protein identifiers (e.g., UniProt IDs) for compatibility with PPI databases.
- **Tools:** 
  - **Python:** UniProt API via `bioservices`.
  - **R:** Bioconductor packages like `biomaRt` or `org.Hs.eg.db`.
- **Output:** A file (`Mapped_DEGs.csv`) with mapped protein identifiers.

---

### **3. Retrieve PPI Data**
- **Description:** Fetches PPI data for mapped proteins from databases like STRING or BioGRID.
- **Method:** Queries APIs or downloads data manually.
- **Output:** A tabular file (`PPI_network.tsv`) containing interaction data with scores.

---

### **4. Build and Analyze PPI Networks**
- **Construction:** Uses tools like `networkx` or `igraph` to build PPI networks.
- **Topology Analysis:**
  - Degree Centrality: Identifies highly connected proteins (hubs).
  - Betweenness Centrality: Finds bottleneck proteins critical for information flow.
  - Clustering Coefficient: Analyzes modular structure.

---

### **5. Functional Enrichment Analysis**
- **Description:** Enriches key proteins in the network for pathways and biological processes.
- **Tools:** 
  - Python: `gseapy`, `goatools`.
  - R: `clusterProfiler`, `ReactomePA`.
- **Output:** Enriched terms and pathways, saved in CSV format.

---

### **6. Visualization**
- **Tools:**
  - **Interactive:** `pyvis` for Python or Cytoscape.
  - **Static:** Use `matplotlib` for high-quality figures.
- **Output:** Graph files (`PPI_network.html`, `ppi_network.gml`) for network exploration.

---

## **PPI Databases for further reading**

- **STRING:** [https://string-db.org](https://string-db.org)
- **BioGRID:** [https://thebiogrid.org](https://thebiogrid.org)
- **IntAct:** [https://www.ebi.ac.uk/intact](https://www.ebi.ac.uk/intact)

---

## **Future Features**
- Multi-omics integration (e.g., proteomics, metabolomics).
- Dynamic PPI networks based on time-course data.
- Graph neural networks for PPI prediction.

---

## **Contributing**
Contributions are welcome! Submit issues or pull requests to enhance the pipeline.

---

## **License**
This project uses the [MIT License](MIT%20License).

---

## Contact
For questions, issues, or suggestions, please contact:
- **Name**: Knidiri Mehdi
- **Email**: m.knidiri70@gmail.com
