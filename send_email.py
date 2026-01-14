import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import logging

def send_email(name, email, message):
    my_email = os.environ.get("MY_EMAIL")
    my_password = os.environ.get("MY_APP_PASSWORD") 
    msg = MIMEMultipart("alternative")
    msg["Subject"] = "New Contact Form Message"
    msg["From"] = my_email
    msg["To"] = my_email

    text_body = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"
    msg.attach(MIMEText(text_body, "plain", "utf-8"))

    try:
        with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
            connection.starttls() 
            connection.login(my_email, my_password)
            connection.sendmail(
                from_addr=my_email,
                to_addrs=my_email, # Sending it to himself
                msg=msg.as_string()
            )
        return True
    except Exception as e:
        logging.error("Failed to send email", exc_info=True)
        print(f"FFailed to send email: {e}")
        return False