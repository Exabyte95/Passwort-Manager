import sqlite3 as sql
connect = sql.connect("passwoerter.db")
cursor = connect.cursor()
cursor.execute("CREATE TABLE passwoerter(Konto, Passwort)")

while True:
    y = input("Was möchtest du tun? Passwort hinzufügen, Passwort löschen, Passwort anzeigen, beenden?")
    match y:
        case "Passwort hinzufügen":
            key = input("Zu welchem Konto möchtest du ein Passwort speichern?")
            value = input(f"Wie soll das Passwort für {key} sein?")
            cursor.execute
        case "Passwort löschen":
            key = input("Für welches Konto möchtest du dein Passwort löschen?")
            if key in x:
                del x[key]
            else:
                print("Dieses Konto ist hier nicht abgespeichert.")
        case "Passwort anzeigen":
            key = input("Zu welchem Konto möchtest du dein Passwort sehen?")
            if key in x:
                print(f"Passwort für {key}:" , x[key])
            else:
                print("Dieses Konto ist hier nicht abgespeichert.")
        case "beenden":
            print("Bis zum nächsten mal")
            break
        case _:
            print("Das habe ich nicht verstanden.")