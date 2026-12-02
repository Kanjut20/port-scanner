# Port Scanner — Pemindai Port Jaringan Sendiri

Cek port apa saja yang terbuka di komputer / WiFi sendiri, supaya tahu celah keamanan sendiri.

## Cara pakai

```bash
python3 main.py
```

- Kosongkan host = scan `localhost` (127.0.0.1, komputer sendiri).
- Program mengecek 12 port umum: 21 (FTP), 22 (SSH), 23 (Telnet), 25 (SMTP), 53 (DNS), 80 (HTTP), 110 (POP3), 143 (IMAP), 443 (HTTPS), 3306 (MySQL), 5432 (PostgreSQL), 8080 (HTTP alternatif).
- Hasilnya daftar port yang terbuka + nama layanannya. Port yang tidak dipakai sebaiknya ditutup.

## Penting: hanya untuk jaringan sendiri

Kalau host bukan localhost, program bertanya dulu apakah itu benar komputer/jaringan kamu sendiri, dan membatalkan kalau jawabannya bukan "y". Jangan scan komputer atau jaringan orang lain.

## Detail

- Bahasa: Python 3, tanpa library tambahan.
- Tidak butuh internet, tidak menyimpan apa pun — hanya membuka koneksi TCP singkat ke port yang dicek, lalu menutupnya lagi.
- Tes: 30 Nov 2026 dan 2 Des 2026, `python3 main.py` (localhost) jalan sampai selesai: "Tidak ada port umum yang terbuka. Bagus."

## File

- `main.py` — program pemindai port
- `LICENSE` — MIT License
