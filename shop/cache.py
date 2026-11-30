CACHE = {}


def put(key, value):
    CACHE[key] = value


def get(key, default=None):
    return CACHE.get(key, default)
