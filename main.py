import src.caesar as caesar
import src.xor as xor

def main():
    while True:
        prompt=input("""Willkommen bei Simple Crypto Tools! Wähle eine Aktion aus:
        1. Caesarcode verschlüsseln | 2. - entschlüsseln | 3. - auto entschlüsseln |
        4. XOR verschlüsseln | 5. XOR entschlüsseln | 6. Programm schließen. """)
        
        match prompt:
            case "1":
                txt=input("""Welchen text möchtest du verschlüsseln? \nGib ihn hier ein. """)
                buchstabe=input("a wird zu ..")
                print(caesar.codiere(txt,buchstabe))
            case "2":
                txt=input("""Welchen text möchtest du entschlüsseln? \nGib ihn hier ein. """)
                buchstabe=input("a wird zu ..")
                print(caesar.decodiere(txt,buchstabe))
            case "3":
                txt=input("""Welchen text möchtest du auto-entschlüsseln? \nGib ihn hier ein. """)
                lang=input("Sprache des Textes (de/en): ")
                print(caesar.auto_decoder(txt, lang))
            case "4":
                txt=input("""Welchen text möchtest du verschlüsseln? \nGib ihn hier ein. """)
                key=input("Gib den key ein")
                print(xor.xor_encrypt(txt, key))
            case "5":
                txt=input("""Welchen text möchtest du entschlüsseln? \nGib ihn hier ein. """)
                key=input("Gib den key ein. ")
                print(xor.xor_decrypt(txt, key))
            case "6":
                exit()
            case _:
                print("Ungültige Eingabe. Tippe eine Zahl von 1 bis 4 ein.")

if __name__ == "__main__":
    main()