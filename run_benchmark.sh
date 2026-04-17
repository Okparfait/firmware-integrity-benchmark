#!/bin/bash
set -e

echo "=== Firmware Integrity Benchmark ==="

# Activer l’environnement virtuel s’il existe
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Créer les dossiers nécessaires
mkdir -p keys signatures results/plots

# 1. Génération des clés
echo "[1/5] Génération des clés RSA et ECDSA..."
python3 src/keygen/generate_keys.py

# 2. Signature du firmware original
echo "[2/5] Signature du firmware original..."
python3 src/sign/sign_firmware.py --algo rsa --firmware firmware/original.bin
python3 src/sign/sign_firmware.py --algo ecc --firmware firmware/original.bin

# 3. Vérification (boot normal)
echo "[3/5] Vérification au démarrage (doit réussir)..."
python3 src/verify/verify_boot.py --firmware firmware/original.bin --pubkey keys/rsa_public.pem --sig signatures/rsa_firmware.sig --algo rsa
python3 src/verify/verify_boot.py --firmware firmware/original.bin --pubkey keys/ecc_public.pem --sig signatures/ecc_firmware.sig --algo ecc

# 4. Simulation d’attaque (firmware corrompu)
echo "[4/5] Simulation d’attaque : remplacement du firmware..."
cp firmware/original.bin firmware/original.bin.backup
cp firmware/malicious.bin firmware/original.bin

echo "    Vérification avec firmware corrompu (doit échouer)..."
set +e  # on autorise l’échec
python3 src/verify/verify_boot.py --firmware firmware/original.bin --pubkey keys/rsa_public.pem --sig signatures/rsa_firmware.sig --algo rsa
if [ $? -eq 0 ]; then
    echo "    ERREUR : La vérification a réussi alors que le firmware est corrompu !"
else
    echo "    OK : La vérification a échoué comme attendu."
fi
set -e
# Restaurer le firmware original
mv firmware/original.bin.backup firmware/original.bin

# 5. Benchmark (100 itérations)
echo "[5/5] Benchmark des temps de vérification (100 itérations chacun)..."
python3 analysis/benchmark.py

# 6. Visualisation et rapport
echo "Génération des graphiques et du rapport..."
python3 analysis/visualize.py
python3 analysis/report_generator.py

echo "=== Terminé ==="
echo "Résultats dans results/ :"
ls -la results/
