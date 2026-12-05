from selenium import webdriver
# Lets Python control Chrome.

from selenium.webdriver.common.by import By
# By tells Selenium HOW to find an element (ID, CSS selector, XPath...).

from selenium.common.exceptions import TimeoutException

from selenium.webdriver.support.ui import WebDriverWait
# WebDriverWait is the tool that waits for a condition.

from selenium.webdriver.support import expected_conditions as EC
# expected_conditions holds ready-made conditions such as
# "element is visible" or "element is clickable".
# "as EC" gives it a short name, so we can write EC.something.

driver = webdriver.Chrome()
## Create a Chrome browser object.
# This opens a new Chrome browser window.

driver.maximize_window()#optional
# Maximize the browser window.

wait = WebDriverWait(driver, 10)
# Create ONE wait object that will wait UP TO 10 seconds.
# 10 is a maximum, not a fixed delay. If the condition is true after
# 1 second, the script continues after 1 second.
# Behind the scenes it re-checks the condition about every 0.5 seconds.

driver.get("https://www.saucedemo.com/")
 #Open the SauceDemo website in Chrome.
# get() is used to navigate to a given website URL.
# Open the login page.
# Before login, the URL is:  https://www.saucedemo.com/
#   https://             -> protocol (secure connection)
#   www.saucedemo.com    -> website domain
#   /                    -> the home (login) page

username_box = wait.until(EC.visibility_of_element_located((By.ID, "user-name")))
# wait.until(condition) pauses until the condition is True, then RETURNS the element.
#
# EC.visibility_of_element_located(...) means:
#   "the element exists in the page AND is visible on screen".
#
# NOTE THE DOUBLE BRACKETS: ((By.ID, "user-name"))
#   The locator is ONE tuple: (By.ID, "user-name").
#   The outer brackets belong to the function call.
#   Writing (By.ID, "user-name") with single brackets is a very common mistake.


password_box = wait.until(EC.visibility_of_element_located((By.ID, "password")))

login_button = wait.until(EC.element_to_be_clickable((By.ID, "login-button")))
## element_to_be_clickable = visible AND enabled, so a click will really work.
# Use it for buttons and links.

#action 
username_box.send_keys("standard_user")
# send_keys() types text into the field, like a real user on the keyboard.

password_box.send_keys("secret_sauce")
# Type the password.

login_button.click()
# Click the login button to submit the form.


#wait for next page to verify login success

wait.until(EC.url_contains("inventory.html"))
# Wait until the URL contains "inventory".
# After clicking Login the page takes a moment to change.
# Without this wait, driver.current_url could still show the login URL
# and your test would fail even though login worked.


title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title")))
# Wait until the "Products" heading is visible, then use it.

print("Current URL:", driver.current_url)
# current_url returns the URL the browser is on RIGHT NOW.

# After a successful login the website sends you to:
#   https://www.saucedemo.com/inventory.html
#
#   /inventory.html  -> the PAGE NAME (the end of the URL).
#                       "inventory" means the store's list of products,
#                       so this is the Products page.
#
# If login FAILS (wrong password), you stay on:
#   https://www.saucedemo.com/
# and the word "inventory" is NOT in the URL.


print("Heading:", title.text)

assert title.text == "Products","Login failed: not on the Products page"
print("TEST PASSED: login works (using explicit waits)")

#what happen when wait fails
try:
    wait.until(EC.visibility_of_element_located((By.ID, "nonexistent-element")))
    # This element is not on the page, so the wait keeps trying for 10 seconds
    # and then gives up with TimeoutException
except TimeoutException:
        print("Expected result: element not found after waiting 10 seconds")
    # try/except lets the script continue instead of crashing.

driver.quit()
# Always close the browser at the end.
     