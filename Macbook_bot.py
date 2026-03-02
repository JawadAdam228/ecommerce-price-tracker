import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import smtplib
import time
from email.message import EmailMessage

print("Späher zieht den Tarnanzug an und startet den Panzer...")

meine_regeln = uc.ChromeOptions()
# meine_regeln.add_argument('--headless=new')


browser = uc.Chrome(options=meine_regeln)
ziel_url = "https://www.cyberport.de/apple-und-zubehoer/apple-macbook-air/apple/pdp/1a05-204/apple-macbook-air-13-6-2025-m4-16-256gb-ssd-8c-gpu-mitternacht-mw123d-a.html"
browser.get(ziel_url)

print("Warte auf den Preis...")
time.sleep(5)

preis_box = browser.find_element(
    By.CSS_SELECTOR, '[data-test-id="pdpOverviewPriceBox"]')
roher_text = preis_box.text

zeilen = roher_text.split('\n')
mögliche_preise = []
for zeile in zeilen:
    # DIE NOTBREMSE: Sobald wir beim Kleingedruckten sind, hören wir auf zu lesen!
    if "inkl. MwSt." in zeile:
        break
    # Wir suchen Zeilen mit "€", aber ignorieren Text wie "Du sparst € 150" oder "Versand ab € 6,99"
    if "€" in zeile and "sparst" not in zeile and "Versand" not in zeile:

        # Den Text putzen
        sauberer_string = zeile.replace("€", "").replace(
            ".", "").replace(",", ".").strip()

        # In eine echte Kommazahl (float) verwandeln und in unseren Korb legen
        try:
            zahl = float(sauberer_string)
            mögliche_preise.append(zahl)
        except:
            pass  # Falls beim Umwandeln ein Fehler passiert, ignorieren wir die Zeile einfach
finaler_preis = min(mögliche_preise)
preis_ohne_rabatt = max(mögliche_preise)

print("Späher zieht sich zurück.")
# browser.quit()

if finaler_preis < 950:
    nachricht = EmailMessage()
    nachricht['Subject'] = 'ACHTUNG MACBOOK RABATT'
    nachricht['From'] = '[EMAIL]'
    nachricht['To'] = '[EMAIL]'
    nachricht.set_content(
        f'Der MacBook Air 13 wurde reduziert von {preis_ohne_rabatt}€ auf {finaler_preis}€')

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as postamt:
        postamt.login('[EMAIL]', '[APP PASSWORT]')
        postamt.send_message(nachricht)

print("\n\nSkript konnte erfolgreich ausgeführt werden.")
