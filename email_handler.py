import imaplib
import email

# Configuration
EMAIL_ADDRESS = "vinodr0105@gmail.com"
EMAIL_PASSWORD = "tmlcwzqyqisdsrhd"
IMAP_SERVER = "imap.gmail.com"

def connect_to_email():
    # Connect to the IMAP server and log in
    mail = imaplib.IMAP4_SSL(IMAP_SERVER)
    mail.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
    return mail

def fetch_emails(mail):
    mail.select("inbox")
    result, data = mail.search(None, "UNSEEN")

    email_ids = data[0].split()
    emails = []

    for email_id in email_ids:
        result, msg_data = mail.fetch(email_id, "(RFC822)")
        msg = email.message_from_bytes(msg_data[0][1])

        email_info = {
            "id": email_id.decode() if isinstance(email_id, bytes) else str(email_id),
            "from": msg["From"],
            "subject": msg["Subject"],
            "body": ""
        }

        if msg.is_multipart():
            for part in msg.walk():
                if part.get_content_type() == "text/plain":
                    payload = part.get_payload(decode=True)
                    if payload:
                        email_info["body"] = payload.decode(errors="ignore")
                    break
        else:
            payload = msg.get_payload(decode=True)
            if payload:
                email_info["body"] = payload.decode(errors="ignore")

        emails.append(email_info)

    return emails
