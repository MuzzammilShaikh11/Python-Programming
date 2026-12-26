"""
Email Automation Tool
Dataset : CSV of students names and emails
Read csv
Auto-send personalised emails (using smtplib)
Add subject and message dynamically
"""

import pandas  as pd
from pathlib import Path
from email.message import EmailMessage
import smtplib
file_path = Path(__file__).parent/"Student.csv"
df = pd.read_csv(file_path)
print(df)
print(f"Total number of student records : {df.shape[0]}")
print()

for index , row in df.iterrows():
    print(f"Student {index+1} : {row["Student name"]}")
    print(f"Email address : {row["Email"]}")
    msg = EmailMessage()
    msg["From"] = "muzzammil.shaikh@walchandsangli.ac.in"
    msg["To"] = row["Email"]
    msg["Subject"] = str(input("Enter subject : "))
    mail_body = str(input("Compose message : "))
    mail_body = row["Student name"]+",\n"+mail_body
    msg.set_content(mail_body)
    print(msg)
    server = smtplib.SMTP("smtp.gmail.com" , 587)
    server.starttls()
    server.login("123" , "123")
    server.send_message(msg)
    server.quit()
    print()



