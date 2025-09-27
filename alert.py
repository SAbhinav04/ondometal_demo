

import sqlite3
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

DB_PATH = "inventory.db"


EMAIL_FROM = "your_email@gmail.com"
EMAIL_TO = "manager_email@example.com"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SMTP_USER = "your_email@gmail.com"
SMTP_PASSWORD = "your_smtp_app_password"  

def get_low_stock(db_path):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT product_name, stock_qty FROM Inventory WHERE stock_qty < 5 ORDER BY stock_qty ASC;")
    rows = cur.fetchall()
    conn.close()
    return rows

def send_email(subject, body, smtp_server, smtp_port, smtp_user, smtp_password, frm, to):
    msg = MIMEMultipart()
    msg['From'] = frm
    msg['To'] = to
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    with smtplib.SMTP(smtp_server, smtp_port) as s:
        s.starttls()
        s.login(smtp_user, smtp_password)
        s.sendmail(frm, [to], msg.as_string())

if __name__ == "__main__":
    low = get_low_stock(DB_PATH)
    if not low:
        print("No low-stock items found.")
    else:
        body_lines = ["⚠ Low Stock Alert", ""]
        for name, qty in low:
            body_lines.append(f"{name} → {qty} left")
        body = "\n".join(body_lines)
        print("Sending email with body:\\n", body)
        send_email("Low Stock Alert - Ondo Demo", body,
                   SMTP_SERVER, SMTP_PORT, SMTP_USER, SMTP_PASSWORD, EMAIL_FROM, EMAIL_TO)
        print("Email sent (if SMTP settings are correct).")
