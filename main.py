import requests

url = "https://www.scorebat.com/video-api/v3/"

response = requests.get(url)

dados = response.json()

print("\n=== PARTIDAS RECENTES ===\n")

for jogo in dados["response"][:5]:

    print("Título:", jogo["title"])
    print("Competição:", jogo["competition"])
    print("Data:", jogo["date"])
    print("-" * 30)