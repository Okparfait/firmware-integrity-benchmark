#!/usr/bin/env python3
import subprocess
import statistics
import os

def run_verification(algo: str, firmware: str, pubkey: str, sig: str, iterations=100):
    times = []
    for _ in range(iterations):
        cmd = [
            "python3", "src/verify/verify_boot.py",
            "--firmware", firmware,
            "--pubkey", pubkey,
            "--sig", sig,
            "--algo", algo
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        for line in result.stdout.split("\n"):
            if "Verification time:" in line:
                t = float(line.split(":")[1].strip().split()[0])
                times.append(t)
                break
    avg = statistics.mean(times)
    stdev = statistics.stdev(times) if len(times) > 1 else 0.0
    return avg, stdev

if __name__ == "__main__":
    os.makedirs("results", exist_ok=True)
    print("Benchmarking RSA-2048...")
    rsa_avg, rsa_std = run_verification("rsa", "firmware/original.bin", "keys/rsa_public.pem", "signatures/rsa_firmware.sig")
    print("Benchmarking ECDSA P-256...")
    ecc_avg, ecc_std = run_verification("ecc", "firmware/original.bin", "keys/ecc_public.pem", "signatures/ecc_firmware.sig")

    with open("results/benchmark_summary.csv", "w") as f:
        f.write("algorithm,avg_time_seconds,stddev_seconds\n")
        f.write(f"rsa,{rsa_avg:.6f},{rsa_std:.6f}\n")
        f.write(f"ecc,{ecc_avg:.6f},{ecc_std:.6f}\n")
    print("Benchmark results saved to results/benchmark_summary.csv")
