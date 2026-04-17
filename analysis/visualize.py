# visualize.py
import pandas as pd
import matplotlib.pyplot as plt
import os

def plot_comparison():
    df = pd.read_csv("results/metrics.csv")
    summary = df.groupby("algorithm").agg({"time_seconds": "mean", "signature_size_bytes": "mean"}).reset_index()
    os.makedirs("results/plots", exist_ok=True)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    ax1.bar(summary["algorithm"], summary["time_seconds"], color=['blue', 'green'])
    ax1.set_ylabel("Verification time (seconds)")
    ax1.set_title("Average verification time")

    ax2.bar(summary["algorithm"], summary["signature_size_bytes"], color=['blue', 'green'])
    ax2.set_ylabel("Signature size (bytes)")
    ax2.set_title("Signature size")

    plt.tight_layout()
    plt.savefig("results/plots/comparison.png")
    print("Plot saved to results/plots/comparison.png")

if __name__ == "__main__":
    plot_comparison()
