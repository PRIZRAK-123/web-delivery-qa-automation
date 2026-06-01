import pytest
from selenium import webdriver

@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    
    # Чтобы видеть браузер глазами, строка ниже закомментирована
    # options.add_argument("--headless")  
    
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    # Полный автомат: Selenium сам увидит обновленный Chrome и запустит его
    driver = webdriver.Chrome(options=options)
    
    yield driver
    driver.quit()