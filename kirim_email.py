import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders


# FUNGSI INPUT WAJIB

def input_wajib(pesan):
    while True:
        data = input(pesan).strip()
        if data == "":
            print("❌ Input tidak boleh kosong.\n")
        else:
            return data


# INPUT DATA MAHASISWA

nama = input_wajib("Masukkan Nama          : ")
npm = input_wajib("Masukkan NPM           : ")
prodi = input_wajib("Masukkan Program Studi : ")
asal = input_wajib("Masukkan Asal          : ")


# KONFIGURASI SMTP (MailHog)

SMTP_SERVER = "localhost"
SMTP_PORT = 1025


# FILE LAMPIRAN

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE_DIR, "laporan_praktikum.txt")

if not os.path.exists(file_path):
    print("❌ File lampiran tidak ditemukan:", file_path)
    exit()


# BUAT EMAIL MULTIPART

msg = MIMEMultipart("mixed")
msg["From"] = "praktikum@local.test"
msg["To"] = "mahasiswa@local.test"
msg["Subject"] = "Data Mahasiswa - Praktikum SMTP MailHog"


# BODY EMAIL

isi_email = f"""
DATA MAHASISWA

Nama          : {nama}
NPM           : {npm}
Program Studi : {prodi}
Asal          : {asal}

Email ini dikirim menggunakan SMTP lokal dengan MailHog.
"""

msg.attach(MIMEText(isi_email, "plain"))


# ATTACHMENT

with open(file_path, "rb") as f:
    attachment = MIMEBase("application", "octet-stream")
    attachment.set_payload(f.read())

encoders.encode_base64(attachment)
attachment.add_header(
    "Content-Disposition",
    f'attachment; filename="{os.path.basename(file_path)}"'
)

msg.attach(attachment)


# KIRIM EMAIL

server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
server.send_message(msg)
server.quit()

print("✅ Email + attachment berhasil dikirim ke MailHog")
