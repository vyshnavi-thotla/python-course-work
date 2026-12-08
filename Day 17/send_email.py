import smtplib
sender_mail = "vyshnavithotla@gmail.com"
receiver_mail = "vyshnavithotla@gmail.com"
password = "ryho wnbp aecn kllb"
msg ="""Hi dear,
Hope you are doing well.I am very excited to share this news with you.
I have just learnt to how to send Email using python built-in modules 
and i am very interested to learn new things ahead.

Thanks & Regard,
Vyshnavi Thotla"""
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(sender_mail,password)
server.sendmail(sender_mail,receiver_mail,msg)
server.quit()
print("Mail Sent Succesfully!")

#bulk email sending
import smtplib

sender = "sender@gmail.com"
password = "passkey"

contacts = [
    {"name": "user1_name", "email": "user1@gmail.com"},
    {"name": "user2_name", "email": "user2@gmail.com"},
    {"name": "user3_name", "email": "user3@gmail.com"},
]

server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(sender, password)

for contact in contacts:

    msg = f"""Hi {contact["name"]},

Hope you are doing well.

I am very excited to share this news with you.
I have just learnt how to send emails using Python.

Thanks & Regards,
Vyshnavi Thotla
"""

    server.sendmail(sender, contact["email"], msg)
    print(f"Mail sent to {contact['email']}")

server.quit()

print("All emails sent successfully!")


#sending attachment
import smtplib
from email.message import EmailMessage
sender = "sender@gmail.com"
receiver = "receiver@gmail.com"
password = "passkey"
# 1. Create a file containing prime numbers from 2 to 100
with open("prime_numbers.txt", "w") as file:
    for num in range(2, 101):
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            file.write(str(num) + "\n")

# 2. Create the email
msg = EmailMessage()
msg["From"] = sender
msg["To"] = receiver
msg["Subject"] = "Prime Numbers"
msg.set_content("""Hi,
Please find the prime numbers from 2 to 100 attached.

Thanks & Regards,
Vyshnavi Thotla
""")
# 3. Attach the file
with open("prime_numbers.txt", "rb") as file:
    file_data = file.read()
msg.add_attachment(
    file_data,
    maintype="text",
    subtype="plain",
    filename="prime_numbers.txt"
)
# 4. Send the email
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(sender, password)
server.send_message(msg)
server.quit()
print("Mail sent successfully with attachment!")