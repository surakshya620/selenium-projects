# test_login.py : login tests

import pytest
# pytest is needed here for @pytest.mark.parametrize (explained below).

from selenium.webdriver.common.by import By
# By tells Selenium HOW to find an element (By.ID, By.CSS_SELECTOR...).

from selenium.webdriver.support.ui import WebDriverWait
# WebDriverWait makes Selenium wait until something is ready.

from selenium.webdriver.support import expected_conditions as EC
# Ready-made things to wait for (visible, clickable, URL contains...).


def login(driver, username, password):
    # A HELPER function. It is NOT a test (the name does not start with
    # test_), so pytest does not run it by itself. The tests below call
    # it, so we don't repeat the same lines in every test.

    wait = WebDriverWait(driver, 10)

    driver.get("https://www.saucedemo.com/")
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


def test_valid_login(driver):
    # TEST 1: a correct user can log in.

    login(driver, "standard_user", "secret_sauce")

    wait = WebDriverWait(driver, 10)
    wait.until(EC.url_contains("inventory"))
    # Wait until the URL contains "inventory" (the Products page).

    title = driver.find_element(By.CSS_SELECTOR, "[data-test='title']").text
    assert title == "Products", f"Expected 'Products' but got '{title}'"


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("locked_out_user", "secret_sauce", "locked out"),
        ("standard_user", "wrong_password", "do not match"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
    ids=["locked_user", "wrong_password", "empty_username", "empty_password"],
)
# parametrize runs the SAME test several times with DIFFERENT data.
# Each row above is one run: username, password, and the error we expect.
# You write the test once, and pytest reports 4 separate results.
def test_invalid_login(driver, username, password, expected_error):
    # The values from the table above arrive here as parameters.

    login(driver, username, password)

    wait = WebDriverWait(driver, 10)
    error = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    ).text
    # Wait for the red error message, then read its text.

    assert expected_error in error, f"Expected '{expected_error}' inside '{error}'"
    # Check the error message contains the words we expect.