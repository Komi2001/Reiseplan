# reiseplan.py

def main():
    # Liste som skal lagre alle reiser
    reiser = []

    # Be brukeren legge inn 5 reiser
    for i in range(5):
        print(f"\nRegistrer reise {i+1}:")
        reisemal = input("Hvor skal du reise? ")
        klaer = input("Hvilke klær må du pakke? ")
        dato = input("Når reiser du? (dd.mm.åååå) ")

        reise = {
            "reisemål": reisemal,
            "klær": klaer,
            "dato": dato
        }

        reiser.append(reise)

    # Skriv ut alle reiser
    print("\nDine reiser:")
    for i, reise in enumerate(reiser, start=1):
        print(f"\nReise {i}:")
        for kategori, verdi in reise.items():
            print(f"  {kategori.capitalize()}: {verdi}")

    # La brukeren velge informasjon
    while True:
        print("\nVil du hente ut informasjon om en reise?")
        print("Skriv 'nei' for å avslutte.")
        valg = input("ja/nei: ").strip().lower()

        if valg == "nei":
            break

        try:
            reise_nr = int(input("Hvilken reise (1-5)? ")) - 1
            if not 0 <= reise_nr < len(reiser):
                print("Ugyldig reisnummer.")
                continue

            kategori = input("Hva vil du se? (reisemål/klær/dato): ").strip().lower()
            if kategori not in reiser[reise_nr]:
                print("Ugyldig kategori.")
                continue

            print(f"\n{kategori.capitalize()} for reise {reise_nr+1}: {reiser[reise_nr][kategori]}")

        except ValueError:
            print("Du må skrive inn gyldige tall.")

        # Gi mulighet til å endre en plan
        endre = input("\nVil du endre denne reisen? (ja/nei): ").strip().lower()
        if endre == "ja":
            ny_verdi = input(f"Skriv inn ny verdi for {kategori}: ")
            reiser[reise_nr][kategori] = ny_verdi
            print(f"Reise {reise_nr+1} oppdatert!")

    # Til slutt skriv ut alle reiser på nytt
    print("\nOppdatert reiseplan:")
    for i, reise in enumerate(reiser, start=1):
        print(f"\nReise {i}:")
        for kategori, verdi in reise.items():
            print(f"  {kategori.capitalize()}: {verdi}")


if __name__ == "__main__":
    main()
