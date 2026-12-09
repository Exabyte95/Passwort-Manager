import string

def passwortkontrolle(Passwort):
    if not len(Passwort) >= 16:
        return False
    if not any(char.islower() for char in Passwort):
        return False
    if not any(char.isupper() for char in Passwort):
        return False
    if not any(char.isdigit() for char in Passwort):
        return False
    if not any(char in string.punctuation for char in Passwort):
        return False
    return True