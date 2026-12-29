#!/usr/bin/env python3
"""Exploratory Ω-WAVE-001 coupled phase-oscillator benchmark.

This is a Kuramoto-type phase-oscillator network, NOT an electromagnetic
Maxwell solver and NOT a model of photons or matter creation.
"""
import csv
import statistics
import networkx as nx
import numpy as np
from scipy.sparse import csr_matrix

N = 100
DEGREE = 6
SEEDS = range(20)
COUPLINGS = (0.5, 1.0, 2.0, 3.0)
TOPOLOGIES = ("ring", "small_world", "random_regular")
DT = 0.05
TOTAL_TIME = 60.0
PERTURB_TIME = 30.0
PERTURBED_FRACTION = 0.20


def make_graph(topology, seed):
    if topology == "ring":
        return nx.watts_strogatz_graph(N, DEGREE, 0.0, seed=seed)
    if topology == "small_world":
        return nx.watts_strogatz_graph(N, DEGREE, 0.1, seed=seed)
    if topology == "random_regular":
        return nx.random_regular_graph(DEGREE, N, seed=seed)
    raise ValueError(topology)


def simulate(adjacency, omega, theta0, coupling, seed):
    degree = np.asarray(adjacency.sum(axis=1)).ravel()
    theta = theta0.copy()
    steps = int(TOTAL_TIME / DT)
    perturb_step = int(PERTURB_TIME / DT)
    perturb_rng = np.random.default_rng(seed + 991)
    pre, post = [], []

    for step in range(steps):
        sin_theta = np.sin(theta)
        cos_theta = np.cos(theta)
        sum_sin = adjacency @ sin_theta
        sum_cos = adjacency @ cos_theta
        interaction = (cos_theta * sum_sin - sin_theta * sum_cos) / degree
        theta = np.mod(theta + DT * (omega + coupling * interaction), 2 * np.pi)

        order = abs(np.exp(1j * theta).mean())
        if perturb_step - 100 <= step < perturb_step:
            pre.append(float(order))

        if step == perturb_step:
            indices = perturb_rng.choice(
                len(theta),
                size=int(len(theta) * PERTURBED_FRACTION),
                replace=False,
            )
            theta[indices] = perturb_rng.uniform(0, 2 * np.pi, len(indices))

        if step >= perturb_step + 100:
            post.append(float(order))

    return statistics.mean(pre), statistics.mean(post), statistics.mean(post[-200:])


def main():
    rows = []
    graph_stats = []
    for seed in SEEDS:
        initial_rng = np.random.default_rng(seed)
        omega = initial_rng.normal(0, 1, N)
        theta0 = initial_rng.uniform(0, 2 * np.pi, N)

        for topology in TOPOLOGIES:
            graph = make_graph(topology, seed)
            adjacency = csr_matrix(
                nx.to_scipy_sparse_array(graph, nodelist=range(N), format="csr")
            )
            graph_stats.append((
                topology,
                nx.average_clustering(graph),
                nx.average_shortest_path_length(graph),
                np.mean([degree for _, degree in graph.degree()]),
            ))

            for coupling in COUPLINGS:
                pre, post, late = simulate(adjacency, omega, theta0, coupling, seed)
                rows.append({
                    "seed": seed,
                    "topology": topology,
                    "K": coupling,
                    "pre_order": pre,
                    "post_order": post,
                    "late_order": late,
                })

    with open("omega_wave_001_raw.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print("rows:", len(rows))
    print("topology means (clustering, path length, degree):")
    for topology in TOPOLOGIES:
        selected = [row for row in graph_stats if row[0] == topology]
        print(
            topology,
            *[
                round(statistics.mean(row[index] for row in selected), 4)
                for index in (1, 2, 3)
            ],
        )
    print("mean order parameter by topology and K:")
    for topology in TOPOLOGIES:
        for coupling in COUPLINGS:
            selected = [
                row for row in rows
                if row["topology"] == topology and row["K"] == coupling
            ]
            print(
                topology,
                coupling,
                "pre", round(statistics.mean(r["pre_order"] for r in selected), 4),
                "post", round(statistics.mean(r["post_order"] for r in selected), 4),
                "late", round(statistics.mean(r["late_order"] for r in selected), 4),
            )


if __name__ == "__main__":
    main()
