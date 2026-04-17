#!/usr/bin/env python3
"""Verify firmware signature at boot. Measures time and signature size."""

import argparse
import time
import hashlib
import csv
import os
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, utils
from cryptography.hazmat.primitives.asymmetric.rsa import RSAPublicKey
from cryptography.hazmat.primitives.asymmetric.ec import ECDSA, EllipticCurvePublicKey

RESULTS_CSV = "results/metrics.csv"

def load_public_key(algo: str):
    path = f"keys/{algo}_public.pem"
    with open(path, "rb") as f:
        data = f.read()
    if algo == "rsa":
        return serialization.load_pem_public_key(data)
    else:
        return serialization.load_pem_public_key(data)

def verify_signature(firmware_path: str, algo: str, sig_path: str) -> tuple[bool, float, int]:
    start = time.perf_counter()
    with open(firmware_path, "rb") as f:
        firmware = f.read()
    with open(sig_path, "rb") as f:
        signature = f.read()
    digest = hashlib.sha256(firmware).digest()
    public_key = load_public_key(algo)
    try:
        if algo == "rsa":
            public_key.verify(
                signature,
                digest,
                padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
                utils.Prehashed(hashes.SHA256())
            )
        else:
            public_key.verify(signature, digest, ECDSA(hashes.SHA256()))
        valid = True
    except Exception:
        valid = False
    elapsed = time.perf_counter() - start
    sig_size = len(signature)
    return valid, elapsed, sig_size

def save_metrics(algo: str, valid: bool, elapsed: float, sig_size: int):
    os.makedirs("results", exist_ok=True)
    file_exists = os.path.isfile(RESULTS_CSV)
    with open(RESULTS_CSV, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["algorithm", "valid", "time_seconds", "signature_size_bytes"])
        writer.writerow([algo, valid, f"{elapsed:.6f}", sig_size])

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--firmware", required=True)
    parser.add_argument("--pubkey", required=True)  # not directly used, but for clarity
    parser.add_argument("--sig", required=True)
    parser.add_argument("--algo", choices=["rsa", "ecc"], required=True)
    args = parser.parse_args()

    valid, elapsed, sig_size = verify_signature(args.firmware, args.algo, args.sig)
    print(f"Algorithm: {args.algo.upper()}")
    print(f"Signature valid: {valid}")
    print(f"Verification time: {elapsed:.6f} seconds")
    print(f"Signature size: {sig_size} bytes")
    save_metrics(args.algo, valid, elapsed, sig_size)
    if not valid:
        exit(1)  # boot failure
