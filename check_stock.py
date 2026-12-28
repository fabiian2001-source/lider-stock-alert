import os
import requests
import json

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
URL = "https://www.lider.cl/ip/Pack-Set-Mini-Marley-Mug-Amarillo-Caf-Instant-neo-Wake-Up-Live-100g-890-g/00780461048094"

def enviar(mensaje):
    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={
            "chat_id": CHAT_ID,
            "text": mensaje,
            "parse_mode": "Markdown"
        }
    )

def main():
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
            "Accept-Language": "es-CL,es;q=0.9"
        }
        r = requests.get(URL, headers=headers, timeout=30)
        texto = r.text.lower()

        en_stock = "agotado" not in texto and r.status_code == 200

        try:
            with open("estado.json", "r") as f:
                anterior = json.load(f).get("stock", False)
        except:
            anterior = False

        if en_stock and not anterior:
            enviar(
                "🟢 *¡Hay stock!*\n\n"
                "Pack Set Mini Marley Mug Amarillo + Café Instantáneo neo Wake Up Live\n\n"
                + URL
            )
            print("Alerta enviada")
        else:
            print(f"Stock: {en_stock} | Anterior: {anterior}")

        with open("estado.json", "w") as f:
            json.dump({"stock": en_stock}, f)

    except Exception as e:
        print("Error:", str(e))

if __name__ == "__main__":
    main()
