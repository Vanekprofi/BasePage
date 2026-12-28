import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--language", default="en")


@pytest.fixture(scope="function")
def browser(request):
    language = request.config.getoption("--language")
    options = webdriver.ChromeOptions()
    options.add_experimental_option("prefs", {"intl.accept_languages": language})
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()