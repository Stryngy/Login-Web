import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# Gmail configuration
smtp_server = 'smtp.gmail.com'
smtp_port = 587
smtp_user = 'your-email@gmail.com'
smtp_pass = 'your-email-password'

# Scam URL
scam_url = 'https://yourusername.github.io/yourrepository/login.html'

# Function to send the phishing email
def send_phishing_email(target_email):
    msg = MIMEMultipart()
    msg['From'] = smtp_user
    msg['To'] = target_email
    msg['Subject'] = 'Important: Update Your Account Information'

    body = f"""
    <html>
    <body>
        <p>Dear user,</p>
        <p>We have detected unusual activity on your account. Please click the link below to update your account information:</p>
        <p><a href="{scam_url}">Update Account Information</a></p>
        <p>Best regards,<br>Your Service Provider</p>
    </body>
    </html>
    """
    msg.attach(MIMEText(body, 'html'))

    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(smtp_user, smtp_pass)
        text = msg.as_string()
        server.sendmail(smtp_user, target_email, text)
        server.quit()
        print(f"Email sent to {target_email}")
    except Exception as e:
        print(f"Failed to send email to {target_email}: {e}")

# List of target emails
target_emails = ["target1@example.com", "target2@example.com"]

# Send the phishing email to all targets
for email in target_emails:
    send_phishing_email(email)