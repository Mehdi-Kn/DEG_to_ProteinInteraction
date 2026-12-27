"""Draw the bundled fictional network and compare three edge filters."""

import csv
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parent
POINTS = dict(
    A=(0, 1),
    B=(0, -1),
    C=(1.45, 0),
    D=(2.75, 0),
    E=(4.2, 1),
    F=(4.2, -1),
    G=(5.65, -1),
    H=(5.65, 1),
)


def load():
    with (ROOT / "example_data/example_DEGs.csv").open() as stream:
        nodes = list(csv.DictReader(stream))
    changes = {r["gene_symbol"]: float(r["log2FoldChange"]) for r in nodes}
    if len(nodes) != len(changes) or set(changes) != set(POINTS):
        raise ValueError("Expected the eight unique example labels")
    edges = {}
    with (ROOT / "example_data/example_PPI_network.tsv").open() as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            pair = tuple(sorted([row["left"], row["right"]]))
            score = int(row["score"])
            if (
                pair in edges
                or pair[0] == pair[1]
                or not set(pair) <= set(changes)
                or not 0 <= score <= 100
            ):
                raise ValueError(f"Invalid example edge {pair}")
            edges[pair] = score
    return changes, edges


def summarize(nodes, edges, minimum):
    adj = {n: set() for n in nodes}
    for (u, v), score in edges.items():
        if score >= minimum:
            adj[u].add(v)
            adj[v].add(u)
    unseen = set(adj)
    sizes = []
    while unseen:
        stack = [unseen.pop()]
        size = 0
        while stack:
            node = stack.pop()
            size += 1
            new = adj[node] & unseen
            unseen -= new
            stack.extend(new)
        sizes.append(size)
    return (
        minimum,
        len(adj),
        sum(map(len, adj.values())) // 2,
        len(sizes),
        max(sizes),
        sizes.count(1),
    )


def main():
    changes, edges = load()
    tables = ROOT / "results/tables"
    figures = ROOT / "results/figures"
    for folder in (tables, figures):
        folder.mkdir(exist_ok=True, parents=True)
    fig, axes = plt.subplots(3, 1, figsize=(9, 8.5))
    fig.subplots_adjust(top=0.88, bottom=0.09, hspace=0.45)
    fig.suptitle(
        "Which connections survive a stricter filter?", fontsize=17, weight="bold"
    )
    fig.text(
        0.5,
        0.92,
        "Simulated network   /   Same eight labels in every panel",
        ha="center",
    )
    with (tables / "connectivity.tsv").open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow("minimum nodes edges components largest isolated".split())
        for ax, minimum in zip(axes, [60, 70, 80]):
            row = summarize(changes, edges, minimum)
            writer.writerow(row)
            ax.set_title(
                f"Score ≥ {minimum}      {row[2]} edges    ·    {row[3]} components    ·    {row[5]} isolated",
                loc="left",
            )
            for (u, v), score in edges.items():
                if score >= minimum:
                    (x, y), (a, b) = POINTS[u], POINTS[v]
                    ax.plot([x, a], [y, b], lw=2, color="#657989")
                    ax.text(
                        (x + a) / 2,
                        (y + b) / 2,
                        str(score),
                        ha="center",
                        va="center",
                        backgroundcolor="white",
                    )
            for n, (x, y) in POINTS.items():
                ax.scatter(
                    x,
                    y,
                    color="#066b69" if changes[n] > 0 else "#a7461a",
                    s=690,
                    zorder=3,
                )
                ax.text(
                    x,
                    y,
                    n,
                    color="white",
                    va="center",
                    ha="center",
                    weight="bold",
                    zorder=4,
                )
            ax.set(xlim=(-0.45, 6.1), ylim=(-1.58, 1.58))
            ax.axis("off")
    fig.legend(
        handles=[
            Line2D([], [], color=c, marker="o", ls="", label=l)
            for c, l in [("#066b69", "Positive change"), ("#a7461a", "Negative change")]
        ],
        ncol=2,
        loc="lower center",
        frameon=False,
    )
    fig.savefig(figures / "connectivity.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    main()
