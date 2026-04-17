# Firmware Integrity with RSA/ECDSA – VM native execution

Ce projet vérifie l’intégrité d’un firmware par signature asymétrique (RSA-2048 ou ECDSA P-256).  
Il mesure les temps de vérification, la taille des signatures, et simule une attaque par corruption.

## Exécution sur une machine virtuelle Linux (Ubuntu 20.04/22.04)

1. **Cloner ou copier** ce dossier sur la VM.
2. **Rendre exécutables les scripts** :
   ```bash
   chmod +x setup_vm.sh run_benchmark.sh clean.sh attack_simulation/test_attack.sh
