# Simple Crypto Tools

[Deutsch](#deutsch) | [English](#english)

## Deutsch

Ein kleines, interaktives Python-Konsolenprogramm für die Caesar-Verschlüsselung. Es kann Texte verschlüsseln, entschlüsseln und eine mögliche Entschlüsselung anhand häufiger deutscher oder englischer Wörter automatisch schätzen.

> **Hinweis:** Die Caesar-Verschlüsselung ist unsicher und nur für Lern- und Demonstrationszwecke geeignet. Verwende sie nicht zum Schutz vertraulicher Daten.

### Voraussetzungen

- Python 3.10 oder neuer
- Keine zusätzlichen Pakete erforderlich

### Starten

Klone oder lade das Repository herunter, wechsle im Terminal in den Projektordner und starte:

```bash
python main.py
```

Unter Windows kannst du stattdessen auch `py main.py` verwenden. Starte das Programm aus dem Projektordner, damit die Wortlisten für die automatische Entschlüsselung gefunden werden.

### Funktionen

Nach dem Start stehen folgende Aktionen zur Auswahl:

1. **Verschlüsseln** – Gib den Text und den Buchstaben ein, auf den `a` abgebildet werden soll. Beispiel: `b` verschiebt `a` auf `b`.
2. **Entschlüsseln** – Gib den Geheimtext und denselben Verschiebungsbuchstaben ein, der beim Verschlüsseln verwendet wurde.
3. **Automatisch entschlüsseln** – Gib einen Geheimtext und die Sprache (`de` oder `en`) ein. Das Programm versucht, die passende Verschiebung anhand häufiger Wörter zu erkennen. Das funktioniert in der Regel besser mit längeren Texten als mit einzelnen Wörtern.
4. **Schließen** – Beendet das Programm.

Buchstaben außerhalb des englischen Alphabets sowie Leerzeichen und Satzzeichen bleiben unverändert.

### Projektstruktur

```text
.
├── main.py
└── scr/
    ├── caesar.py
    └── common_words.json
```

### Lizenz
Dieses Projekt ist unter der MIT-Lizenz lizenziert. Siehe die [LICENSE](LICENSE)-Datei für weitere Details.


## English

A small, interactive Python command-line program for Caesar ciphers. It can encrypt and decrypt text, and attempt to automatically infer a decryption using common German or English words.

> **Note:** The Caesar cipher is insecure and intended for learning and demonstration only. Do not use it to protect confidential data.

### Requirements

- Python 3.10 or newer
- No additional packages required

### Run

Clone or download this repository, open a terminal in the project directory, and run:

```bash
python main.py
```

On Windows, you can also use `py main.py`. Run the program from the project directory so that the word lists used by automatic decryption can be found.

### Features

After launch, choose one of these actions:

1. **Encrypt** – Enter the text and the letter that `a` should map to. For example, `b` shifts `a` to `b`.
2. **Decrypt** – Enter the ciphertext and the same shift letter that was used for encryption.
3. **Automatically decrypt** – Enter ciphertext and a language (`de` or `en`). The program tries to identify the shift using common words. This generally works better with longer texts than with single words.
4. **Exit** – Close the program.

Characters outside the English alphabet, as well as spaces and punctuation, are left unchanged.

### Project structure

```text
.
├── main.py
└── scr/
    ├── caesar.py
    └── common_words.json
```
### License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.