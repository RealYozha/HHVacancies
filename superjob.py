import logging
from sjapi import get_different_languages_vacancies
from pprint import pprint


logger = logging.getLogger(__name__)


def predict_rub_salary(vacancy: dict) -> int:
    average = None
    if (not vacancy) or (not vacancy["currency"]):
        return None
    if (
        vacancy["currency"].upper() == "RUR" or vacancy["currency"].upper() == "RUB"
    ) and (vacancy["payment_from"] or vacancy["payment_to"]):
        if vacancy["payment_from"] and vacancy["payment_to"]:
            average = int((vacancy["payment_from"] + vacancy["payment_to"]) / 2)
        elif vacancy["payment_from"] and not vacancy["payment_to"]:
            average = int(vacancy["payment_from"] * 1.2)
        elif vacancy["payment_to"] and not vacancy["payment_from"]:
            average = int(vacancy["payment_to"] * 0.8)
    return average


def get_salaries(different_languages_vacancies: dict) -> dict:
    languages_salaries = {}
    for language, vacancies in different_languages_vacancies.items():
        logger.info(f"Parsing vacancies for {language}.")
        salaries = []
        for vacancy in vacancies["items"]:
            if not None:
                salary = predict_rub_salary(vacancy=vacancy)
                if salary:
                    salaries.append(salary)
                pprint(salaries)
        if len(salaries) > 0:
            avg_salary = int(sum(salaries) / len(salaries))
        else:
            avg_salary = None
        languages_salaries[language] = {
            "found_vacancies": vacancies["found"],
            "processed_vacancies": len(salaries),
            "average_salary": avg_salary,
        }
    return languages_salaries
