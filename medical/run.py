"""Score sensitivity in a frozen human STRING association network."""

from charts import (
    DATA,
    figure,
    finish,
    read,
    save,
    verify,
    INK,
    TEAL,
    RUST,
    BLUE,
    GRAY,
    np,
    pd,
)
import networkx as nx

verify()
genes = read(DATA / "top100.tsv")
mapping = read(DATA / "get_string_ids.tsv")
edges = read(DATA / "network.tsv")
assert len(genes) == 100 and genes.symbol.is_unique and mapping.queryItem.is_unique
assert mapping.stringId.is_unique and len(mapping) == 86
merged = genes.merge(
    mapping, left_on="symbol", right_on="queryItem", how="left", validate="one_to_one"
)
catalog = merged.dropna(subset=["stringId"]).set_index("stringId")
assert set(edges.stringId_A) | set(edges.stringId_B) <= set(catalog.index)
assert edges.score.between(0.4, 1).all()
G = nx.Graph()
G.add_nodes_from(catalog.index)
G.add_weighted_edges_from(zip(edges.stringId_A, edges.stringId_B, edges.score))
assert len(G.edges) == len(edges) == 37 and nx.number_of_selfloops(G) == 0
summary = []
for t in [0.4, 0.5, 0.6, 0.7, 0.8, 0.9]:
    H = nx.Graph()
    H.add_nodes_from(G)
    H.add_edges_from((u, v) for u, v, w in G.edges(data="weight") if w >= t)
    summary.append(
        [
            t,
            len(H),
            H.number_of_edges(),
            nx.number_of_isolates(H),
            len(max(nx.connected_components(H), key=len)),
        ]
    )
stats = pd.DataFrame(
    summary, columns=["cutoff", "mapped", "edges", "isolates", "largest_component"]
)
save(stats, "sensitivity")
assert list(stats.iloc[0, 1:]) == [86, 37, 45, 11]
merged["degree"] = merged.stringId.map(dict(G.degree()))
merged["mapping"] = np.where(
    merged.stringId.isna(),
    "unmapped",
    np.where(merged.degree == 0, "isolated", "connected"),
)
save(merged, "mapping_audit")
source = "STRING v12.5   /   human functional associations   •   colorectal cancer DEG ranking from GSE50760"
fig = figure(
    "Which associations survive a higher score cutoff?",
    "Same 86 mapped proteins throughout. Fourteen unmapped input symbols are excluded.",
    10,
    5.8,
)
ax = fig.add_axes([0.11, 0.19, 0.81, 0.57])
for name, c, label in [
    ("edges", TEAL, "Edges"),
    ("isolates", RUST, "Isolates"),
    ("largest_component", BLUE, "Largest component"),
]:
    ax.plot(stats.cutoff, stats[name], marker="o", lw=2.4, label=label, color=c)
ax.set(xlabel="Minimum STRING combined score", ylabel="Count", ylim=(0, 90))
ax.legend(frameon=False, ncol=3, loc="lower center", bbox_to_anchor=(0.5, 1))
finish(fig, "thresholds", source)
component = sorted(max(nx.connected_components(G), key=len))
H = G.subgraph(component)
fig = figure(
    "The largest connected group contains 11 proteins",
    "Node color shows RNA change. Line weight encodes the association score. No additional partners were requested.",
    11,
    7.7,
)
ax = fig.add_axes([0.06, 0.13, 0.87, 0.71])
ax.axis("off")
pos = {
    v: np.array([np.cos(t), np.sin(t)])
    for v, t in zip(
        component, np.linspace(0, 2 * np.pi, len(component), endpoint=False)
    )
}
# A subgraph view can iterate nodes in hash order. Keep edge layering stable.
edges_to_draw = sorted(
    (min(u, v), max(u, v), w) for u, v, w in H.edges(data="weight")
)
for u, v, score in edges_to_draw:
    ax.plot(*zip(pos[u], pos[v]), color="#688594", lw=score * 3, alpha=score, zorder=1)
for v, pt in pos.items():
    r = catalog.loc[v]
    color = RUST if r.logFC > 0 else BLUE
    ax.scatter(*pt, s=340, color=color, edgecolor="white", zorder=2)
    ax.text(
        *(pt * 1.17),
        r.preferredName,
        weight="bold",
        ha="center",
        va="center",
        color=color
    )
ax.set(xlim=(-1.37, 1.37), ylim=(-1.34, 1.34))
fig.text(0.34, 0.09, "Higher in tumor", weight="bold", color=RUST)
fig.text(0.53, 0.09, "Lower in tumor", weight="bold", color=BLUE)
finish(fig, "network", source)
print(stats.to_string(index=False))
