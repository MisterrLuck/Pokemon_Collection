import requests
from dotenv import load_dotenv
import os

load_dotenv()
TCG_KEY = os.getenv("TCG_KEY")
TCG_SECRET = os.getenv("TCG_SECRET")

API_URL = "https://api.vendortools.net/v1/pokemon"
HEADERS = {
    "X-Vendor-Tools-Key": TCG_KEY,
    "X-Vendor-Tools-Secret": TCG_SECRET
}

def request_url(url: str) -> dict:
    r = requests.get(url, headers=HEADERS)
    return r.json()

def request_expansion(expansion_slug: str) -> dict:
    r = request_url(API_URL + "/expansions/" + expansion_slug)
    return r

def request_cards(expansion_slug: str) -> dict:
    r = request_url(API_URL + "/expansions/" + expansion_slug + "/cards")
    return r


def expansion_name_to_slug(name: str) -> str:
    return name.lower().replace(" ", "-").replace("(", "").replace(")", "")

def simplify_card(card: dict) -> dict:
    return {
        "name": card["name"],
        "slug": card["slug"],
        "image_url": card["imageUrl"]
    }


def request_simplified_cards(expansion_name: str) -> list[dict]:
    slug = expansion_name_to_slug(expansion_name)
    cards = request_cards(slug)

    if not cards["ok"]:
        return list()

    simple_cards = []
    cards = cards["data"]["items"]
    for card in cards:
        simple_card = simplify_card(card)
        simple_cards.append(simple_card)

    return simple_cards

# Return an empty dict if the expansion doesn't exist or an error occurs
def check_expansion(expansion_name: str) -> dict:
    slug = expansion_name_to_slug(expansion_name)
    expansion = request_expansion(slug)

    if not expansion["ok"]:
        return dict()

    return expansion["data"]
