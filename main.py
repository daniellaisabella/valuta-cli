import argparse
import requests
import os
from dotenv import load_dotenv

# Indlæs .env fil
load_dotenv()

def get_api_key(args_key):
    if args_key:
        return args_key
    return os.getenv("API_KEY")

def convert_currency(api_key, from_currency, to_currency, amount):
    url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{from_currency}"

    response = requests.get(url)
    data = response.json()

    if response.status_code != 200 or data["result"] != "success":
        print("Fejl i API kald. Tjek din API key.")
        return

    rate = data["conversion_rates"].get(to_currency)

    if not rate:
        print("Valuta ikke fundet.")
        return

    result = amount * rate
    print(f"{amount} {from_currency} = {result:.2f} {to_currency}")

def main():
    parser = argparse.ArgumentParser(description="Valutaomregner CLI")

    parser.add_argument("--key", help="API key til ExchangeRate API")
    parser.add_argument("from_currency", help="Fra valuta (fx USD)")
    parser.add_argument("to_currency", help="Til valuta (fx DKK)")
    parser.add_argument("amount", type=float, help="Beløb der skal omregnes")

    args = parser.parse_args()

    api_key = get_api_key(args.key)

    if not api_key:
        print("Ingen API key fundet. Brug --key eller .env fil.")
        return

    convert_currency(
        api_key,
        args.from_currency.upper(),
        args.to_currency.upper(),
        args.amount
    )

if __name__ == "__main__":
    main()