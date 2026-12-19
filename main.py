import csv 

with open("mail.txt", "r")as mailfile:
    mail = mailfile.read()



with open("bedrijven.csv", newline="")as file:
    reader = csv.DictReader(file, delimiter=";")
    b_I =[]
    for row in reader:
        b_I.append(row)




def aanhef(row) -> str : #aanhef bedrijf en persoonlijke_zin
        if not row["contactpersoon"]:
            return f"Beste team van {row["bedrijf"]}"
        else:
            return f"Beste {row["contactpersoon"]}"



print(mail.format(
        aanhef=aanhef(row),
        persoonlijke_zin=row["persoonlijke_zin"],
        bedrijf=row["bedrijf"]
        ))



