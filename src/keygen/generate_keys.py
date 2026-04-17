#!/usr/bin/env python3
"""Generate RSA-2048 and ECDSA P-256 key pairs."""

from cryptography.hazmat.primitives.asymmetric import rsa, ec
from cryptography.hazmat.primitives import serialization
import os

KEY_DIR = "keys"
os.makedirs(KEY_DIR, exist_ok=True)

# RSA-2048
private_rsa = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public_rsa = private_rsa.public_key()

with open(f"{KEY_DIR}/rsa_private.pem", "wb") as f:
    f.write(private_rsa.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    ))
with open(f"{KEY_DIR}/rsa_public.pem", "wb") as f:
    f.write(public_rsa.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    ))

# ECDSA P-256
private_ecc = ec.generate_private_key(ec.SECP256R1())
public_ecc = private_ecc.public_key()

with open(f"{KEY_DIR}/ecc_private.pem", "wb") as f:
    f.write(private_ecc.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    ))
with open(f"{KEY_DIR}/ecc_public.pem", "wb") as f:
    f.write(public_ecc.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    ))

print("Keys generated in 'keys/' directory.")
