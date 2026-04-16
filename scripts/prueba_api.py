import requests
import json

url = "https://analytics.app.marval.com.co/api/planificacion/gethistoricoreunionestotal"

headers = {
    "Accept": "application/json, text/plain, */*",
    "Content-Type": "application/json;charset=UTF-8",
    "User-Agent": "Mozilla/5.0",
    "Origin": "https://analytics.app.marval.com.co",
    "Referer": "https://analytics.app.marval.com.co/portal"
}

# 🔐 COOKIE
cookies = {
    "connect.sid": "s:tiKQa2p5SzNhNUKAfV9q19vdVl6o7XM6.ymIoDoQQdr1pKrLN+fBzH3qdX4pStFKbwXhmRJCvdS4"
}

payload = {
    "idSucursal": 3
}

response = requests.post(url, headers=headers, cookies=cookies, json=payload)

print("Status:", response.status_code)

try:
    data = response.json()
    print("Cantidad de registros:", len(data))
    print("Primer registro:", data[0])

    with open("output_api.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("Archivo guardado como output_api.json")

except Exception as e:
    print("Error leyendo JSON:", e)
    print("Respuesta cruda:", response.text)
