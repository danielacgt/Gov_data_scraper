import os
import json
from config import DATA_NAME


def export_data(name_organization:str, name_tag:str, list_information:str):
    os.makedirs(DATA_NAME, exist_ok=True)
    os.makedirs(f"{DATA_NAME}/{name_organization}", exist_ok=True)
    
    with open(f"{DATA_NAME}/{name_organization}/{name_tag}.json", "w", encoding="utf-8") as file:
        json.dump(list_information, file ,indent=4)