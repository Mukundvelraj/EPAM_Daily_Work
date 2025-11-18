import pytest
from action_file import Data

def test_data_login(driver):
    data = Data(driver)
    data.username("standard_user")
    data.password("secret_sauce")
    data.log_in()
    data.menu()
    data.log_out()
