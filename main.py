from selenium import webdriver
## Import webdriver from Selenium.
# It allows Python to control a web browser.
from selenium.webdriver.common.by import By
# By tells Selenium HOW to find an element (by ID, CSS selector, XPath, etc.).

import time
# Import time to use sleep().
driver = webdriver.Chrome()
## Create a Chrome browser object.
# This opens a new Chrome browser window.
driver.maximize_window()#optional
# Maximize the browser window.
driver.get("https://www.saucedemo.com/")
 #Open the SauceDemo website in Chrome.
# get() is used to navigate to a given website URL.
# Open the login page.
# Before login, the URL is:  https://www.saucedemo.com/
#   https://             -> protocol (secure connection)
#   www.saucedemo.com    -> website domain
#   /                    -> the home (login) page

print(driver.title)
# Print the title of the currently opened webpage.
# title returns the title displayed in the browser tab.
#finding elements

username_box = driver.find_element(By.ID,"user-name")
# find_element() returns the FIRST element that matches.
# By.ID means "look for an element whose id attribute is 'user-name'".
# "username_box" is just a variable name. You can choose any valid name,
# but a descriptive one makes the code easier to read.


password_box = driver.find_element(By.ID,"password")
# The password input field (id="password").

login_button = driver.find_element(By.ID,"login-button")
# The login button (id="login-button").

#act on elements

username_box.send_keys("standard_user")
# send_keys() types text into the field, like a real user on the keyboard.

password_box.send_keys("secret_sauce")
# Type the password.

login_button.click()
# Click the login button to submit the form.


#verify login success

print("Current URL:",driver.current_url)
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


page_heading = driver.find_element(By.CLASS_NAME,"title")
# .text returns the visible text of the element.
# On the products page the heading is "Products".

print("Page heading:",page_heading.text)
#print the heading of the page to verify that we are on the Products page.

assert "inventory" in driver.current_url,"Login failed: not on the inventory page"

# assert checks that a condition is True. If it is False, the script stops
# and shows your message. This is what makes it a TEST.
#
# "inventory" in driver.current_url asks:
#   "Does the URL contain the word 'inventory'?"
#   Login worked  -> URL contains it  -> True  -> the test continues.
#   Login failed  -> URL doesn't      -> False -> assert fails, message shown.
#
# A stricter version checks the whole URL:
#   assert driver.current_url == "https://www.saucedemo.com/inventory.html"


assert page_heading.text == "Products","Login failed: not on the Products page"
# A URL check alone is not enough. We ALSO check what is shown on the page,
# so we verify both WHERE we are (URL) and WHAT is displayed (heading).


print("TEST PASSED: login works")



time.sleep(10)
# Wait for 10 seconds before closing Chrome.
# Pause 10 seconds so you can look at the page.


driver.quit()
# Close the browser and end the Selenium session.
# quit() closes all browser windows opened by this driver.
