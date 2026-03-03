# Valuta CLI

Et simpelt command line program i Python til valutaomregning via ExchangeRate API.

## Krav

- Python 3.x installeret

## Installation

1. Klon repository:

git clone https://github.com/daniellaisabella/valuta-cli.git
cd valuta-cli

2. Opret virtual environment:

python -m venv venv

3. Aktivér virtual environment:

Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

4. Installer dependencies:

pip install -r requirements.txt

## API key

Programmet kan modtage API key på to måder:

1. Via argument:

python main.py --key DIN_API_KEY

2. Via .env fil:

Opret en fil kaldet `.env` i projektmappen og skriv:

API_KEY=DIN_API_KEY

Herefter kan programmet køres uden --key:

python main.py USD DKK 100

## Eksempel
Konverter USD 100 til DKK:
python main.py USD DKK 100

