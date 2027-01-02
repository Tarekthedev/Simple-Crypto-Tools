# Simple Crypto Tools

[Deutsch](#deutsch) | [English](#english)

## Deutsch

Ein kleines, interaktives Python-Konsolenprogramm. Aktuell unterstützt es die Caesar-Verschlüsselung sowie eine einfache XOR-Verschlüsselung. Texte lassen sich verschlüsseln und entschlüsseln; zusätzlich kann das Programm anhand häufiger deutscher oder englischer Wörter eine mögliche Caesar-Entschlüsselung schätzen.

> **Hinweis:** Die Caesar-Verschlüsselung ist unsicher und nur für Lern- und Demonstrationszwecke geeignet. Verwende sie nicht zum Schutz vertraulicher Daten.
>
> **Hinweis zur XOR-Verschlüsselung:** Die XOR-Funktion mit wiederholtem Schlüssel ist ebenfalls unsicher und nicht für sensible oder vertrauliche Daten gedacht. Sie eignet sich zum Verstehen des Verfahrens und für kleine Experimente. Verwende sie nicht zum Schutz vertraulicher Daten.

### Voraussetzungen

- Python 3.10 oder neuer
- Für die Tests: `pytest` (Installation: `python -m pip install pytest`)
- Für das Programm selbst sind keine zusätzlichen Pakete erforderlich.

### Starten

Klone oder lade das Repository herunter, wechsle im Terminal in den Projektordner und starte:

```bash
python main.py
```

Unter Windows kannst du stattdessen auch `py main.py` verwenden. Starte das Programm aus dem Projektordner, damit die Wortlisten für die automatische Entschlüsselung gefunden werden.

### Funktionen

Nach dem Start stehen folgende Aktionen zur Auswahl:

1. **Verschlüsseln** – Gib den Text und einen einzelnen Kleinbuchstaben (`a` bis `z`) ein, auf den `a` abgebildet werden soll. Beispiel: `b` verschiebt `a` auf `b`.
2. **Entschlüsseln** – Gib den Geheimtext und denselben Verschiebungsbuchstaben (`a` bis `z`) ein, der beim Verschlüsseln verwendet wurde.
3. **Automatisch entschlüsseln** – Gib einen Geheimtext und die Sprache (`de` oder `en`) ein. Das Programm versucht, die passende Verschiebung anhand häufiger Wörter zu erkennen. Das funktioniert in der Regel besser mit längeren Texten als mit einzelnen Wörtern.
4. **XOR verschlüsseln** – Gib den Klartext und einen Schlüssel ein. Die Ausgabe wird als Base64-Text dargestellt.
5. **XOR entschlüsseln** – Gib einen XOR-Geheimtext im Base64-Format und denselben Schlüssel ein.
6. **Schließen** – Beendet das Programm.

Für die Menüauswahl gib eine Zahl von `1` bis `6` ein.

Buchstaben außerhalb des englischen Alphabets sowie Leerzeichen und Satzzeichen bleiben beim Caesar unverändert.


### Tests ausführen

Führe die Tests vom Projektordner aus:

```bash
python -m pytest
```

### Lizenz

Dieses Projekt ist unter der MIT-Lizenz lizenziert. Siehe die [LICENSE](LICENSE)-Datei für weitere Details.

## English

A small, interactive Python command-line program. It currently supports the Caesar cipher and a simple XOR cipher. Text can be encrypted and decrypted, and the program can estimate a possible Caesar decryption using common German or English words.

> **Note:** The Caesar cipher is insecure and intended for learning and demonstration only. Do not use it to protect confidential data.
> **About XOR:** XOR encryption with a repeating key is also insecure and not intended for sensitive or confidential data. It is suitable for understanding the method and experimenting with small examples. Do not use it to protect confidential data.

### Requirements

- Python 3.10 or newer
- For the tests: `pytest` (install with `python -m pip install pytest`)
- The application itself requires no additional packages.

### Run

Run the following command from the project directory:

```bash
python main.py
```

On Windows, you can also use `py main.py`. Run the program from the project directory so the word list for automatic decryption can be found.

### Features

After launch, choose one of these actions:

1. **Encrypt** – Enter the text and a single lowercase letter (`a` to `z`) that `a` should map to. For example, `b` shifts `a` to `b`.
2. **Decrypt** – Enter the ciphertext and the same shift letter (`a` to `z`) that was used for encryption.
3. **Automatically decrypt** – Enter ciphertext and a language (`de` or `en`). The program estimates the shift using common words. This generally works better with longer texts than with single words.
4. **Encrypt with XOR** – Enter the plaintext and a key. The result is displayed as Base64 text.
5. **Decrypt with XOR** – Enter XOR ciphertext in Base64 format and the same key.
6. **Exit** – Close the program.

For the menu selection, enter a number from `1` to `6`. For the Caesar cipher, characters outside the English alphabet, as well as spaces and punctuation, are left unchanged.

### Run tests

Run the tests from the project directory:

```bash
python -m pytest
```

### License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.