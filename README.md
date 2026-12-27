# **DEG_to_ProteinInteraction**

## Colorectal cancer · From RNA changes to protein associations

Of the 100 leading differentially expressed genes, 86 mapped to human STRING proteins. At a score of 0.40, 41 proteins had a connection and 45 had none. Raising the threshold to 0.70 reduced the largest connected group from 11 proteins to four.

[Study walkthrough and reproduction instructions](medical/README.md) · [Data](medical/data/) · [Results](medical/results/tables/)

![Which proteins appear together?](medical/results/figures/network.png)

---

## Additional teaching material

## **Overview**

Can an apparent change in a protein interaction network come entirely from a change in the reporting threshold? This repository contains seven original teaching notes and a runnable, offline example using **fictional** data. The example starts with fixed labels and edges. It makes no database requests.

![Simulated network at three score thresholds. The largest connected group falls from seven labels to four and then three.](results/figures/connectivity.png)

At a minimum score of 60, seven labels form a single connected group and H is isolated. At 70, deleting the C–D bridge separates the two triangles. At 80, G becomes isolated too. The underlying measurements have stayed fixed.

**Interpretation.** Node colors show the direction of the illustrative expression changes. Edges represent a separate, invented source of evidence. The exercise cannot establish physical binding, changes in protein abundance or a mechanism linking the nodes. A disconnected label could simply lack a qualifying edge.

[Example inputs](example_data/) · [Exact counts](results/tables/connectivity.tsv) · [Figure code](example.py) · [Tests](tests/test_example.py)

## **Features**

- Retain all eight labels, including isolates, as the score cutoff changes.
- Compare edge counts, connected components, largest component size and the number of isolated labels.
- Check exact results and inclusive threshold behavior in continuous integration.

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

## **Installation**

### **Clone Repository**
```bash
git clone https://github.com/Mehdi-Kn/DEG_to_ProteinInteraction.git
cd DEG_to_ProteinInteraction
```

### **Install Dependencies**

Use Python 3.12 and a fresh environment. From the repository root on macOS or Linux run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## **Usage**

```bash
python example.py
python -m unittest discover -s tests
```

The first command regenerates the table and figure under `results/`. The second checks that isolates count as components and edges exactly at the cutoff stay in the network.

## **Visualization**

Use the same node positions for all three panels. Read the numbers on the edges before you compare colors. A component is a set of labels connected by paths. An isolated label forms a component of size one.

**Try it.** Predict the smallest integer cutoff that separates the triangles. Check your reasoning against the [threshold test](tests/test_example.py). Would changing the color of C change the answer?

## **Example Dataset**

- [Illustrative expression values](example_data/example_DEGs.csv) include arbitrary adjusted P values for format demonstration.
- [Illustrative edges](example_data/example_PPI_network.tsv) have integer scores from 0 to 100.
- [Data origin and limitations](example_data/README.md) explain the simulation. No GO enrichment was run.

## **Dependencies**

Only Matplotlib and Python’s standard library are used by the example. The original notes refer to additional packages and external services. Those steps have not been validated here.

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
