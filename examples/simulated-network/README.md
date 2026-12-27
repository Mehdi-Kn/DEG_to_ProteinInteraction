# Simulated network

## **Overview**

Can an apparent change in a protein interaction network come entirely from a change in the reporting threshold? This offline example uses **fictional** data. The example starts with fixed labels and edges. It makes no database requests.

![Simulated network at three score thresholds. The largest connected group falls from seven labels to four and then three.](results/figures/connectivity.png)

At a minimum score of 60, seven labels form a single connected group and H is isolated. At 70, deleting the C–D bridge separates the two triangles. At 80, G becomes isolated too. The underlying measurements have stayed fixed.

**Interpretation.** Node colors show the direction of the illustrative expression changes. Edges represent a separate, invented source of evidence. The exercise cannot establish physical binding, changes in protein abundance or a mechanism linking the nodes. A disconnected label could simply lack a qualifying edge.

[Example inputs](data/) · [Exact counts](results/tables/connectivity.tsv) · [Figure code](example.py) · [Tests](tests/test_example.py)

## **Features**

- Retain all eight labels, including isolates, as the score cutoff changes.
- Compare edge counts, connected components, largest component size and the number of isolated labels.
- Check exact results and inclusive threshold behavior in continuous integration.

### **Install Dependencies**

Use Python 3.12 and a fresh environment. From the repository root on macOS or Linux run

```bash
cd examples/simulated-network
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

- [Illustrative expression values](data/example_DEGs.csv) include arbitrary adjusted P values for format demonstration.
- [Illustrative edges](data/example_PPI_network.tsv) have integer scores from 0 to 100.
- [Data origin and limitations](data/README.md) explain the simulation. No GO enrichment was run.

## **Dependencies**

Only Matplotlib and Python’s standard library are used by the example. The original notes refer to additional packages and external services. Those steps have not been validated here.
