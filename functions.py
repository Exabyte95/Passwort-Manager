# Importieren der Bibliotheken und Module
import string
import sqlite3 as sql
import os
import base64
import functions
from cryptography.fernet import Fernet
from argon2.low_level import hash_secret_raw, Type

def passwortkontrolle(Passwort):
    if not len(Passwort) >= 16: # Passwort muss mindestens 16 Zeilen lang sein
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
    pass