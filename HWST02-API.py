'''
Name:        Kevin Wang
Course:      Python
Assignment:  HWST2-API
Description: Looks up Pokemon by name using PokeAPI (https://pokeapi.co),
             stores the results in a 2D list, and prints a formatted report.
'''

import requests

# -----------------------------
# Constants
# -----------------------------
BASE_URL = 'https://pokeapi.co/api/v2/pokemon/'
TIMEOUT = 10            # seconds to wait for the API
REPORT_WIDTH = 60


def get_pokemon(name):
    '''Call the API for one Pokemon. Return a row (list) or None on failure.'''

    # -----------------------------
    # Call the API
    # -----------------------------
    url = BASE_URL + name
    try:
        response = requests.get(url, timeout=TIMEOUT)
    except requests.exceptions.RequestException:
        print('Could not connect to the API. Check your internet connection.')
        return None

    # -----------------------------
    # Check the status code
    # -----------------------------
    if response.status_code == 404:
        print(f'"{name}" was not found (404). Check the spelling and try again.')
        return None
    elif response.status_code != 200:
        print(f'The API returned an error (status {response.status_code}). Try again later.')
        return None

    # -----------------------------
    # Convert the payload to a dict
    # -----------------------------
    data = response.json()

    # -----------------------------
    # Consume the payload
    # -----------------------------
    poke_name = data['name'].title()
    poke_id = data['id']
    height_m = data['height'] / 10      # API gives decimeters
    weight_kg = data['weight'] / 10     # API gives hectograms

    # types is a list (1 or 2 items), so collect every type name
    type_names = []
    for item in data['types']:
        type_names.append(item['type']['name'])
    types_text = ', '.join(type_names)

    # stats is a list of 6, so find the HP stat by name
    hp = 0
    for stat in data['stats']:
        if stat['stat']['name'] == 'hp':
            hp = stat['base_stat']

    return [poke_name, poke_id, types_text, height_m, weight_kg, hp]


def print_report(records):
    '''Print every row of the 2D list as a formatted report.'''

    print()
    print('=' * REPORT_WIDTH)
    print(f'{"POKEMON LOOKUP REPORT":^{REPORT_WIDTH}}')
    print('=' * REPORT_WIDTH)

    if len(records) == 0:
        print('No records to display.')
        print('=' * REPORT_WIDTH)
        return

    print(f'{"Name":<12}{"ID":>4}   {"Type(s)":<15}{"Height(m)":>10}{"Weight(kg)":>11}{"HP":>5}')
    print('-' * REPORT_WIDTH)

    for row in records:
        print(f'{row[0]:<12}{row[1]:>4}   {row[2]:<15}{row[3]:>10.1f}{row[4]:>11.1f}{row[5]:>5}')

    print('-' * REPORT_WIDTH)
    print(f'Total found: {len(records)}')
    print('=' * REPORT_WIDTH)


def main():
    records = []        # 2D list: one row per successful lookup

    print('Pokemon Lookup (data from PokeAPI)')

    while True:
        choice = input("\nEnter a Pokemon name (or 'done' to finish): ")
        choice = choice.strip().lower().replace(' ', '-')

        if choice == 'done':
            break
        if choice == '':
            print('Please type a name.')
            continue

        row = get_pokemon(choice)
        if row is not None:
            records.append(row)
            print(f'Added {row[0]}.')

    print_report(records)


main()
