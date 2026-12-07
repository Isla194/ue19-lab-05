#!/usr/bin/env python3
"""ue19-lab-05 - Affiche une blague aléatoire via JokeAPI (https://v2.jokeapi.dev)."""
import argparse
import sys

import requests

API_URL = "https://v2.jokeapi.dev/joke/{category}"


def get_joke(category: str = "Any", lang: str = "en") -> dict:
    params = {"lang": lang, "blacklistFlags": "nsfw,religious,political,racist,sexist,explicit"}
    response = requests.get(API_URL.format(category=category), params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    if data.get("error"):
        raise RuntimeError(data.get("message", "Erreur inconnue de l'API"))
    return data


def format_joke(data: dict) -> str:
    if data["type"] == "single":
        return data["joke"]
    return f"{data['setup']}\n\n... {data['delivery']}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Affiche une blague aléatoire depuis JokeAPI.")
    parser.add_argument("-c", "--category", default="Any",
                        help="Programming, Misc, Dark, Pun, Spooky, Christmas ou Any (défaut)")
    parser.add_argument("-l", "--lang", default="en", help="Langue : en, fr, de, es, pt, cs (défaut : en)")
    args = parser.parse_args()

    try:
        data = get_joke(args.category, args.lang)
    except (requests.RequestException, RuntimeError) as exc:
        print(f"Impossible de récupérer une blague : {exc}", file=sys.stderr)
        return 1

    print(f"[{data['category']}]")
    print(format_joke(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
