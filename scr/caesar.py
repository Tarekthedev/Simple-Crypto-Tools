import string 
import json



def caesarcode(buchstabe:str) -> dict: 
    abc=string.ascii_lowercase
    buchstabe=buchstabe.lower()
    i=abc.index(buchstabe)     #i ist die nummer vom buchstaben-parameter
    geheim=abc[i:]+abc[:i]   #das alphabet wird zusammengebaut.
    code_dict={}                    #leeres wörterbuch erstellen
    code_dict = zip(abc,geheim)       #füllt wörterbuch 
    code_dict = dict(code_dict) | dict(zip(abc.upper(),geheim.upper())) #verbindet die beiden dicts (klein und großbuchstaben)
    return code_dict                 

def codiere(text: str, buchstabe:str) -> str : 
    """Codiert text. 
    Beispiel codiere("Hallo","b") gibt "ibmmp" zurück"""
    geheim=""
    codedict=caesarcode(buchstabe)
    for b in text:
        if b in codedict:
            neu=codedict[b]
        else:
            neu=b
        geheim+=neu
    return geheim

def decodiere(geheim: str, buchstabe: str):
    abc=string.ascii_lowercase
    return codiere(geheim, abc[-abc.index(buchstabe) % 26])

def auto_decoder(txt:str,lang:str="de") -> str:
    """Aufgrund Häufikeiten bestimmter wörter wie 'und' 
    erkennt die Funktion welche entschlüsselung richtig ist.
    Es funktioniert dewegen nur bei langen Texten und nicht bei einzelenen Wörtern"""
    with open("scr/common_words.json", "r", encoding="utf-8") as f:
        data = json.load(f)
        de_common_words = data["de"]
        en_common_words = data["en"]
    if lang == "de":
        common_words = de_common_words
    elif lang == "en":
        common_words = en_common_words
    else:
        raise ValueError("Unsupported language. Please choose 'de' or 'en'.")
    alpha=string.ascii_lowercase
    alpha_dict={}
    for b in alpha:
        alpha_dict[b]=0 #füllt alpha_dict mit buchstaben
    for key in alpha_dict:
        ntxt=codiere(txt,key)
        for wort in common_words:
            if wort in ntxt:
                alpha_dict[key]+=1 
            else:
                continue
    sortiert = dict(sorted(alpha_dict.items(), key=lambda x: x[1], reverse=True)) #sortiert dict
    return(codiere(txt,next(iter(sortiert)))) #gibt decodierten text zurück, das next() ist um den ersten key namen von dict zu finden
    #beispiel: print(autoDeEncrypter("jcnnq fcu ku c vgzv wpf qfgt dgk cwh."))




if __name__=="__main__":
    print("Falsche Datei.")

