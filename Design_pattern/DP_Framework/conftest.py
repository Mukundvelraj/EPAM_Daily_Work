import pytest
from singleton_factory import DriverManager

@pytest.fixture(scope="module")
def driver():
    driver = DriverManager.get_driver("Chrome")
    yield driver
    DriverManager.close_browser()