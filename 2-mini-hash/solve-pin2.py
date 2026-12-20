
import hashlib

TARGET_HASH = "724fbb027396e86ab68c116ad40fb9b6ebba09fb"

def calculate_hash(pin):
    md5_hash = hashlib.md5(pin.encode()).digest()
    sha1_hash = hashlib.sha1(md5_hash).hexdigest()
    return sha1_hash

def solve():
    print("[*] Searching six-digit PINs...")

    for number in range(1_000_000):
        pin = f"{number:06d}"

        if calculate_hash(pin) == TARGET_HASH:
            print(f"[+] PIN found: {pin}")
            return

    print("[-] No matching PIN found.")

if __name__ == "__main__":
    solve()

