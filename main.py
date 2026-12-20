import csv 
import json
import re
import getpass
import smtplib
from email.message import EmailMessage
from datetime import date


# stores the mail.txt file as mail
with open("mail.txt", "r")as mailfile:
    mail = mailfile.read()

# stores the my_info file as my_info
with open("my_info.json", "r", encoding="utf-8")as infofile:
    my_info = json.load(infofile)


# stores the bedrijven.csv file as b_i
with open("bedrijven.csv", newline="")as file:
    reader = csv.DictReader(file, delimiter=";")
    b_i =[]
    for row in reader:
        b_i.append(row)


def aanhef(row) -> str :
    """
    aanhef bedrijf en persoonlijke_zin
    """
    if not row["contactpersoon"]:
        return f"Beste team van {row['bedrijf']}"
    else:
        return f"Beste {row['contactpersoon']}"


def check_elgibility(row) -> bool:
    """
    check if the company is elgible
    """
    check_email = re.search(r"\w+@\w+\.\w", row['email'])
    if not check_email == None:
        if row['persoonlijke_zin']:
            if not row['status']:
                return True
    return False

def save_elgible_rows() -> list:
    elgible_rows = []
    for row in b_i:
        if check_elgibility(row):
            elgible_rows.append(row)
    return elgible_rows

def format_email(row):
    """
    format the email, fill in the {} brackets with data
    """
    mail_setup = mail.format(
        aanhef=aanhef(row),
        persoonlijke_zin=row["persoonlijke_zin"],
        bedrijf=row["bedrijf"],
        name=my_info['name'],
        phone_number=my_info['phone_number'],
        email=my_info['email'],
        linkedin=my_info['linkedin'],
    )
    return mail_setup

def filter_dupes():
    seen = set()
    elgible_rows = save_elgible_rows()
    fresh_elgible_rows = []
    for row in elgible_rows:
        name = (row["bedrijf"])
        if not name in seen:
            seen.add(name)
            fresh_elgible_rows.append(row)
    return fresh_elgible_rows



def upd_status(row) -> None:
    """
    updates the status and send date to the b_I row list 
    and then writes to the csv file holding the company info
    """
    row['status'] = "verstuurd"
    row['verstuurd_op'] = date.today().isoformat()

    with open("bedrijven.csv", "w", newline="", encoding="utf-8")as writefile:
        writer = csv.DictWriter(
            writefile,
            fieldnames=["bedrijf", "email", "contactpersoon", "persoonlijke_zin", "status", "verstuurd_op"],
            delimiter=";"
        )
        writer.writeheader()
        writer.writerows(b_i)


def emailsender():
    for row in filter_dupes():
        message = format_email(row)
        print(message)
        break


# handling password and email sending
msg = EmailMessage()
msg["From"] = "rkhachabi5@gmail.com"
msg["To"] = "rkhachabi5@gmail.com"
msg["Subject"] = "Test from Python"
msg.set_content("Hi, this is my first email from Python!")
print("your app password ",my_info['app_password'])
password = getpass.getpass('insert google app password: ')
with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login("rkhachabi5@gmail.com", password)
    server.send_message(msg)
