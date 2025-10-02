import pandas as pd
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

# Input data in a structured format for easy conversion to an adjacency matrix
data = {
    "Node #": [
       # Input nodes here 
    ],
    "Connections": [
      # Input connections here
    ],
}

# Create DataFrame
df = pd.DataFrame(data)

# Create graph
G = nx.Graph()

# Add nodes
G.add_nodes_from(df["Node #"])

# Add edges
for idx, row in df.iterrows():
    node = row["Node #"]
    for conn in row["Connections"]:
        G.add_edge(node, conn)

# Compute metrics
degree = dict(G.degree())
clustering = nx.clustering(G)
closeness = nx.closeness_centrality(G)
betweenness = nx.betweenness_centrality(G)
eigenvector = nx.eigenvector_centrality(G)

# Create a DataFrame with all metrics
centrality_df = pd.DataFrame(
    {
        "Node #": list(G.nodes),
        "Degree": [degree[node] for node in G.nodes],
        "Clustering Coefficient": [clustering[node] for node in G.nodes],
        "Closeness Centrality": [closeness[node] for node in G.nodes],
        "Betweenness Centrality": [betweenness[node] for node in G.nodes],
        "Eigenvector Centrality": [eigenvector[node] for node in G.nodes],
    }
)

adj_matrix_df = nx.to_pandas_adjacency(G, dtype=int)

# Save to Excel
centrality_df.to_excel("node_centrality_metrics.xlsx", index=False)
adj_matrix_df.to_excel("adjacency_matrix.xlsx")

print("Centrality metrics saved to 'node_centrality_metrics.xlsx'")

# Layout using Kamada-Kawai
pos = nx.kamada_kawai_layout(G)

# Spread out nodes 19–32 to reduce squishing
cluster_nodes = list(range(19, 33))
cx = np.mean([pos[n][0] for n in cluster_nodes])
cy = np.mean([pos[n][1] for n in cluster_nodes])

for n in cluster_nodes:
    pos[n][0] = cx + 1.5 * (pos[n][0] - cx)
    pos[n][1] = cy + 1.5 * (pos[n][1] - cy)

# Draw the graph
plt.figure(figsize=(16, 12))
nx.draw(
    G,
    pos,
    with_labels=True,
    node_color="crimson",
    edge_color="slategray",
    node_size=500,
    font_size=10,
    font_weight="bold",
)

# Add title and show the plot
plt.title("Residence Hall Tunnel Network Graph", fontsize=14)
plt.tight_layout()

# Save the image
plt.savefig("graph_visualization.png", dpi=300)
plt.show()

print("Done")