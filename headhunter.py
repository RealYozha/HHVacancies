import logging
from hhapi import get_different_languages_vacancies
from time import time as tick
from itertools import count
from pprint import pprint


logger = logging.getLogger(__name__)


def predict_rub_salary(vacancy: dict) -> int:
    salary_data = vacancy["salary"]
    average = None
    if (not salary_data) or (not salary_data["currency"]):
        return None
    if (
        (salary_data["currency"] == "RUR")
        or (salary_data["currency"] == "RUB")
        and (salary_data["payment_from"] or salary_data["payment_to"])
    ):
        if salary_data["from"] and salary_data["to"]:
            average = int((salary_data["from"] + salary_data["to"]) / 2)
        elif salary_data["from"] and not salary_data["to"]:
            average = int(salary_data["from"] * 1.2)
        elif salary_data["to"] and not salary_data["from"]:
            average = int(salary_data["to"] * 0.8)
    return average


def get_salaries(different_languages_vacancies: dict) -> dict:
    languages_salaries = {}
    for language, vacancies in different_languages_vacancies.items():
        logger.info(f"Parsing vacancies for {language}. This might take a while.")
        salaries = []
        for vacancy in vacancies["items"]:
            if not None:
                salary = predict_rub_salary(vacancy=vacancy)
                if salary:
                    salaries.append(salary)
        if len(salaries) > 0:
            avg_salary = int(sum(salaries) / len(salaries))
        else:
            avg_salary = 0
        languages_salaries[language] = {
            "found_vacancies": vacancies["found"],
            "processed_vacancies": len(salaries),
            "average_salary": avg_salary,
        }
    return languages_salaries
