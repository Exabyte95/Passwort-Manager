# Importieren der Bibliotheken und Module
import sqlite3 as sql
import os
import base64
import functions
from cryptography.fernet import Fernet
from argon2.low_level import hash_secret_raw, Type

while True:
    if "master_passwort" not in globals():
        master_passwort = input("Erstellen sie ihr Master-Passwort! \n"
                                "Das Passwort wird nicht mehr verändert werden können! \n"
                                "Wenn sie es vergessen, funktioniert das Programm nicht mehr! \n"
                                "Um die Sicherheit zu gewähren muss das Passwort 16 Zeichen lang sein, Kleinbuchstaben, Großbuchstabe, Zahlen und Sonderzeichen enthalten! \n"
                                "Wenn dies nicht der Fall ist, wird das Passwort nicht akzeptiert! \n"
                                )
        if functions.passwortkontrolle(master_passwort) == True:
                break
        else:
            del master_passwort
            continue
    else:
        break

functions.einrichten(master_passwort)

connect = sql.connect("passwoerter.db")
cursor = connect.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS passwoerter(id INTEGER PRIMARY KEY AUTOINCREMENT, Konto TEXT, Passwort BLOB)")

cipher = functions.cipher.laden(master_passwort)

while True:
    y = input("Was möchtest du tun? Passwort hinzufügen, Passwort löschen, Passwort anzeigen, beenden?")
    match y:
        case "Passwort hinzufügen":
            key = input("Zu welchem Konto möchtest du ein Passwort speichern?")
            value = input(f"Wie soll das Passwort für {key} sein?")
            functions.konto_mit_passwort_hinzufügen(cursor, cipher, key, value)
            
        case "Passwort löschen":
            key = input("Für welches Konto möchtest du dein Passwort löschen?")
            cursor.execute(
                "DELETE FROM passwoerter WHERE Konto = ?",
                (key,)
            )
            if cursor.rowcount > 0:
                print(f"Das Konto {key} mit Passwort erfolgreich gelöscht.")
            else:
                print("Dieses Konto existiert nicht in der Datenbank.")
            connect.commit()
        case "Passwort anzeigen":
            key = input("Zu welchem Konto möchtest du dein Passwort sehen?")
            cursor.execute(
                "SELECT Passwort FROM passwoerter WHERE KONTO = ?",
                (key,)
            )
            result = cursor.fetchone()
            if result is not None:
                print(f"Passwort von {key}:", result[0])
            else:
                 print("Dieses Konto existiert nicht in der Datenbank.")
            connect.commit()
        case "beenden":
            print("Bis zum nächsten mal!")
            break
        case _:
            print("Das habe ich nicht verstanden.")