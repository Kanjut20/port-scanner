"""Pemindai Port Jaringan Sendiri.

Jalankan: python3 main.py
- Default: scan localhost (127.0.0.1) — komputer sendiri saja.
- Bisa scan alamat IP/hostname di jaringan sendiri, hanya port umum.
- TIDAK untuk scan komputer atau jaringan orang lain.

Tidak menyimpan apa pun. Hanya membuka koneksi TCP singkat ke port
yang dicek, lalu menutupnya lagi.
"""
import socket
import sys

# Port umum yang paling sering terbuka di komputer sendiri.
PORT_UMUM = {
    21: "FTP",
    22: "SSH",
    23: "Telnet (tidak aman — sebaiknya mati)",
    25: "SMTP (email)",
    53: "DNS",
    80: "HTTP (web)",
    110: "POP3 (email)",
    143: "IMAP (email)",
    443: "HTTPS (web aman)",
    3306: "MySQL (database)",
    5432: "PostgreSQL (database)",
    8080: "HTTP alternatif (web/proxy)",
}


def scan_port(host: str, port: int, timeout: float = 0.5) -> bool:
    """True kalau port terbuka (koneksi TCP berhasil)."""
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def main() -> None:
    print("=== Pemindai Port (jaringan sendiri saja) ===")
    print("Peringatan: hanya scan komputer / WiFi sendiri.")
    host = input("Host [kosong = localhost]: ").strip() or "127.0.0.1"
    if host not in ("127.0.0.1", "localhost", "::1"):
        jawab = input(
            f"Yakin '{host}' itu komputer/jaringan kamu sendiri? (y/n): "
        ).strip().lower()
        if jawab != "y":
            print("Dibatalkan. Scan hanya untuk jaringan sendiri.")
            sys.exit(0)
    try:
        ip = socket.gethostbyname(host)
    except OSError:
        print(f"Tidak bisa menemukan host: {host}")
        sys.exit(1)
    print(f"Scan {host} ({ip}) — {len(PORT_UMUM)} port umum...")
    terbuka = []
    for port, nama in sorted(PORT_UMUM.items()):
        if scan_port(ip, port):
            terbuka.append((port, nama))
            print(f"  TERBUKA  {port}  {nama}")
    if not terbuka:
        print("Tidak ada port umum yang terbuka. Bagus.")
    else:
        print(f"\n{len(terbuka)} port terbuka. Cek apakah semuanya memang kamu butuhkan;")
        print("port yang tidak dipakai sebaiknya ditutup.")


if __name__ == "__main__":
    main()
