import os
import requests
import json

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

PRODUCTOS = [
    {
        "nombre": "Pack Set Mini Marley Mug Amarillo + Café",
        "url": "https://www.lider.cl/ip/Pack-Set-Mini-Marley-Mug-Amarillo-Caf-Instant-neo-Wake-Up-Live-100g-890-g/00780461048094"
    },
    {
        "nombre": "Café Instantáneo neo Nescafé Fina Selección 200g + Taza",
        "url": "https://www.lider.cl/ip/Caf-Instant-neo-Nescaf-Fina-Selecci-n-200-gr-Taza-en-Caja-200-g/00844529198621"
    }
]

def enviar(mensaje):
    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={"chat_id": CHAT_ID, "text": mensaje, "parse_mode": "Markdown"}
    )

def main():
    try:
        with open("estado.json", "r") as f:
            estado = json.load(f)
    except:
        estado = {}

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
        "Accept-Language": "es-CL,es;q=0.9"
    }

    for producto in PRODUCTOS:
        url = producto["url"]
        nombre = producto["nombre"]

        try:
            r = requests.get(url, headers=headers, timeout=30)
            texto = r.text.lower()
            en_stock = "agotado" not in texto and r.status_code == 200
        except:
            en_stock = False

        anterior = estado.get(url, False)

        if en_stock and not anterior:
            enviar(f"🟢 *¡Hay stock!*\n\n{nombre}\n\n{url}")

        estado[url] = en_stock

    with open("estado.json", "w") as f:
        json.dump(estado, f)

if __name__ == "__main__":
    main()
