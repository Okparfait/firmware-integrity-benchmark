#!/usr/bin/env python3
"""Sign a firmware binary with RSA or ECDSA."""

import argparse
import hashlib
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, utils
from cryptography.hazmat.primitives.asymmetric.rsa import RSAPrivateKey
from cryptography.hazmat.primitives.asymmetric.ec import ECDSA, EllipticCurvePrivateKey

def load_private_key(algo: str):
    path = f"keys/{algo}_private.pem"
    with open(path, "rb") as f:
        data = f.read()
    if algo == "rsa":
        return serialization.load_pem_private_key(data, password=None)
    else:  # ecc
        return serialization.load_pem_private_key(data, password=None)

def sign_firmware(firmware_path: str, algo: str, sig_path: str):
    with open(firmware_path, "rb") as f:
        firmware = f.read()
    digest = hashlib.sha256(firmware).digest()
    private_key = load_private_key(algo)

    if algo == "rsa":
        signature = private_key.sign(
            digest,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
            utils.Prehashed(hashes.SHA256())
        )
    else:  # ecdsa
        signature = private_key.sign(digest, ECDSA(hashes.SHA256()))

    with open(sig_path, "wb") as f:
        f.write(signature)
    print(f"Signed {firmware_path} with {algo.upper()} -> {sig_path} (size: {len(signature)} bytes)")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--algo", choices=["rsa", "ecc"], required=True)
    parser.add_argument("--firmware", required=True)
    args = parser.parse_args()
    sig_path = f"signatures/{args.algo}_firmware.sig"
    sign_firmware(args.firmware, args.algo, sig_path)
