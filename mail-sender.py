import os
import smtplib
import ssl
from email import encoders
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# ============================================================
#  KONFIGURASI — isi bagian ini sebelum menjalankan script
# ============================================================

SMTP_HOST = "smtp.gmail.com"  # contoh: smtp.gmail.com / smtp.office365.com
SMTP_PORT = 587  # 587 (TLS) atau 465 (SSL)
USERNAME = "youremail@example.com"
PASSWORD = "password"  # ganti dengan password email Anda
FROM_EMAIL = "youremail@example.com"
FROM_DISPLAY = "YOUR NAME"  # nama tampilan di header
TO_EMAIL = "youremail@example.com"  # penerima (bisa lebih dari satu, pisahkan koma)
SUBJECT = "Ini subjek email"
BODY = """\
Halo,

Ini adalah email uji coba yang dikirim via Python SMTP.

Salam,
Script Pengirim Email
"""

# Lampiran (opsional) — isi path file, atau kosongkan list [] jika tidak ada
ATTACHMENTS = []
# Contoh: ATTACHMENTS = ["/home/user/dokumen.pdf", "/home/user/foto.jpg"]

# ============================================================


def send_email():
    msg = MIMEMultipart()
    msg["From"] = f"{FROM_DISPLAY} <{FROM_EMAIL}>"
    msg["To"] = TO_EMAIL
    msg["Subject"] = SUBJECT

    msg.attach(MIMEText(BODY, "plain", "utf-8"))

    # Tambah lampiran jika ada
    for filepath in ATTACHMENTS:
        if not os.path.isfile(filepath):
            print(f"[!] File tidak ditemukan, dilewati: {filepath}")
            continue
        with open(filepath, "rb") as f:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(f.read())
        encoders.encode_base64(part)
        filename = os.path.basename(filepath)
        part.add_header("Content-Disposition", f"attachment; filename={filename}")
        msg.attach(part)
        print(f"[+] Lampiran ditambahkan: {filename}")

    print(f"[*] Menghubungi {SMTP_HOST}:{SMTP_PORT} ...")

    try:
        if SMTP_PORT == 465:
            # SSL langsung
            context = ssl.create_default_context()
            with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, context=context) as server:
                server.login(USERNAME, PASSWORD)
                server.sendmail(
                    FROM_EMAIL,
                    [e.strip() for e in TO_EMAIL.split(",")],
                    msg.as_string(),
                )
        else:
            # STARTTLS (port 587 atau 25)
            with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
                server.ehlo()
                server.starttls(context=ssl.create_default_context())
                server.ehlo()
                server.login(USERNAME, PASSWORD)
                server.sendmail(
                    FROM_EMAIL,
                    [e.strip() for e in TO_EMAIL.split(",")],
                    msg.as_string(),
                )

        print(f"[OK] Email berhasil dikirim ke: {TO_EMAIL}")

    except smtplib.SMTPAuthenticationError:
        print("[ERROR] Autentikasi gagal — periksa USERNAME dan PASSWORD.")
        print(
            "        Untuk Gmail: aktifkan App Password di https://myaccount.google.com/apppasswords"
        )
    except smtplib.SMTPConnectError:
        print(
            f"[ERROR] Tidak bisa konek ke {SMTP_HOST}:{SMTP_PORT} — cek SMTP_HOST dan SMTP_PORT."
        )
    except smtplib.SMTPRecipientsRefused:
        print(f"[ERROR] Alamat penerima ditolak: {TO_EMAIL}")
    except Exception as e:
        print(f"[ERROR] {type(e).__name__}: {e}")


if __name__ == "__main__":
    send_email()
