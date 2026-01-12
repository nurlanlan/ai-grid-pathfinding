import csv
from collections import defaultdict
import matplotlib.pyplot as plt

CSV_PATH = "experiments/results.csv"
FIG_DIR = "experiments/figures"


def mean(xs):
    return sum(xs) / len(xs) if xs else None


def load_rows():
    with open(CSV_PATH, newline="") as f:
        return list(csv.DictReader(f))


def group_by_n(rows):
    grouped = defaultdict(list)
    for r in rows:
        grouped[int(r["n"])].append(r)
    return dict(grouped)


def plot_runtime(grouped):
    sizes = sorted(grouped.keys())
    a_avg, c_avg = [], []

    for n in sizes:
        a_times = [float(r["a_time_ms"]) for r in grouped[n] if r["a_found"] == "True"]
        c_times = [float(r["c_time_ms"]) for r in grouped[n] if r["c_found"] == "True"]
        a_avg.append(mean(a_times) if a_times else 0.0)
        c_avg.append(mean(c_times) if c_times else 0.0)

    plt.figure()
    plt.plot(sizes, a_avg, marker="o", label="A* avg runtime (ms)")
    plt.plot(sizes, c_avg, marker="o", label="CSP avg runtime (ms)")
    plt.xlabel("Grid size (n x n)")
    plt.ylabel("Runtime (ms)")
    plt.title("Runtime comparison (average over solvable instances)")
    plt.legend()
    plt.grid(True)
    plt.savefig(f"{FIG_DIR}/fig1_runtime.png")
    plt.close()


def plot_success_rate(grouped):
    sizes = sorted(grouped.keys())
    a_rate, c_rate = [], []

    for n in sizes:
        rows = grouped[n]
        total = len(rows)
        a_ok = sum(1 for r in rows if r["a_found"] == "True")
        c_ok = sum(1 for r in rows if r["c_found"] == "True")
        a_rate.append(a_ok / total)
        c_rate.append(c_ok / total)

    plt.figure()
    plt.plot(sizes, a_rate, marker="o", linestyle="--", linewidth=3, label="A* success rate")
    plt.plot(sizes, c_rate, marker="s", linestyle="-", label="CSP success rate")
    plt.xlabel("Grid size (n x n)")
    plt.ylabel("Success rate")
    plt.title("Success rate over random seeds")
    plt.ylim(-0.05, 1.05)
    plt.legend()
    plt.grid(True)
    plt.savefig(f"{FIG_DIR}/fig2_success_rate.png")
    plt.close()


def plot_astar_effort(grouped):
    sizes = sorted(grouped.keys())
    exp_avg, gen_avg = [], []

    for n in sizes:
        rows = [r for r in grouped[n] if r["a_found"] == "True"]
        exp = [int(r["a_expanded"]) for r in rows]
        gen = [int(r["a_generated"]) for r in rows]
        exp_avg.append(mean(exp) if exp else 0.0)
        gen_avg.append(mean(gen) if gen else 0.0)

    plt.figure()
    plt.plot(sizes, exp_avg, marker="o", label="Expanded (avg)")
    plt.plot(sizes, gen_avg, marker="o", label="Generated (avg)")
    plt.xlabel("Grid size (n x n)")
    plt.ylabel("Count")
    plt.title("A* search effort (average over solvable instances)")
    plt.legend()
    plt.grid(True)
    plt.savefig(f"{FIG_DIR}/fig3_astar_effort.png")
    plt.close()


def plot_path_length(grouped):
    sizes = sorted(grouped.keys())
    a_len_avg, c_len_avg = [], []

    for n in sizes:
        a_rows = [r for r in grouped[n] if r["a_found"] == "True"]
        c_rows = [r for r in grouped[n] if r["c_found"] == "True"]
        a_len = [int(r["a_len"]) for r in a_rows]
        c_len = [int(r["c_len"]) for r in c_rows]
        a_len_avg.append(mean(a_len) if a_len else 0.0)
        c_len_avg.append(mean(c_len) if c_len else 0.0)

    plt.figure()
    plt.plot(sizes, a_len_avg, marker="o", linestyle="--", linewidth=3, label="A* avg path length")
    plt.plot(sizes, c_len_avg, marker="s",linestyle="-", label="CSP avg path length")
    plt.xlabel("Grid size (n x n)")
    plt.ylabel("Path length (steps)")
    plt.title("Path length comparison (average over solvable instances)")
    plt.legend()
    plt.grid(True)
    plt.savefig(f"{FIG_DIR}/fig4_path_length.png")
    plt.close()


def write_summary_table(grouped):
    sizes = sorted(grouped.keys())
    out_path = "experiments/summary_table.csv"

    with open(out_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "n",
            "success_rate",
            "a_avg_time_ms",
            "c_avg_time_ms",
            "a_avg_expanded",
            "a_avg_generated",
            "a_avg_path_len",
            "c_avg_path_len",
        ])

        for n in sizes:
            rows = grouped[n]
            total = len(rows)
            solv = [r for r in rows if r["a_found"] == "True" and r["c_found"] == "True"]
            success_rate = len(solv) / total

            a_times = [float(r["a_time_ms"]) for r in solv]
            c_times = [float(r["c_time_ms"]) for r in solv]
            a_exp = [int(r["a_expanded"]) for r in solv]
            a_gen = [int(r["a_generated"]) for r in solv]
            a_len = [int(r["a_len"]) for r in solv]
            c_len = [int(r["c_len"]) for r in solv]

            writer.writerow([
                n,
                success_rate,
                mean(a_times) if a_times else "",
                mean(c_times) if c_times else "",
                mean(a_exp) if a_exp else "",
                mean(a_gen) if a_gen else "",
                mean(a_len) if a_len else "",
                mean(c_len) if c_len else "",
            ])

    print(f"Wrote summary table to {out_path}")


def main():
    rows = load_rows()
    grouped = group_by_n(rows)

    plot_runtime(grouped)
    plot_success_rate(grouped)
    plot_astar_effort(grouped)
    plot_path_length(grouped)
    write_summary_table(grouped)

    print(f"Saved figures into {FIG_DIR}/")


if __name__ == "__main__":
    main()
