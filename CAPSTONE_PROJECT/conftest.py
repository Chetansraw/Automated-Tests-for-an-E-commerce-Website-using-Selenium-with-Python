import pytest
from config.config import Config
from utils.driver_factory import get_driver

@pytest.fixture(scope="class")
def init_driver(request):
    print("launching browser...")
    driver=get_driver("chrome")
    driver.maximize_window()
    driver.get(Config.BASE_URL)
    request.cls.driver=driver
    yield
    driver.quit()