
import requests
import pandas as pd
import urllib3

urllib3.disable_warnings()

respuesta = requests.get(
    "https://api.github.com/users/microsoft",
    verify=False
)

datos = respuesta.json()

df = pd.DataFrame([datos])

print(df)