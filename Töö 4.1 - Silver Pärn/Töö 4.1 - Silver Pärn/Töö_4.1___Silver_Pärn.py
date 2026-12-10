# Ülesanne 13. Euroopa pealinnad

pealinnad = ["Tallinn", "Riia", "Vilnius", "Helsingi", "Oslo", "Stockholm", "Berliin", "Pariis", "Rooma", "Madrid"]  # Loob kümne pealinnaga listi

for linn in pealinnad:  # Läbib kõik listis olevad linnad
    print(linn)  # Kuvab iga linna eraldi

pealinnad.sort()  # Sorteerib linnad tähestiku järgi

print("\nSorteeritud pealinnad:")  # Kuvab pealkirja

for linn in pealinnad:  # Läbib sorteeritud listi
    print(linn)  # Kuvab linna nime

for i in range(2):  # Kordab kahe uue pealinna lisamist
    linn = input("Sisesta Euroopa pealinn: ").capitalize()  # Küsib pealinna

    while linn in pealinnad:  # Kontrollib, kas linn on juba listis
        print("See pealinn on juba loendis!")  # Kuvab veateate
        linn = input("Sisesta muu pealinn: ").capitalize()  # Küsib uut linna

    pealinnad.append(linn)  # Lisab uue pealinna listi

pealinnad.sort()  # Sorteerib täiendatud listi uuesti

print("\nEuroopa pealinnad:")  # Kuvab pealkirja

for i in range(len(pealinnad)):  # Läbib kõik listi indeksid
    print(i + 1, pealinnad[i])  # Kuvab järjekorranumbri ja linna nime

print("Meie loendis on", len(pealinnad), "Euroopa pealinna.")  # Kuvab linnade koguarvu


# Lisaülesanne

while True:  # Kordab menüüd kuni väljumiseni
    print("\n1 - Lisa pealinn")  # Kuvab lisamise valiku
    print("2 - Muuda pealinna")  # Kuvab muutmise valiku
    print("3 - Kuva pealinnad")  # Kuvab listi vaatamise valiku
    print("0 - Välju")  # Kuvab väljumise valiku

    valik = input("Tee valik: ")  # Küsib kasutaja valikut

    if valik == "1":  # Kontrollib lisamise valikut
        linn = input("Sisesta pealinn: ").capitalize()  # Küsib uut linna

        while linn in pealinnad:  # Kontrollib, kas linn on juba listis
            print("See pealinn on juba loendis!")  # Kuvab veateate
            linn = input("Sisesta muu pealinn: ").capitalize()  # Küsib uut linna

        pealinnad.append(linn)  # Lisab uue linna listi

    elif valik == "2":  # Kontrollib muutmise valikut
        vana = input("Millist linna muudad? ").capitalize()  # Küsib muudetavat linna

        if vana in pealinnad:  # Kontrollib linna olemasolu listis
            uus = input("Sisesta uus linn: ").capitalize()  # Küsib uut nime

            while uus in pealinnad:  # Kontrollib, kas uus linn on juba listis
                print("See pealinn on juba loendis!")  # Kuvab veateate
                uus = input("Sisesta muu pealinn: ").capitalize()  # Küsib uut linna

            pealinnad[pealinnad.index(vana)] = uus  # Asendab vana linna uuega

        else:  # Kui linna listis pole
            print("Linna ei leitud!")  # Kuvab veateate

    elif valik == "3":  # Kontrollib kuvamise valikut
        pealinnad.sort()  # Sorteerib linnad tähestiku järgi

        for linn in pealinnad:  # Läbib kõik linnad
            print(linn)  # Kuvab linna nime

        print()  # Jätab tühja rea
        print("Meie loendis on", len(pealinnad), "Euroopa pealinna.")  # Kuvab pealinnade koguarvu

    elif valik == "0":  # Kontrollib väljumise valikut
        break  # Lõpetab menüü tsükli

    else:  # Kui valik ei vasta ühelegi tingimusele
        print("Vale valik!")  # Kuvab veateate
print()

# Ülesanne 15. Võrdse pikkusega sõned

loendid = [  # Loob kolm erinevat sõnaloendit
    ["tamm", "taevas", "elevant"],
    ["a", "aa", "aaa", "aaaa", "aaaaa"],
    ["qweasdqweas", "q", "rteww", "ewqqqqq"]
]

for sõned in loendid:  # Läbib kõik kolm loendit
    pikim = 0  # Määrab alguses suurimaks pikkuseks nulli

    for sõna in sõned:  # Läbib loendis olevad sõned
        if len(sõna) > pikim:  # Kontrollib, kas sõna on senisest pikem
            pikim = len(sõna)  # Salvestab pikima sõna pikkuse

    for i in range(len(sõned)):  # Läbib kõik sõnede indeksid
        puuduv = pikim - len(sõned[i])  # Arvutab puuduvate märkide arvu
        sõned[i] = sõned[i] + "_" * puuduv  # Lisab vajalikud alakriipsud

    print(sõned)  # Kuvab muudetud loendi
print()

# Ülesanne 16. Nime kontroll

nimi = input("Sisesta oma nimi: ")  # Küsib kasutajalt nime

while not nimi.isalpha():  # Kontrollib, kas nimes on ainult tähed
    print("Nimi peab sisaldama ainult tähti!")  # Kuvab veateate
    nimi = input("Sisesta oma nimi uuesti: ")  # Küsib nime uuesti

nimi = nimi.capitalize()  # Muudab nime algustähe suureks

print("Tere,", nimi + "!")  # Tervitab kasutajat

täishäälikud = "aeiouõäöü"  # Määrab eesti keele täishäälikud
täishäälikute_arv = 0  # Loob täishäälikute loenduri
kaashäälikute_arv = 0  # Loob kaashäälikute loenduri

for täht in nimi.lower():  # Läbib nime tähed väiketähtedena
    if täht in täishäälikud:  # Kontrollib, kas täht on täishäälik
        täishäälikute_arv += 1  # Suurendab täishäälikute arvu
    else:  # Kui tegemist pole täishäälikuga
        kaashäälikute_arv += 1  # Suurendab kaashäälikute arvu

print("Tähtede arv:", len(nimi))  # Kuvab tähtede koguarvu
print("Täishäälikuid:", täishäälikute_arv)  # Kuvab täishäälikute arvu
print("Kaashäälikuid:", kaashäälikute_arv)  # Kuvab kaashäälikute arvu

tähed = []  # Loob tühja listi erinevate tähtede jaoks

for täht in nimi.lower():  # Läbib kõik nime tähed
    if täht not in tähed:  # Kontrollib, kas täht puudub listist
        tähed.append(täht)  # Lisab tähe listi

tähed.sort()  # Sorteerib tähed tähestiku järgi

print("Tähed ilma kordusteta:", tähed)  # Kuvab sorteeritud tähed

korduvad = []  # Loob korduvate tähtede listi

for täht in tähed:  # Läbib kõik erinevad tähed
    if nimi.lower().count(täht) > 1:  # Kontrollib, kas täht esineb mitu korda
        korduvad.append(täht)  # Lisab korduva tähe listi

print("Korduvad tähed:", korduvad)  # Kuvab korduvad tähed
print()

# Ülesanne 17. Töötajate andmed

nimed = ["Martin", "Karl", "Anna", "Laura", "Alex"]  # Loob töötajate nimede listi
palgad = [1500, 1800, 2200, 1700, 3000]  # Loob töötajate palkade listi
vanused = [25, 30, 28, 24, 35]  # Loob töötajate vanuste listi

suurim_palk = max(palgad)  # Leiab suurima palga
indeks = palgad.index(suurim_palk)  # Leiab suurima palga indeksi

print("Suurima palgaga töötaja:", nimed[indeks])  # Kuvab suurima palgaga töötaja
print("Suurim palk:", suurim_palk, "€")  # Kuvab suurima palga

keskmine_palk = sum(palgad) / len(palgad)  # Arvutab keskmise palga

print("Keskmine palk:", round(keskmine_palk, 2), "€")  # Kuvab keskmise palga

üle_keskmise = 0  # Loob üle keskmise teenivate töötajate loenduri

vanused_üle = []  # Loob üle keskmise teenivate töötajate vanuste listi
vanused_alla = []  # Loob kuni keskmist palka teenivate töötajate vanuste listi

for i in range(len(palgad)):  # Läbib kõik töötajate indeksid
    if palgad[i] > keskmine_palk:  # Kontrollib, kas palk ületab keskmist
        üle_keskmise += 1  # Suurendab töötajate loendurit
        vanused_üle.append(vanused[i])  # Lisab töötaja vanuse esimesse listi
    else:  # Kui palk on keskmine või sellest väiksem
        vanused_alla.append(vanused[i])  # Lisab töötaja vanuse teise listi

print("Üle keskmise teenib:", üle_keskmise, "töötajat")  # Kuvab töötajate arvu

keskmine_vanus_üle = sum(vanused_üle) / len(vanused_üle)  # Arvutab esimese grupi keskmise vanuse
keskmine_vanus_alla = sum(vanused_alla) / len(vanused_alla)  # Arvutab teise grupi keskmise vanuse

print("Üle keskmise teenivate keskmine vanus:", round(keskmine_vanus_üle, 2))  # Kuvab esimese grupi tulemuse
print("Kuni keskmist palka teenivate keskmine vanus:", round(keskmine_vanus_alla, 2))  # Kuvab teise grupi tulemuse
print()

# Ülesanne 18. Arva sõna ära

import random  # Impordib juhuslike valikute mooduli

sõnad = ["arvuti", "telefon", "programm", "internet", "klaviatuur"]  # Loob võimalike sõnade listi

sõna = random.choice(sõnad)  # Valib listist juhusliku sõna

arvatud = []  # Loob tühja listi arvatud sõna jaoks
valed = []  # Loob tühja listi valede tähtede jaoks
katsed = 0  # Määrab katsete algarvuks nulli

for i in range(len(sõna)):  # Kordab tsüklit vastavalt sõna pikkusele
    arvatud.append("_")  # Lisab iga tähe asemele alakriipsu

print("ARVA SÕNA ÄRA!")  # Kuvab mängu pealkirja

while "_" in arvatud:  # Kordab mängu, kuni sõnas on alakriipse

    print(" ".join(arvatud))  # Kuvab sõna praeguse seisu
    if len(valed) > 0:  # Kontrollib, kas listis on valesid tähti
            print("Valed tähed:", valed)  # Kuvab valed tähed

    täht = input("Sisesta täht: ").lower()  # Küsib kasutajalt tähte

    if len(täht) != 1 or not täht.isalpha():  # Kontrollib sisendi korrektsust
        print("Sisesta ainult üks täht!")  # Kuvab veateate
        continue  # Alustab uut kordust

    if täht in arvatud or täht in valed:  # Kontrollib, kas tähte on juba pakutud
        print("Seda tähte oled juba pakkunud!")  # Kuvab korduva pakkumise teate
        continue  # Alustab uut kordust

    katsed += 1  # Suurendab katsete arvu ühe võrra

    if täht in sõna:  # Kontrollib, kas täht esineb sõnas

        for i in range(len(sõna)):  # Läbib kõik sõna indeksid
            if sõna[i] == täht:  # Kontrollib tähe asukohta sõnas
                arvatud[i] = täht  # Asendab alakriipsu õige tähega

        print("Õige täht!")  # Teavitab õigest pakkumisest

    else:  # Kui tähte sõnas ei esine
        valed.append(täht)  # Lisab tähe valede tähtede listi
        print("Vale täht!")  # Teavitab valest pakkumisest

print("Arvasid sõna ära:", sõna)  # Kuvab äraarvatud sõna
print("Katsete arv:", katsed)  # Kuvab kasutatud katsete arvu