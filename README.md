# Simple Mail Sender Python

Script Python sederhana untuk mengirim email via SMTP, mendukung TLS/SSL dan lampiran file.

## Fitur

- Kirim email via SMTP (Gmail, Outlook, dll.)
- Mendukung koneksi TLS (port 587) dan SSL (port 465)
- Lampiran file (opsional, bisa lebih dari satu)
- Penerima multiple (pisahkan dengan koma)

## Cara Penggunaan

1. **Clone repository**

   ```bash
   git clone git@github.com:ansharinsrn/simple-main-sender-python.git
   cd simple-main-sender-python
   ```

2. **Edit konfigurasi** di bagian atas `mail-sender.py`

   ```python
   SMTP_HOST    = "smtp.gmail.com"
   SMTP_PORT    = 587                        # 587 (TLS) atau 465 (SSL)
   USERNAME     = "youremail@gmail.com"
   PASSWORD     = "app-password-anda"
   FROM_EMAIL   = "youremail@gmail.com"
   FROM_DISPLAY = "Nama Anda"
   TO_EMAIL     = "penerima@example.com"    # pisahkan koma untuk multi-penerima
   SUBJECT      = "Subjek email"
   BODY         = "Isi email..."
   ATTACHMENTS  = []                         # contoh: ["/path/ke/file.pdf"]
   ```

3. **Jalankan script**

   ```bash
   python mail-sender.py
   ```

## Konfigurasi Gmail

Gmail memerlukan **App Password** (bukan password akun biasa):

1. Aktifkan 2-Step Verification di akun Google
2. Buka [https://myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords)
3. Generate App Password dan gunakan sebagai nilai `PASSWORD`

## Persyaratan

- Python 3.x (tidak ada dependensi eksternal, menggunakan library standar)

## Lisensi

MIT
