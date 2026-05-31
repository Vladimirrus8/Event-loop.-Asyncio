import asyncio
import aiohttp
import datetime
from itertools import batched

from db import DbSession, SwapiPeople, open_orm, close_orm

MAX_REQUESTS = 5
TOTAL_PEOPLE = 83

async def get_people(person_id: int, http_session: aiohttp.ClientSession):
    url = f"https://swapi.py4e.com/api/people/{person_id}/"
    try:
        async with http_session.get(url) as response:
            if response.status == 200:
                json_data = await response.json()
                return person_id, json_data
            else:
                print(f"Person {person_id} not found (status: {response.status})")
                return person_id, None
    except Exception as e:
        print(f"Error fetching person {person_id}: {e}")
        return person_id, None

async def save_people_to_db(person_id: int, person_data: dict):
    if not person_data:
        return False

    properties = person_data.get('properties', {})

    async with DbSession() as session:
        try:
            existing = await session.get(SwapiPeople, person_id)

            if existing:
                existing.name = properties.get('name', 'Unknown')
                existing.birth_year = properties.get('birth_year')
                existing.eye_color = properties.get('eye_color')
                existing.gender = properties.get('gender')
                existing.hair_color = properties.get('hair_color')
                existing.homeworld = properties.get('homeworld')
                existing.mass = properties.get('mass')
                existing.skin_color = properties.get('skin_color')
                existing.json = person_data
            else:
                swapi_people = SwapiPeople(
                    id=person_id,
                    name=properties.get('name', 'Unknown'),
                    birth_year=properties.get('birth_year'),
                    eye_color=properties.get('eye_color'),
                    gender=properties.get('gender'),
                    hair_color=properties.get('hair_color'),
                    homeworld=properties.get('homeworld'),
                    mass=properties.get('mass'),
                    skin_color=properties.get('skin_color'),
                    json=person_data
                )
                session.add(swapi_people)

            await session.commit()
            print(f"Saved: {properties.get('name', 'Unknown')} (ID: {person_id})")
            return True
        except Exception as e:
            print(f"Failed to save person {person_id}: {e}")
            await session.rollback()
            return False

async def main():
    start = datetime.datetime.now()
    print("Starting Star Wars character download...")
    print("=" * 50)

    await open_orm()

    try:
        async with aiohttp.ClientSession() as http_session:
            all_ids = range(1, TOTAL_PEOPLE + 1)

            for batch in batched(all_ids, MAX_REQUESTS):
                print(f"\nProcessing batch: {batch}")

                coros = [get_people(person_id, http_session) for person_id in batch]
                results = await asyncio.gather(*coros)

                save_coros = [save_people_to_db(person_id, data) for person_id, data in results if data]
                if save_coros:
                    await asyncio.gather(*save_coros)

                print(f"Processed {len(results)} characters")

    except Exception as e:
        print(f"Error during download: {e}")
    finally:
        await close_orm()

    end = datetime.datetime.now()
    print("=" * 50)
    print(f"Download complete!")
    print(f"Time: {end - start}")

if __name__ == "__main__":
    asyncio.run(main())