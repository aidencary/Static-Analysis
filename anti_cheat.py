import hashlib
import os
import sys

GAME_DIR = "./game_dir/"
SIGNATURES = "bad_signatures.txt"
TICKET_FILE = "auth_ticket.txt"


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            h.update(chunk)
    return h.hexdigest()


def load_bad_signatures():
    if not os.path.exists(SIGNATURES):
        print("[AntiCheat] ERROR: bad_signatures.txt not found!")
        sys.exit(1)

    with open(SIGNATURES, "r") as f:
        return set(line.strip() for line in f if line.strip())


def scan_files():
    bad_sigs = load_bad_signatures()
    print(f"[AntiCheat] Loaded {len(bad_sigs)} known cheat signatures")

    for root, _, files in os.walk(GAME_DIR):
        for fn in files:
            if fn.endswith(".exe") or fn.endswith(".dll"):
                full = os.path.join(root, fn)
                file_hash = sha256_file(full)
                print(f"[AntiCheat] Scanned {fn}: {file_hash}...")

                if file_hash in bad_sigs:
                    print(f"[AntiCheat] Cheat detected in: {fn}")
                    return False
    return True


def write_ticket():
    # simple token; in real anti-cheat it would be signed/encrypted
    with open(TICKET_FILE, "w") as f:
        f.write("ANTI_CHEAT_OK")
    print("[AntiCheat] Ticket issued")


def clear_ticket():
    if os.path.exists(TICKET_FILE):
        os.remove(TICKET_FILE)
    print("[AntiCheat] Ticket removed")


if __name__ == "__main__":
    print("[AntiCheat] Starting static scan...")

    if scan_files():
        write_ticket()
        sys.exit(0)
    else:
        clear_ticket()
        sys.exit(1)
