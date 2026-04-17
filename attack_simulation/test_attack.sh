#!/bin/bash
set -e

echo "=== Saving original firmware ==="
cp firmware/original.bin firmware/original.bin.backup

echo "=== Corrupting firmware ==="
cp firmware/malicious.bin firmware/original.bin

echo "=== Verifying corrupted firmware (must fail) ==="
set +e
python3 src/verify/verify_boot.py --firmware firmware/original.bin --pubkey keys/rsa_public.pem --sig signatures/rsa_firmware.sig --algo rsa
if [ $? -eq 0 ]; then
    echo "❌ Attack failed: verification succeeded on corrupted firmware."
else
    echo "✅ Attack successful: verification failed."
fi
set -e

echo "=== Restoring original firmware ==="
mv firmware/original.bin.backup firmware/original.bin
