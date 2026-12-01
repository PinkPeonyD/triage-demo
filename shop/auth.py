import os


def token():
    value = os.environ.get('API_TOKEN', '')
    if not value:
        raise RuntimeError('API_TOKEN is not set')
    return value
