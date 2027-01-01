import scr.caesar as caesar

def main():
    while True:
        prompt=input("""Willkommen bei Simple Crypto Tools! Wähle eine Aktion aus:
          1. Caesarcode verschlüsseln | 2. - entschlüsseln | 3. - auto entschlüsseln | 4. Programm schließen. """)
        
        match prompt:
            case "1":
                txt=input("""Welchen text möchtest du verschlüsseln? \nGib ihn hier ein.""")
                buchstabe=input("a wird zu ..")
                print(caesar.codiere(txt,buchstabe))
            case "2":
                txt=input("""Welchen text möchtest du entschlüsseln? \nGib ihn hier ein.""")
                buchstabe=input("a wird zu ..")
                print(caesar.decodiere(txt,buchstabe))
            case "3":
                txt=input("""Welchen text möchtest du auto-entschlüsseln? \nGib ihn hier ein.""")
                lang=input("Sprache des Textes (de/en): ")
                print(caesar.auto_decoder(txt, lang))
            case "4":
                exit()
            case _:
                print("Ungültige Eingabe. Tippe eine Zahl von 1 bis 4 ein.")

if __name__ == "__main__":
    main()