# Importieren der Bibliotheken und Module
import string
import sys
import os
import base64
from cryptography.fernet import Fernet, InvalidToken
from argon2.low_level import hash_secret_raw, Type

def passwortkontrolle(Passwort):
    if not len(Passwort) >= 16: # Passwort muss mindestens 16 Zeichen lang sein
        return False
    if not any(char.islower() for char in Passwort): # Passwort muss mindestens ein Kleinbuchstaben enthalten
        return False
    if not any(char.isupper() for char in Passwort): # Passwort muss mindestens ein Großbuchstaben enthalten
        return False
    if not any(char.isdigit() for char in Passwort): # Passwort muss mindestens eine Zahl enthalten
        return False
    if not any(char in string.punctuation for char in Passwort): # Passwort muss mindestens ein Sonderzeichen enthalten
        return False
    else:
        return True # Passwort hat alles enthalten

def masterpasswort_zu_datakey(passwort, salt, time_cost=3, memory_cost=65536, parallelism=4):
    schluessel = hash_secret_raw( # Mischt Passwort mit Salt
        secret=passwort.encode("utf-8"), # Nimmt das Passwort als Bytes
        salt=salt, # Salt sorgt dafür, dass jeder mit demselben Paswort einen anderen Schlüssel hat
        time_cost=time_cost, # Berechnung wird 3 mal durchgeführt --> mehr Rechenzeit für Angreifer
        memory_cost=memory_cost, # Berechnung braucht 64 MB RAM --> für Angreifer auf viele Durchläufe viel
        parallelism=parallelism, # Die Arbeit wird auf 4 Prozessor-Threads aufgeteilt --> aufwendig für Angreifer
        hash_len=32, # Schlüssel ist 32 Bytes lang
        type=Type.ID, # Standardschutz von Argon2
    )
    return base64.urlsafe_b64encode(schluessel) # Schlüssel wird in Base64-Text umgewandelt, da Fernet so einen braucht

def schluessel_speichern(data_key, passwort, datei="schluessel.bin"):
    salt = os.urandom(16) # Salt wird erstellt mit einer Länge von 16 Bytes
    verschluesselt = Fernet(masterpasswort_zu_datakey(passwort, salt)).encrypt(data_key) # Aus Master-Passwort und Salt wird ein Schlüssel, der "data_key" verschlüsselt --> "data_key" = eigentlicher Schlüssel für das Programm
    tmp = datei + ".tmp" # Es wird erst in .tmp Datei geschrieben damit falls es so weit kommt .bin Datei nicht kaputt geht
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600) # .tmp wird geöffnet --> O_WRONY = nur zum Schreiben geöffnet, O_CREAT = Datei wird erstellt falls nicht existent, O_TRUNC = falls Datei existent wird Inhalt gelöscht, 0o600 = nur der Besitzer darf darauf zugreifen
    with os.fdopen(fd, "wb") as f: # Datei wird zum Schreiben als Pythondateiobjekt geöffnet und am Ende wieder geschlossen --> wb = schreiben, binär (Datei wird in Binärmodus beschrieben)
        f.write(salt + verschluesselt) # Salt und richtiger Schlüssel werden in die .tmp Datei geschrieben
        f.flush() # Schiebt die Datei in das Betriebssystem
        os.fsync(f.fileno()) # Zwingt das Betriebssystem die Datei lokal zu speichern
    os.replace(tmp, datei) # .tmp Datei wird zu .bin Datei

def schluessel_laden(passwort, datei="schluessel.bin"):
    with open(datei, "rb") as f: # Datei wird geöffnet und am Ende wieder geschlossen --> rb = lesen, binär (Datei wird in Binärmodus gelesen)
        blob = f.read() # Blob ist ganzer Inhalt der Datei
    salt, data_key = blob[:16], blob[16:] # Inhalt wird wieder in "salt" und "data_key" aufgeteilt
    try:
        return Fernet(masterpasswort_zu_datakey(passwort, salt)).decrypt(data_key) # Umgekehrt zu Zeile 36: Aus Master-Passwort und Salt wird Schlüssel, der "data_key" entschlüsselt
    except InvalidToken: # Falls Master-Passwort falsch eingegeben wurde, wird es abgefangen
        print("Falsches Master-Passwort oder Schlüsseldatei beschädigt.")
        sys.exit() # Programm wird beendet

def einrichten(passwort, datei="schluessel.bin"):
    if os.path.exists(datei): # Wird überprüft, ob "schluessel.bin" schon existiert
        print(f"{datei} existiert bereits und wird nicht überschrieben") # Falls "schluessel.bin" schon existiert, wird es abgefangen 
        sys.exit() # Programm wird beendet
    schluessel_speichern(Fernet.generate_key(), passwort, datei) # "data_key" wird mit Master-Passwort erzeugt und in "schluessel.bin" gespeichert

def cipher_laden(passwort, datei="schluessel.bin"):
    return Fernet(schluessel_laden(passwort, datei)) # Holt "data_key" aus der Datei

def konto_mit_passwort_hinzufügen(connect, cursor, cipher, konto, klartext_passwort):
    token = cipher.encrypt(klartext_passwort.encode("utf-8")) # Wandelt "klartext_passwort" in Bytes um und verschlüsselt es
    cursor.execute("INSERT INTO passwoerter (Konto, Passwort) VALUES (?, ?)", # Speichert Konto und verschlüsseltes Passwort in die Datenbank
                   (konto, token))
    connect.commit() # speichert die Veränderungen in der Datenbank
def konto_mit_passwort_anzeigen(connect, cursor, cipher, konto):
    passwort = cursor.execute(
                    "SELECT Passwort FROM passwoerter WHERE KONTO = ?",
                    (konto,)
                ).fetchone() # Das Passwort zu Konto {konto} wird ausgewählt und in einer Variable gespeichert
    if passwort is not None: # Wird geprüft, ob Konto mit Passwort existiert
        print(f"Passwort von {konto}: " , cipher.decrypt(passwort[0]).decode("utf-8")) # Das Passwort zu {konto} wird entschlüsselt und wieder zu Text umgewandelt und ausgegeben
    else:
        print("Dieses Konto existiert nicht in der Datenbank.")
    connect.commit()
    
