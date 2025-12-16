import requests
import pytest

TRAINER_ID = 44795
TOKEN = "154ad24f5ab7c85bac2fcd17e92a77ea"
HEADERS = {
    "Content-Type": "application/json",
    "trainer_token": TOKEN
}

def test_get_trainers_status():
    """Проверка, что запрос к тренерам возвращает статус success"""
    url = f"https://api.pokemonbattle.ru/v2/trainers"
    response = requests.get(url, headers=HEADERS)
    data = response.json()
    
    assert data.get("status") == "success", f"Статус не success, получено: {data.get('status')}"
