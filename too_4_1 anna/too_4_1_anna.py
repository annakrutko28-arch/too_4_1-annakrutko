#too 4.1
#2.2
nimed =["Anna", "Anna", "Egor", "Martin", "Maria", "Nagja", "Bogdan"] #kordustega nimede loetelu
kordusteta_nimed = [] #tühi loend

for nimi in nimed:  #käime nimede nimekirjas olevad nimed läbi.
    if nimi not in kordusteta_nimed: #kontrollime, kas nimi on uues nimekirjas.
        kordusteta_nimed.append(nimi) #nimekirja lisamine
print("Nimed ilma kordusteta:", kordusteta_nimed) #duplikaatideta loend

#2.3
vanused = [17, 18, 19, 20, 17, 22, 21, 18] #nimede loetelu

print("Suurim vanus:", max(vanused)) #väljastame suurima vanuse
print("väikesim vanus:", min(vanused)) #väljastame noorima vanuse
print("kogusumma:", sum(vanused)) #väljastame vanuste summa
print("keskmine vanus:", sum(vanused) / len(vanused)) #keskmise vanuse arvutamine

#3
arvud = [18, 19, 32, 41, 52, 12] #arvude loetelu

for arv in arvud: #käime läbi iga arvu loendis.
    print("*" * arv) #kuva nii palju tärne, kui arv ette näeb

#16
import random #juhuslikud väärtused

vastused = ["Jah, kindlasti!", "Jah!", "Võib-olla!", "Ei!"] #võimalike vastuste loetelu

kusimus = input("Küsi küsimus: ") #esitame küsimuse.

print(random.choice(vastused)) #vali loendist üks vastus ja kuva see

#11
tähed = [] #tühi loend

for täht in "abcdefghijklmnopqrstuvwxyz": #see käib ükshaaval läbi kõik inglise tähestiku tähed.
    tähed.append(täht) #lisab iga tähe loendisse

print("tähestik:", tähed) #väljastab tähtede loendi

teine_loend = [] #teine tühi loend

for i in range(1, 27): #tsükkel arvudega 1-st 27-ni
    teised_tähed = chr(96 + i ) * i #teisendab arvu täheks ja kordab seda tähte i väärtusega võrdse arvu kordi.
    teine_loend.append(teised_tähed) #lisab tuvastatud korduva tähe teise loendisse.

print(random.choice(vastused)) #мalib loendist vastused juhuslikult ühe elemendi

