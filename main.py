import csv 
import json
import re
import getpass
import smtplib
from email.message import EmailMessage
from datetime import date
import time
import os


MAX_PER_DAY = 15
count_emails_today = 0

# stores the mail.txt file as mail
with open("mail.txt", "r", encoding='utf-8')as mailfile:
    mail = mailfile.read()
    onderwerp, text = mail.split("\n", 1)


# stores the my_info file as my_info
with open("my_info.json", "r", encoding="utf-8")as infofile:
    my_info = json.load(infofile)


# stores the bedrijven.csv file as b_i
with open("bedrijven.csv", newline="", encoding='utf-8-sig')as file:
    reader = csv.DictReader(file, delimiter=";")
    kolommen = reader.fieldnames
    b_i =[]
    for row in reader:
        b_i.append(row)

        if row["verstuurd_op"] == date.today().isoformat():
            count_emails_today +=1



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
    check_email = re.search(r"[\w.-]+@[\w.-]+\.\w+", row['email'])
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



def filter_dupes() -> list:
    """
    gives a list of ONLY the eligible rows 
    """
    seen = set()
    dubbel = set()
    fresh_elgible_rows = []

    for row in b_i:
        name = (row["email"])
        if not name in seen:
            seen.add(name)
            
        else:
            dubbel.add(row['email'])
            print(f"Dubbeladres: {row['email']} ")
    for row in save_elgible_rows():
        if not row['email'] in dubbel:
            fresh_elgible_rows.append(row)
    return fresh_elgible_rows



def upd_status(row) -> None:
    """
    updates the status and send date to the b_I row list 
    and then writes to the csv file holding the company info
    """
    row['status'] = "verstuurd"
    row['verstuurd_op'] = date.today().isoformat()

    if kolommen is None:
        raise SystemExit("bedrijven.csv heeft geen kolommen!")

    with open("bedrijven.tmp", "w", newline="", encoding="utf-8-sig")as writefile:
        writer = csv.DictWriter(
            writefile,
            fieldnames=kolommen,
            delimiter=";"   
        )
        writer.writeheader()
        writer.writerows(b_i)
    os.replace("bedrijven.tmp", "bedrijven.csv")
    
def format_email(row):
    """
    format the email, fill in the {} brackets with data
    """
    mail_setup = text.format(
        aanhef=aanhef(row),
        persoonlijke_zin=row["persoonlijke_zin"],
        bedrijf=row["bedrijf"],
        link_naar_github=my_info['github'],
        name=my_info['name'],
        phone_number=my_info['phone_number'],
        email=my_info['email'],
        linkedin=my_info['linkedin'],
    )
    msg = EmailMessage()
    msg["From"] = my_info['email']
    msg["To"] =  my_info['email']#row['email']
    msg["Subject"] = onderwerp
    msg.set_content(mail_setup)
    return msg

def main():
    """
    the main function that runs the whole program
    """
    local_count_emails_today = count_emails_today
    if local_count_emails_today < MAX_PER_DAY:
        placeholders = re.findall(r"\[[^\]]+\]",mail)
        if placeholders == None:
            password = getpass.getpass('insert google app password: ')
            try:
                with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                    server.login(my_info['email'], password)

                    for row in filter_dupes():
                        print(f"zou versturen naar: {row['bedrijf']} ({row['email']})")

                        # server.send_message(format_email(row))
                        # print(f"Verstuurd: {row['bedrijf']}")
                        time.sleep(1)

                        # upd_status(row)
                        # local_count_emails_today += 1

                        if local_count_emails_today >= MAX_PER_DAY:
                            print("Limit has been reached!")
                            break


            except smtplib.SMTPAuthenticationError:
                print("Incorrect *App Password*!")
        else:
            print("Missing parameters in mail.txt:", placeholders)
    else:
        print("You have reached the daily limit!")
if __name__ == "__main__":
    main()
