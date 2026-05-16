import json
import os
import datetime


def load_config():
    with open("config.json", encoding="utf-8") as f:
        return json.load(f)


CONFIG = load_config()
FEATURES = CONFIG.get("features", {})
VERSION = CONFIG.get("version", "1.0")

TRANSLATIONS = {
    "ES": {
        "welcome":   "Bienvenido al sistema de saludo",
        "ask_lang":  "Elige idioma (ES / EN / FR): ",
        "ask_name":  "¿Cuál es tu nombre? ",
        "greeting":  "¡Hola",
        "farewell":  "¡Hasta luego",
    },
    "EN": {
        "welcome":   "Welcome to the greeting system",
        "ask_lang":  "Choose language (ES / EN / FR): ",
        "ask_name":  "What is your name? ",
        "greeting":  "Hello",
        "farewell":  "Goodbye",
    },
    "FR": {
        "welcome":   "Bienvenue dans le système de salutation",
        "ask_lang":  "Choisissez la langue (ES / EN / FR): ",
        "ask_name":  "Quel est votre nom ? ",
        "greeting":  "Bonjour",
        "farewell":  "Au revoir",
    },
}


def log(message):
    if not FEATURES.get("logging"):
        return
    os.makedirs("logs", exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("logs/app.log", "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")


def select_language():
    if not FEATURES.get("language_selection"):
        return "ES"
    lang = input("Elige idioma / Choose language (ES/EN/FR): ").strip().upper()
    return lang if lang in TRANSLATIONS else "ES"


def main():
    print(f"\n=== Greeter App v{VERSION} ===")

    lang = select_language()
    t = TRANSLATIONS[lang]

    print(t["welcome"])

    if FEATURES.get("show_timestamp"):
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"Fecha / Date: {now}")

    name = input(t["ask_name"]).strip() or "Mundo"

    print(f"{t['greeting']}, {name}!")
    log(f"Greeted '{name}' in {lang}")

    print(f"{t['farewell']}, {name}!")
    log(f"Session ended for '{name}'")


if __name__ == "__main__":
    main()
