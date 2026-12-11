import pandas as pd

from src.scorecard_api import get_school_by_name, search_schools
from src.data_cleaning import clean_school_data


def build_school_dataset(school_names):
    cleaned_schools = []

    for school_name in school_names:
        results = get_school_by_name(school_name)

        if results:
            school = results[0]
            cleaned_school = clean_school_data(school)
            cleaned_schools.append(cleaned_school)

    dataframe = pd.DataFrame(cleaned_schools)

    return dataframe


def build_search_dataset(state=None, ownership=None):
    results = search_schools(
        state=state,
        ownership=ownership
    )

    cleaned_schools = []

    for school in results:
        cleaned_school = clean_school_data(school)
        cleaned_schools.append(cleaned_school)

    dataframe = pd.DataFrame(cleaned_schools)

    return dataframe