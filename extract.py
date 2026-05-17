import pandas as pd
import requests

def extract_data():
    url = "https://ll.thespacedevs.com/2.2.0/launch/upcoming/"
    response = requests.get(url)
    data = response.json()
    launches = data["results"]
    df = pd.json_normalize(launches)

    return df