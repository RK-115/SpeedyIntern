import csv 

with open("mail.txt", "r")as mailfile:
    mail = mailfile.read()



with open("bedrijven.csv", newline="")as file:
    reader = csv.DictReader(file, delimiter=";")
    b_I =[]
    for row in reader:
        b_I.append(row)

# print(b_I[1]['bedrijf'])



def aanhef(): #aanhef bedrijf en persoonlijke_zin
    for row in b_I:
        if not row["contactpersoon"]:
            return f"Beste team van {row["bedrijf"]}"
        else:
            return  f"Beste {row["contactpersoon"]}"

print(aanhef())


        
# print(mail.format())
