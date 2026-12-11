import csv

#Variablerr bkhwaghj
lagret_element = False
har_lest = False
menyløkke = True
bekreftelse = False

#Funksjon for Lesing av CSV
def Lesecsv():
        #Global slik at den kan brukes utafor funksjoner, fordi globalt
        global reader
        global elementer
        global gamlecsv
        #R for read siden vi skal bare lesee
        #Utstyr er skrevet med stor U men det går bra, bare husk på det.
        with open('Utstyr.csv', 'r', newline="", encoding="utf-8") as file:
            reader = csv.reader(file, delimiter=";")
            #For en rar grunn så må elementer gå først ellers fungerer ikke det.
            elementer = list(reader)
            gamlecsv = list(reader)

def registrer_element(id, navn, kategori, antall):
    #Legger inputsa som en liste
    nyelement =([id, navn, kategori, antall])
    elementer.append(nyelement)   

def lagre_ny_fil(id, navn, kategori, antall):
    #Lager en ny fil
    with open("utstyr_oppdatert.csv", "w", newline="", encoding="utf-8") as file:
        #Delimiter velger hvordan det skales deles opp, vi trenger semikoloner
        nyfil = csv.writer(file, delimiter=";")
        nyfil.writerows(elementer)

    print("Ny CSV fil er opprettet ved navnet utstyr_oppdatert.csv")        

while menyløkke == True:
    print("""
    1.Les CSV Fil
    2.Vis Innholdet
    3.Registrer element
    4.Lagre som ny CSV fil
    5.Avslutt
    """)
    try:
        valg = (int(input("Valg: ")))
    except:
        print("Skriv nummer bare.")
    if valg == 1:
        print("Leser CSV Filen..")
        Lesecsv()
        har_lest = True

       

    elif valg == 2:
        print("| Vising av innholdet |")
    
        try:
            hvilkecsv = input("Hvilke csv fil du se på (nye eller gamle): ")
        except:
            print("Prøv igjen, det var ikke en valg")
            hvilkecsv = input("Hvilke csv fil du se på (nye eller gamle): ")
        #nye henter elemtenter variablen som tar den gamle og legger på de nye elemetnee, vises bare vis legger til element med valg 3
        #Gamle viser det som var i Utstyr.csv
        if hvilkecsv == "nye" and lagret_element == True:
            csvfilen = elementer
        elif hvilkecsv == "gamle":
            csvfilen = gamlecsv
        else:
            #Vi lager "error" slik vi bruke den for "and" statement
            print("Den nye har ikke blitt skrevet enda / opprettet")    
            csvfilen = "error"

        
        if har_lest == True and csvfilen != "error":
            try:
                for rad in csvfilen:
                    print(rad)
            except:
                print("Prøv igjen, det var ikke en valg")
        else:
            print("Det er ikke noe lagret.")


    elif valg == 3:
        if har_lest == True:
            print("| Registrer element |")
            id=input("Skriv ID: ")
            navn=input("Skriv navn: ")
            kategori=input("Skriv kategori: ")
            antall=input("Skriv antall: ")   
            
            registrer_element(id, navn, kategori, antall)
            print("Element lagret.") 
            lagret_element = True
            #Input for id, navn, kategori og antall. Elementet legges til i den innleste datastrukturen. 
        else:
            print("Les filen først med valg 1!")

    elif valg == 4:
        #Lagre til ny CSV-fil med navnet utstyr_oppdatert.csv som tar med de opprinnelige og nye elementene
        #Den må gi beskjed før den skal lages. confirm
        print("Lagrer som en ny CSV fil..")
        try:
            bekreftelse = bool(input("Vil du lagre som en ny fil? (True/False): "))
        except:
            print("True/False Bare.")

        if bekreftelse == True:
            if lagret_element == True:
                lagre_ny_fil(id, navn, kategori, antall)
            else:
                print("Du må lage ett element først på valg 3.")


    elif valg == 5:
        print("Avslutter")
        menyløkke = False
        break

    else:
        print(valg, "er ikke en valg")