""" Draws the report's figure.   
python3 make_graphs.py   ->   graphs.png """

import random

import matplotlib.pyplot as plt

import pa2

QUERIES = ["[<A,f>][<B,f>,<J,f>]",
           "[<J,t><E,f>][<A,f>,<M,f>]",
           "[<M,t><J,t>][<A,t>,<E,f>]"]
SIZES = [10, 100, 500, 1000, 10000]
METHODS = [("Prior sampling", pa2.prior_sampling, "o", "#257de0"),
           ("Rejection sampling", pa2.rejection_sampling, "s", "#f47230"),
           ("Likelihood weighting", pa2.likelihood_weighting, "^", "#00b894")]

random.seed(579)
fig, axes = plt.subplots(2, 3, figsize=(10, 6))

for col, line in enumerate(QUERIES):
    evidence, query = pa2.parse(line)
    exact = pa2.enumeration(query, evidence)

    results = {name: ([], [], []) for name, _, _, _ in METHODS}
    for n in SIZES:
        for name, method, _, _ in METHODS:
            runs = [method(query, evidence, n) for _ in range(10)]
            ok = [r for r in runs if r is not None]
            if ok:
                results[name][0].append(n)
                results[name][1].append(sum(ok) / len(ok))
                results[name][2].append((sum((r - exact) ** 2 for r in ok) / len(ok)) ** 0.5)

    top, bottom = axes[0, col], axes[1, col]
    for name, _, marker, color in METHODS:
        ns, average, rmse = results[name]
        top.plot(ns, average, marker=marker, color=color, label=name)
        bottom.plot(ns, rmse, marker=marker, color=color, label=name)
    top.axhline(exact, color="gray", linestyle="--", label="Exact (enumeration)")

    top.set_title(f"Query {col + 1}   (exact = {exact:.4f})")
    top.set_xscale("log")
    bottom.set_xscale("log")
    bottom.set_yscale("log")
    bottom.set_xlabel("Number of samples N")
    for ax in (top, bottom):
        ax.set_xticks([10, 100, 1000, 10000])
        ax.set_xticklabels(["10", "100", "1000", "10000"])
        ax.grid(True, alpha=0.3)

axes[0, 0].set_ylabel("Average estimate (10 runs)")
axes[1, 0].set_ylabel("RMSE of the runs vs. exact")
handles, labels = axes[0, 0].get_legend_handles_labels()
fig.legend(handles, labels, loc="upper center", ncol=4)
fig.tight_layout(rect=(0, 0, 1, 0.95))
plt.show()