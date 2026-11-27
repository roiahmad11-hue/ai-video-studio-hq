import os
import smtplib
from email.message import EmailMessage
from email.utils import formatdate
from dotenv import load_dotenv # Disarankan: instal python-dotenv

# Muat variabel lingkungan dari file .env jika ada (disarankan untuk keamanan)
load_dotenv()

def send_ceo_notification(video_title, caption, hashtags, recipient_email="roiahmad11@gmail.com"):
    """
    Mengirim email notifikasi ke CEO menggunakan Gmail SMTP dan App Password.
    """
    # Konfigurasi SMTP Gmail
    smtp_server = "smtp.gmail.com"
    smtp_port = 587
    
    # Ambil kredensial dari variabel lingkungan (cara paling aman)
    # Anda harus mengatur GMAIL_USER (email Anda) dan GMAIL_APP_PASSWORD 
    # di lingkungan sistem atau file .env Anda.
    sender_email = os.environ.get("GMAIL_USER")
    app_password = os.environ.get("GMAIL_APP_PASSWORD")

    # Peringatan jika kredensial belum diatur
    if not sender_email or not app_password:
        print("Error: GMAIL_USER atau GMAIL_APP_PASSWORD belum diatur di environment variables.")
        print("Skrip tidak dapat mengirim email.")
        print(f"Detail Percobaan:\n- Judul: {video_title}\n- Penerima: {recipient_email}")
        return

    # Buat pesan email
    msg = EmailMessage()
    msg["Subject"] = f"[AI Studio HQ] Video Siap Upload: {video_title}"
    msg["From"] = f"AI Studio HQ <{sender_email}>"
    msg["To"] = recipient_email
    msg["Date"] = formatdate(localtime=True)

    # Gabungkan hashtag
    hashtags_line = " ".join(hashtags)

    # Isi body email
    body = (
        f"Halo CEO,\n\n"
        f"Video '{video_title}' telah selesai diproses oleh tim AI Studio.\n\n"
        f"Berikut adalah materi yang siap Anda unggah:\n\n"
        f"--- CAPTION ---\n"
        f"{caption}\n\n"
        f"--- HASHTAGS ---\n"
        f"{hashtags_line}\n\n"
        f"--- KETATAGAN ---\n"
        f"Silakan akses file video utama dan unggah secara manual ke saluran media sosial Anda.\n\n"
        f"Terima kasih,\n"
        f"Sistem Otomatisasi AI Studio"
    )
    msg.set_content(body)

    # Kirim email via SMTP
    try:
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls() # Aktifkan enkripsi TLS
            server.login(sender_email, app_password)
            server.send_message(msg)
            print(f"Email notifikasi berhasil dikirim ke {recipient_email} untuk video '{video_title}'.")
    except smtplib.SMTPException as e:
        print(f"Error saat mengirim email: {e}")
        print(f"Pastikan GMAIL_USER dan GMAIL_APP_PASSWORD sudah benar.")

if __name__ == "__main__":
    # --- CONTOH PENGGUNAAN ---
    # Bagian ini akan dijalankan jika skrip dieksekusi langsung.
    # Dalam workflow otomatis, fungsi ini akan dipanggil oleh n8n/Make dengan data dinamis.
    
    example_title = "3 Kesalahan Pemula Belajar AI"
    example_caption = "Belajar AI nggak harus rumit. Hindari 3 kesalahan ini biar progresmu jauh lebih cepat dan terasa hasilnya. Cek videonya sekarang!"
    example_hashtags = ["#AI", "#TipsAI", "#Produktivitas", "#KreatorKonten", "#BelajarAI"]
    example_recipient = "roiahmad11@gmail.com"

    print("Menjalankan skrip pengiriman email...")
    send_ceo_notification(
        video_title=example_title,
        caption=example_caption,
        hashtags=example_hashtags,
        recipient_email=example_recipient
    )
    print("Skrip selesai.")

