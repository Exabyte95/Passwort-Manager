import sqlite3 as sql
connect = sql.connect("passwoerter.db")
cursor = connect.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS passwoerter(Konto, Passwort)")

while True:
    y = input("Was möchtest du tun? Passwort hinzufügen, Passwort löschen, Passwort anzeigen, beenden?")
    match y:
        case "Passwort hinzufügen":
            key = input("Zu welchem Konto möchtest du ein Passwort speichern?")
            value = input(f"Wie soll das Passwort für {key} sein?")
            cursor.execute(
                  "INSERT INTO passwoerter (Konto, Passwort) VALUES (?, ?)",
                  (key, value)
            )
            connect.commit()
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