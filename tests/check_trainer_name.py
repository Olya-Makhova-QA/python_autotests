import requests

TRAINER_ID = 44795
TOKEN = "154ad24f5ab7c85bac2fcd17e92a77ea"
HEADERS = {
    "Content-Type": "application/json",
    "trainer_token": TOKEN
}

url = "https://api.pokemonbattle.ru/v2/trainers"
found_trainer = None
page = 1

while True:
    response = requests.get(url, headers=HEADERS, params={"page": page})
    data = response.json()
    
    # Ищем тренера с нужным ID на текущей странице
    for trainer in data.get("data", []):
        if trainer["id"] == str(TRAINER_ID):
            found_trainer = trainer["trainer_name"]
            break
    
    if found_trainer or not data.get("next_page"):
        break
    
    page += 1

if found_trainer:
    print("Имя тренера:", found_trainer)
else:
    print("Тренер с таким ID не найден")
