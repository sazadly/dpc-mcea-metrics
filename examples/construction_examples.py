"""Illustrative DPC-MCEA inner construction on synthetic path graphs.

This standalone example uses the paper's selection and completion rules.
It does not implement the evolutionary optimizer or eight-slot activation.
"""

def construct(n, prior_order, k, dynamic):
    """Return the chosen priors, completion sequence, and selected vertices."""
    vertices = range(1, n + 1)
    neighborhoods = {v: set(range(max(1, v - 1), min(n, v + 1) + 1))
                     for v in vertices}
    uncovered = set(vertices)
    remaining = list(prior_order)
    selected = []
    for _ in range(k):
        node = max(remaining, key=lambda v: len(
            neighborhoods[v] & uncovered if dynamic else neighborhoods[v]))
        remaining.remove(node)
        selected.append(node)
        uncovered -= neighborhoods[node]
    additions = []
    while uncovered:
        available = (v for v in vertices if v not in selected and v not in additions)
        node = max(available, key=lambda v: len(neighborhoods[v] & uncovered))
        additions.append(node)
        uncovered -= neighborhoods[node]
    return selected, additions, set(selected + additions)


def main():
    prior = (2, 3, 5)
    expected = {
        (7, False): ([2, 3], [6]),
        (7, True): ([2, 5], [6]),
        (9, False): ([2, 3], [6, 8]),
        (9, True): ([2, 5], [8]),
    }
    for (n, dynamic), (expected_prior, expected_additions) in expected.items():
        chosen, additions, nodes = construct(n, prior, 2, dynamic)
        assert (chosen, additions) == (expected_prior, expected_additions)
        assert all(any(abs(v - u) <= 1 for u in nodes) for v in range(1, n + 1))
        p = len(nodes.intersection(prior))
        mode = "dynamic" if dynamic else "static"
        print(f"n={n} {mode}: {sorted(nodes)}, objectives=({len(nodes)}/{n}, {(n-p)}/{n})")


if __name__ == "__main__":
    main()
