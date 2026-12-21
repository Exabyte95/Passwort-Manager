# Importieren der Bibliotheken und Module
import sqlite3 as sql
import os
import base64
import functions
from cryptography.fernet import Fernet
from argon2.low_level import hash_secret_raw, Type

while True:
    if not os.path.exists("schluessel.bin"): # Wird überprüft, ob "schluessel.bin" schon existiert
        master_passwort = input("Erstellen sie ihr Master-Passwort! \n"
                                "Das Passwort wird nicht mehr verändert werden können! \n"
                                "Wenn sie es vergessen, funktioniert das Programm nicht mehr! \n"
                                "Um die Sicherheit zu gewähren muss das Passwort 16 Zeichen lang sein, Kleinbuchstaben, Großbuchstabe, Zahlen und Sonderzeichen enthalten! \n"
                                "Wenn dies nicht der Fall ist, wird das Passwort nicht akzeptiert! \n"
                                )
        if functions.passwortkontrolle(master_passwort) == True: # Wird überprüft ob Master-Passwort den Anforderungen für ein gutes Passwort entspricht
                functions.einrichten(master_passwort) # "data_key" wird mit Master-Passwort erzeugt und in "schluessel.bin" gespeichert
                break
        else:
            del master_passwort
            continue # Schleife wird wieder von vorne gestarten
    else:
        master_passwort = input("Bitte geben sie ihr Master-Passwort ein, um die Datenbank zu entsperren! \n") # Falls "schluessel.bin" schon existiert
        break

connect = sql.connect("passwoerter.db") # Datenbank einbinden
cursor = connect.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS passwoerter(Konto TEXT, Passwort BLOB)") # Tabelle in Datenbank erstellen mit Spalten: Konto und Passwort

cipher = functions.cipher_laden(master_passwort) # Variable holt "data_key" aus "schluessel.bin" und wird im weiteren Programmverlauf gebraucht

while True:
    y = input("Was möchtest du tun? Passwort hinzufügen, Passwort löschen, Passwort anzeigen, beenden?")
    match y: # Die Variable "y" wird zu den verschiedenen Aktionen zugeordnet, jenachdem was "y" ist.
        case "Passwort hinzufügen":
            key = input("Zu welchem Konto möchtest du ein Passwort speichern?")
            value = input(f"Wie soll das Passwort für {key} sein?")
            functions.konto_mit_passwort_hinzufügen(connect, cursor, cipher, key, value)
            
        case "Passwort löschen":
            key = input("Für welches Konto möchtest du dein Passwort löschen?")
            cursor.execute(
                "DELETE FROM passwoerter WHERE Konto = ?",
                (key,)
            )  # Das Konto {key} wird aus der Datenbank zusammen mit Passwort gelöscht
            if cursor.rowcount > 0:  # Wird geprüft ob etwas gelöscht wurde
                print(f"Das Konto {key} mit Passwort erfolgreich gelöscht.")
            else:
                print("Dieses Konto existiert nicht in der Datenbank.")
            connect.commit()
        case "Passwort anzeigen":
            key = input("Zu welchem Konto möchtest du dein Passwort sehen?")
            functions.konto_mit_passwort_anzeigen(connect, cursor, cipher, key)
        case "beenden":
            print("Bis zum nächsten mal!")
            break # Die Schleife wird durchbrochen und das Programm somit beendet.
        case _:
            print("Das habe ich nicht verstanden.")