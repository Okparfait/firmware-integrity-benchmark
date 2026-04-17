#!/usr/bin/env python3
import shutil, os, sys

ORIGINAL = "firmware/original.bin"
MALICIOUS = "firmware/malicious.bin"
BACKUP = "firmware/original.bin.backup"

def attack():
    if os.path.exists(ORIGINAL):
        shutil.copy2(ORIGINAL, BACKUP)
    shutil.copy2(MALICIOUS, ORIGINAL)
    print("Attack performed: firmware replaced with malicious version.")

def restore():
    if os.path.exists(BACKUP):
        shutil.copy2(BACKUP, ORIGINAL)
        os.remove(BACKUP)
        print("Firmware restored to original.")

if __name__ == "__main__":
    if sys.argv[1] == "attack":
        attack()
    elif sys.argv[1] == "restore":
        restore()
    else:
        print("Usage: modify_firmware.py [attack|restore]")
