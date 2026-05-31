import datetime
import os
import requests

POSTGRES_USER = os.getenv("POSTGRES_USER", "swapi")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "secret")
POSTGRES_DB = os.getenv("POSTGRES_DB", "swapi")
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5431")


def get_people(person_id):
    url = f"https://swapi.py4e.com/api/people/{person_id}/"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Person {person_id} not found")
            return None
    except Exception as e:
        print(f"Error: {e}")
        return None


def main():
    start = datetime.datetime.now()
    print("Starting synchronous download...")

    TOTAL_PEOPLE = 83

    for person_id in range(1, TOTAL_PEOPLE + 1):
        print(f"Downloading person {person_id}/{TOTAL_PEOPLE}")
        person_data = get_people(person_id)
        if person_data:
            properties = person_data.get('properties', {})
            print(f"Got: {properties.get('name', 'Unknown')}")

    end = datetime.datetime.now()
    print(f"Complete. Time: {end - start}")


if __name__ == "__main__":
    main()