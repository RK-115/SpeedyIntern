import csv 
import json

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


def aanhef(row) -> str : #aanhef bedrijf en persoonlijke_zin
        if not row["contactpersoon"]:
            return f"Beste team van {row["bedrijf"]}"
        else:
            return f"Beste {row["contactpersoon"]}"


def format_email(row):
    mail_setup = mail.format(
        aanhef=aanhef(row),
        persoonlijke_zin=row["persoonlijke_zin"],
        bedrijf=row["bedrijf"],
        name=my_info['name']
    )
    return mail_setup

print(format_email(row))
