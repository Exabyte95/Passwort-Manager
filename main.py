x = {} # Das Dictionary, indem die Passwörter gespeichert werden.

while True:
    y = input("Was möchtest du tun? Passwort hinzufügen, Passwort löschen, Passwort anzeigen, beenden?") # Die Aktion, die durchgeführt werden soll.
    match y: # Die Variable "y" wird zu den verschiedenen Aktionen zugeordnet, jenachdem was "y" ist.
        case "Passwort hinzufügen":
            key = input("Zu welchem Konto möchtest du ein Passwort speichern?")
            value = input(f"Wie soll das Passwort für {key} sein?")
            x[key] = value # Im Dictionary wird zu dem Konto {key} ein Passwort {value} zugeordnet.
        case "Passwort löschen":
            key = input("Für welches Konto möchtest du dein Passwort löschen?")
            if key in x:
                del x[key] # Das Konto {key} wird im Dictionary wird gelöscht, somit auch sein Wert.
            else:
                print("Dieses Konto ist hier nicht abgespeichert.")
        case "Passwort anzeigen":
            key = input("Zu welchem Konto möchtest du dein Passwort sehen?")
            if key in x: # Es wird geprüft, ob das Konto {key} überhaupt im Dictionary ist.
                print(f"Passwort für {key}:" , x[key])
            else:
                print("Dieses Konto ist hier nicht abgespeichert.")
        case "beenden":
            print("Bis zum nächsten mal")
            break # Die Schleife wird durchbrochen und das Programm somit beendet.
        case _:
            print("Das habe ich nicht verstanden.")