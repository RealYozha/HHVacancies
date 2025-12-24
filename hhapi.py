import requests
import logging
from dotenv import load_dotenv
from os import getenv
from time import sleep as wait
from time import time as tick
from itertools import count


logger = logging.getLogger(__name__)


def get_vacancies_items(search_field: str, period: int = 30, area_id: str = "1"):
    load_dotenv()
    wait_time = float(getenv("HTTP_DELAY_SECONDS", default=3.0))
    total_start_tick = tick()
    for page in count(0):
        logger.log(
            15,
            f"[get_vacancies_items] Waiting for {wait_time} seconds to avoid DoS detection...",
        )
        wait(wait_time)
        start_tick = tick()
        url = "https://api.hh.ru/vacancies"
        params = {"page": page, "period": period, "area": area_id, "text": search_field}
        logger.log(15, f"[get_vacancies_items] Sending request to {url}")
        page_response = requests.get(url=url, params=params)
        page_response.raise_for_status()
        page_payload = page_response.json()

        yield from page_payload["items"]

        if page >= page_payload["pages"] - 1:
            logger.log(
                15,
                f"[get_vacancies_items] Last page parsed! Breaking. Time taken: {round((tick() - start_tick), 2)}s.",
            )
            logger.log(
                16,
                f"[get_vacancies_items] Total time: {round((tick() - total_start_tick), 2)}. Total pages: {page}.",
            )
            break
        logger.log(
            15,
            f"[get_vacancies_items] Got page {page} payload. Time taken: {round((tick() - start_tick), 2)}s.",
        )


def get_vacancies(search_field: str, period: int = 30, area_id: str = "1"):
    response = requests.get(
        url="https://api.hh.ru/vacancies",
        params={"period": period, "area": area_id, "text": search_field},
    )
    response.raise_for_status()

    pages_items = get_vacancies_items(search_field, period, area_id)

    return {"items": pages_items, "found": response.json()["found"]}


def get_different_languages_vacancies(period: int = 30, area_id: str = "1") -> dict:
    top_languages = ["JavaScript", "Java", "Python", "C++", "Ruby", "C#", "PHP", "C"]
    different_languages_vacancies = {}
    for language in top_languages:
        search_field = f"Программист {language}"
        language_vacancies = get_vacancies(
            search_field=search_field, period=period, area_id=area_id
        )
        different_languages_vacancies[language] = language_vacancies
    return different_languages_vacancies
