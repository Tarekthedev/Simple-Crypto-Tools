import string 
abc=string.ascii_lowercase

def caesarcode(buchstabe:str) -> dict: 
    global klar
    buchstabe=buchstabe.lower()
    i=abc.index(buchstabe)     #i ist die nummer vom buchstaben-parameter
    geheim=abc[i:]+abc[:i]   #das alphabet wird zusammengebaut.
    code_dict={}                     #leeres wörterbuch erstellen
    code_dict = zip(abc,geheim)       #füllt wörterbuch 
    code_dict = dict(code_dict) | dict(zip(abc.upper(),geheim.upper()))
    return code_dict                 

def codiere(text: str, buchstabe:str) -> str : 
    """Codiert text. 
    Beispiel codiere("Hallo","b") gibt "ibmmp" zurück"""
    #text=text.lower()           #in kleinbuchstaben machen
    geheim=""
    codedict=caesarcode(buchstabe)
    for b in text:
        if b in codedict:
            neu=codedict[b]
        else:
            neu=b
        geheim+=neu
    return geheim

def decodiere(geheim:str, buchstabe:str):  
    code = caesarcode(buchstabe)
    decode = {v: k for k, v in code.items()}
    return codiere(geheim, decode[buchstabe])

def auto_decoder(txt:str) :
    """Aufgrund Häufikeiten bestimmter wörter wie 'und' 
    erkennt die Funktion welche entschlüsselung richtig ist.
    Es funktioniert dewegen nur bei langen Texten und nicht bei einzelenen Wörtern"""
    
    häufige_wörter=["aber", "als", "am", "an", "andere", "aus", "bis", "bin",
"bist", "da", "das", "dass", "dem", "den", "der", "des",
"die", "dies", "doch", "du", "durch", "ein", "eine", "einer",
"eines", "er", "es", "etwas", "für", "gegen", "hat", "hatte",
"haben", "hier", "ich", "im", "in", "ins", "ja", "jede",
"jeder", "jedes", "kein", "keine", "kann", "können", "man",
"mehr", "mein", "mit", "muss", "müssen", "nach", "nicht",
"noch", "nur", "ob", "oder", "ohne", "sein", "seine", "sich",
"sie", "sind", "so", "über", "um", "uns", "unter", "vom",
"von", "vor", "war", "waren", "was", "welche", "wenn", "wer",
"wie", "wir", "wo", "zu", "zum", "zur", "zwischen"]
    
    alpha=string.ascii_lowercase
    alpha_dict={}
    for b in alpha:
        alpha_dict[b]=0 #füllt alpha_dict mit buchstaben

    for key in alpha_dict:
        ntxt=codiere(txt,key)
        for wort in häufige_wörter:
            if wort in ntxt:
                alpha_dict[key]+=1 
            else:
                continue
    sortiert = dict(sorted(alpha_dict.items(), key=lambda x: x[1], reverse=True)) #sortiert dict
    return(codiere(txt,next(iter(sortiert)))) #gibt decodierten text zurück das next() Ding ist um ersten key namen von dict zu finden
    #print(autoDeEncrypter("jcnnq fcu ku c vgzv wpf qfgt dgk cwh."))




if __name__=="__main__":
    print("Falsche Datei.")

