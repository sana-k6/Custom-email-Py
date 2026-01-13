import smtplib
import csv
from string import Template
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

mail = input("Enter your email address: ")
password = input("Enter your app password: ")
s = smtplib.SMTP(host="smtp.gmail.com", port=587)
s.starttls()
s.login(mail,password)

def read_template(fileName):
    with open(fileName,'r',encoding="utf-8") as file:
        content = file.read()
        return Template(content)

message_template = read_template('template.txt')

with open("details.csv",'r') as file:
    csv_reader = csv.reader(file, delimiter=',')
    next(csv_reader)

    for row in csv_reader:
        msg = MIMEMultipart()
        message = message_template.substitute(PERSON_NAME = row[0], MATH=row[1], ENG=row[2],SCI=row[3])

        msg['From'] = mail
        msg['To']=row[4]
        msg['Subject']="Mid Term Grades"
        msg.attach(MIMEText(message, 'plain'))
        s.send_message(msg)
        del msg  
s.quit()                          
        