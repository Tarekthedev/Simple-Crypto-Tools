import scr.caesar as caesar

def main():
    while True:
        prompt=input("""Willkommen bei Simple Crypto Tools! Wähle eine Aktion aus:
          1. Caesarcode verschlüsseln | 2. - entschlüsseln | 3. - Auto Entschlüsseln | 4. Programm schließen. """)
        
        match int(prompt):
            case 1:
                txt=input("""Welchen text möchtest du verschlüsseln? \nGib ihn hier ein.""")
                buchstabe=input("a wird zu ..")
                print(caesar.codiere(txt,buchstabe))
            case 2:
                txt=input("""Welchen text möchtest du entschlüsseln? \nGib ihn hier ein.""")
                buchstabe=input("a wird zu ..")
                print(caesar.decodiere(txt,buchstabe))
            case 3:
                txt=input("""Welchen text möchtest du auto-entschlüsseln? \nGib ihn hier ein.""")
                print(caesar.auto_decoder(txt))
            case 4:
                exit()

if __name__ == "__main__":
    main()