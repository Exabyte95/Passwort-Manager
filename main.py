import sqlite3 as sql # Importieren der benötigten Bibliothek

connect = sql.connect("passwoerter.db") # Datenbank einbinden
cursor = connect.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS passwoerter(Konto, Passwort)") # Tabelle in Datenbank erstellen mit Spalten: Konto und Passwort

while True:
    y = input("Was möchtest du tun? Passwort hinzufügen, Passwort löschen, Passwort anzeigen, beenden?")
    match y: # Die Variable "y" wird zu den verschiedenen Aktionen zugeordnet, jenachdem was "y" ist.
        case "Passwort hinzufügen":
            key = input("Zu welchem Konto möchtest du ein Passwort speichern?")
            value = input(f"Wie soll das Passwort für {key} sein?")
            cursor.execute(
                  "INSERT INTO passwoerter (Konto, Passwort) VALUES (?, ?)",
                  (key, value)
            ) # Konto {key} und Passwort {Value} werden in Spalten Konto und Passwort in der Datenbank eingetragen
            connect.commit() # Speichert Veränderungen in der Datenbank und muss nach jeder Veränderung ausgeführt werden
        case "Passwort löschen":
            key = input("Für welches Konto möchtest du dein Passwort löschen?")
            cursor.execute(
                "DELETE FROM passwoerter WHERE Konto = ?",
                (key,)
            ) # Das Konto {key} wird aus der Datenbak zusammen mit Passwort gelöscht
            if cursor.rowcount > 0: # Wird geprüft ob etwas gelöscht wurde
                print(f"Das Konto {key} mit Passwort erfolgreich gelöscht.")
            else:
                print("Dieses Konto existiert nicht in der Datenbank.")
            connect.commit()
        case "Passwort anzeigen":
            key = input("Zu welchem Konto möchtest du dein Passwort sehen?")
            cursor.execute(
                "SELECT Passwort FROM passwoerter WHERE KONTO = ?",
                (key,)
            ) # Das Passwort zu Konto {key} wird ausgewählt
            result = cursor.fetchone() # Das ausgewählte Passwort wird in {result} gespeichert
            if result is not None: # Wird geprüft, ob das Konto mit Passwort vorhanden ist
                print(f"Passwort von {key}:", result[0]) # "result[0]"" weil {result} ein Tupel ist und das erste, auch einzige Element übergeben werden soll
            else:
                 print("Dieses Konto existiert nicht in der Datenbank.")
            connect.commit()
        case "beenden":
            print("Bis zum nächsten mal!")
            break # Die Schleife wird durchbrochen und das Programm somit beendet.
        case _:
            print("Das habe ich nicht verstanden.")