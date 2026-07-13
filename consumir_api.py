


import requests
import urllib3

urllib3.disable_warnings()

respuesta = requests.get(
    "https://api.github.com/users/microsoft",
    verify=False
)

datos = respuesta.json()

print(datos)

