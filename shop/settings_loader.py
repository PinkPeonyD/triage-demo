import json


def load_settings():
    with open('config/settings.json', encoding='utf-8') as handle:
        return json.load(handle)
