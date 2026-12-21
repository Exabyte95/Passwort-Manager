# Importieren der Bibliotheken und Module
import string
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
    raw = hash_secret_raw(
        secret=passwort.encode("utf-8"),
        salt=salt,
        time_cost=time_cost,
        memory_cost=memory_cost,
        parallelism=parallelism,
        hash_len=32,
        type=Type.ID,
    )
    return base64.urlsafe_b64encode(raw)

def schluessel_speichern(data_key, passwort, datei="schluessel.bin"):
    salt = os.urandom(16)
    verpackt = Fernet(masterpasswort_zu_datakey(passwort, salt)).encrypt(data_key)
    tmp = datei + ".tmp"
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(salt + verpackt)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, datei)

def schluessel_laden(passwort, datei="schluessel.bin"):
    with open(datei, "rb") as f:
        blob = f.read()
    salt, verpackt = blob[:16], blob[16:]
    try:
        return Fernet(masterpasswort_zu_datakey(passwort, salt)).decrypt(verpackt)
    except InvalidToken:
        print("Falsches Master-Passwort oder Schlüsseldatei beschädigt.")
        exit()

def einrichten(passwort, datei="schluessel.bin"):
    if os.path.exists(datei):
        raise FileExistsError(f"{datei} existiert bereits und wird nicht überschrieben")
    schluessel_speichern(Fernet.generate_key(), passwort, datei)

def cipher_laden(passwort, datei="schluessel.bin"):
    return Fernet(schluessel_laden(passwort, datei))

def konto_mit_passwort_hinzufügen(connect, cursor, cipher, konto, klartext_passwort):
    token = cipher.encrypt(klartext_passwort.encode("utf-8"))
    cursor.execute("INSERT INTO passwoerter (Konto, Passwort) VALUES (?, ?)",
                   (konto, token))
    connect.commit()
def konto_mit_passwort_anzeigen(connect, cursor, cipher, konto):
    zeile = cursor.execute(
                    "SELECT Passwort FROM passwoerter WHERE KONTO = ?",
                    (konto,)
                ).fetchone()
    if zeile is not None:
        print(f"Passwort von {konto}: " , cipher.decrypt(zeile[0]).decode("utf-8"))
    else:
        print("Dieses Konto existiert nicht in der Datenbank.")
    connect.commit()
    
