# report_generator.py
import pandas as pd

def generate_report():
    metrics = pd.read_csv("results/metrics.csv")
    benchmark = pd.read_csv("results/benchmark_summary.csv")
    with open("results/report.md", "w") as f:
        f.write("# Firmware Integrity Benchmark Report\n\n")
        f.write("## Verification Metrics\n")
        f.write(metrics.to_markdown(index=False))
        f.write("\n\n## Benchmark Summary (100 runs)\n")
        f.write(benchmark.to_markdown(index=False))
        f.write("\n\n## Conclusion\n")
        rsa_time = benchmark[benchmark["algorithm"]=="rsa"]["avg_time_seconds"].values[0]
        ecc_time = benchmark[benchmark["algorithm"]=="ecc"]["avg_time_seconds"].values[0]
        if ecc_time < rsa_time:
            f.write(f"ECDSA is faster ({ecc_time:.6f}s vs {rsa_time:.6f}s).\n")
        else:
            f.write(f"RSA is faster ({rsa_time:.6f}s vs {ecc_time:.6f}s).\n")
    print("Report saved to results/report.md")

if __name__ == "__main__":
    generate_report()
