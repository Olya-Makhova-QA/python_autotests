import requests

# Базовые настройки
URL_POKEMONS = "https://api.pokemonbattle.ru/v2/pokemons"
URL_CATCH = "https://api.pokemonbattle.ru/v2/trainers/add_pokeball"
TOKEN = "154ad24f5ab7c85bac2fcd17e92a77ea"
HEADERS = {
    "Content-Type": "application/json",
    "trainer_token": TOKEN
}

# ------------------------------
# 1. Создание покемона (закомментировано)
# ------------------------------
# create_pokemon = requests.post(
#     url=URL_POKEMONS,
#     headers=HEADERS,
#     json={
#         "name": "Tiron",
#         "photo_id": "2"
#     }
# )
# response_json = create_pokemon.json()
# pokemon_id = response_json["id"]
# print("Создание покемона:")
# print(response_json)
# print("ID покемона:", pokemon_id)

# ------------------------------
# 2. Смена имени покемона (закомментировано)
# ------------------------------
# pokemon_id = "686006"  # ID уже созданного покемона
# rename_pokemon = requests.put(
#     url=URL_POKEMONS,
#     headers=HEADERS,
#     json={
#         "pokemon_id": pokemon_id,
#         "name": "SuperTiron",
#         "photo_id": "2"
#     }
# )
# response_rename = rename_pokemon.json()
# print("\nСмена имени покемона:")
# print(response_rename)

# ------------------------------
# 3. Поймать покемона в покебол
# ------------------------------
pokemon_id = "686006"  # замените на ID вашего покемона

catch_pokemon = requests.post(
    url=URL_CATCH,
    headers=HEADERS,
    json={
        "pokemon_id": pokemon_id
    }
)

response_catch = catch_pokemon.json()
print("\nПоймать покемона в покебол:")
print(response_catch)
