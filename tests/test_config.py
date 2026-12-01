from shop.config import database_url


def test_database_url_points_to_postgres():
    assert database_url().startswith('postgresql')
