import re
import matplotlib.pyplot as plt
import numpy as np
import networkx as nx
from scipy.stats import zscore, skew

# Split text into sentences
def split_into_sentences(text):
    """
    Split text into sentences using regex.
    """
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [sentence.strip() for sentence in sentences if sentence]


# Semantic centrality / network plotting function
def sem_centrality(event_mat, event_list, media_name):
    # Make the matrix symmetric
    thismat = event_mat + event_mat.T
    np.fill_diagonal(thismat, 1.016)

    # Plot the semantic similarity matrix
    plt.figure(figsize=(10, 8))
    plt.imshow(thismat, cmap='plasma', aspect='auto')
    plt.colorbar()
    plt.xlabel('Events', fontsize=10, fontweight='bold')
    plt.ylabel('Events', fontsize=10, fontweight='bold')
    plt.title(f"{media_name} - Semantic Similarity Matrix")
    plt.show()

    # Custom colormap for nodes
    moviecolormap = np.array([[166, 191, 111]]) / 255

    makeplot = True
    rthr = 0.1  # Edge weight threshold

    # Create the graph using NetworkX
    G = nx.Graph()
    for i, event in enumerate(event_list):
        G.add_node(event)

    # Add edges based on the similarity matrix
    for i in range(len(thismat)):
        for j in range(i + 1, len(thismat)):
            if thismat[i, j] > rthr:
                G.add_edge(event_list[i], event_list[j], weight=thismat[i, j])

    # Node centrality
    degree = np.array([val for (_, val) in G.degree(weight='weight')], dtype=float)

    if len(degree) == 0:
        degree_norm = np.array([])
        skew_value = np.nan
        return degree_norm, skew_value

    if len(degree) == 1 or np.allclose(degree.std(), 0):
        degree_norm = np.zeros_like(degree)
        skew_value = np.nan
    else:
        degree_norm = zscore(degree)
        skew_value = skew(degree_norm)

    if makeplot:
        # Node sizes normalized
        if len(degree_norm) > 1 and not np.allclose(degree_norm.max(), degree_norm.min()):
            nodesize = 1 + 10 * (degree_norm - degree_norm.min()) / (degree_norm.max() - degree_norm.min())
        else:
            nodesize = np.ones_like(degree_norm) * 5

        # Line width (similarity weighted)
        edge_weights = np.array([G[u][v]['weight'] for u, v in G.edges()], dtype=float)
        if len(edge_weights) > 1 and not np.allclose(edge_weights.max(), edge_weights.min()):
            LWidths = 0.5 + (edge_weights - edge_weights.min()) / (edge_weights.max() - edge_weights.min())
        else:
            LWidths = np.ones(len(edge_weights)) * 1.5

        # Draw the graph (without labels)
        plt.figure(figsize=(10, 8))
        pos = nx.spring_layout(G, seed=42)
        nx.draw_networkx_nodes(
            G,
            pos,
            node_size=nodesize * 100,
            node_color=[moviecolormap[0]],
            alpha=0.9
        )
        nx.draw_networkx_edges(
            G,
            pos,
            width=LWidths,
            edge_color='gray',
            alpha=0.6
        )

        plt.title(f'{media_name} Network', fontsize=16)
        plt.axis('off')
        plt.show()

    return degree_norm, skew_value
