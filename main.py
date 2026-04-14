import random
def ladda_citat_fran_fil(filnamn):
    """
    laddar citaten från textfil

    parametrar:
    filnamnen(str) namnet att läsa ifrån
    returnerar:
    list: en lista med alla citat och tom lista om inte finns
    """
    try:
        with open(filnamn, "r", encoding="utf-8") as fil:
            fil.write
            rader = fil.readlines()
            #filtrera bort rader
            return [rad for rad in rader if rad.strip()]
    except FileNotFoundError:
                return[]

def spara_citat_till_fil(citatlista, filnamn):
    """
    sparar alla citat till textfil
    Parametrar:
    lista av citat som ska sparas (list)
    filnamn(str) namnet på filen att skriva till
    """
    with open(filnamn, "w", encoding="utf-8") as fil:

        def visa_alla_citat (citatlista):
            """
    skriver ut alla citat med numrering
    P:citatlista
    """
    if not citatlista:
        print("\n (Inga citat sparade ännu)")
        return
    print()
    for index, citat in enumerate(citatlista, start=1):
        print(f"{index}. {citat.strip()}")
        print()
def lagg_till_citat (citatlista):
    """
    För att lägga till ett citat i listan
    mata in författare och citat
    P:citatlistan(list): Listan som citatet ska läggas till i
    Returnerar true om citatet lades till, annars False
    """
    print()
    citat_text = input("Ange citatet: ").strip()
    if not citat_text:
        print("Citatet får inte vara tomt.")
        return False

    forfattare = input("Ange författare: ").strip()
    if not forfattare:
        print("Författaren får inte vara tom.")
        return False

    nytt_citat = f'"{citat_text}" - {forfattare}'
    citatlista.append(nytt_citat)
    print(f"\n  ✓ Citatet lades till!")
    return True

def slumpa_citat (citatlista):
    """
    visar ett slumpmässigt citat från listan
    """
    if not citatlista:
        print("\n (Inga citat att slumpa från)")
        return
    valt_citat = random.choice(citatlista)
    print(f"\n Slumpmässigt citat:\n {valt_citat.strip()}\n")

def visa_meny ():
    """skriver ut huvudmenyn"""
    print("=" * 40)
    print("Personlig Citatbank")
    print("=" * 40)
    print("1. Visa alla citat")
    print("2. Lägg till ett nytt citat")
    print("3. Slumpa ett citat")
    print("4. Avsluta")
def huvudprogram ():
    """huvudprogrammet som styr menyn och programflödet"""
    filnamn = "citat.txt"
    citatlista = ladda_citat_fran_fil(filnamn)
    antal = len(citatlista)
    print(f"\n Laddade {antal} citat från {filnamn}." if antal else
    f"\n Ingen sparad fil hittades - startar med tom lista.")

    while True:
        print()
        visa_meny()
        val = input("Ditt val (1-4):").strip()
        if val == "1":
            visa_alla_citat(citatlista)
        elif val == "2":
            lades_till = lagg_till_citat(citatlista)
            if lades_till:
                spara_citat_till_fil(citatlista, filnamn)
                print(f"Sparat till {filnamn}.")
        elif val == "3":
            slumpa_citat(citatlista)

        elif val == "4":
            print("\n Hejdå!")
            break
        else:
            print("Ogiltigt svar skriv 1, 2, 3 eller 4")
if  __name__ =="__main__":
    huvudprogram ()

