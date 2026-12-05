# =====================================================================
# STEP 4: Add a product to the cart and check the result
#
# What this script does, in plain words:
#   1. Opens Chrome and goes to the SauceDemo website
#   2. Logs in
#   3. Clicks "Add to cart" on one product
#   4. Checks that the red number (badge) on the cart icon shows 1
#   5. Opens the cart and checks the product is inside
#   6. Removes the product and checks the cart is empty
#
# A TEST = do an action + CHECK that the result is what we expect.
# =====================================================================


# ---------------------------------------------------------------------
# IMPORTS: bring in the tools we need.
# Python only knows its basic commands. Everything else must be imported
# first, and imports go at the TOP of the file.
# ---------------------------------------------------------------------

from selenium import webdriver
# webdriver lets Python open and control a real browser (like a robot
# using Chrome for you).

from selenium.webdriver.common.by import By
# By tells Selenium HOW to find something on the page:
# By.ID, By.CLASS_NAME, By.CSS_SELECTOR, By.XPATH ...

from selenium.webdriver.support.ui import WebDriverWait
# WebDriverWait makes Selenium WAIT until something is ready
# (for example, until a button has appeared).

from selenium.webdriver.support import expected_conditions as EC
# expected_conditions is a list of ready-made things to wait for, like
# "element is visible" or "element is clickable".
# "as EC" is just a short nickname, so we can type EC.something.

import time
# time gives us time.sleep(), which pauses the script.
# We use it ONLY so that YOU can watch what happens in the browser.


# ---------------------------------------------------------------------
# SETTINGS you can change
# ---------------------------------------------------------------------

PAUSE = 3
# How many seconds to pause at the important moments, so you can look
# at the browser. Make it 5 to go slower. Set it to 0 to switch pauses off.


# ---------------------------------------------------------------------
# SETUP: open the browser
# ---------------------------------------------------------------------

driver = webdriver.Chrome()
# Opens a new Chrome window.
# "driver" is a variable (a name we chose) that stands for that browser.
# From now on, driver.something(...) means "browser, do something".

driver.maximize_window()
# Make the window full size so the page looks the same every time.

wait = WebDriverWait(driver, 10)
# A "waiter" that waits UP TO 10 seconds.
# 10 is a maximum, not a fixed delay. If the thing we wait for appears
# after 1 second, the script continues after 1 second.


# ---------------------------------------------------------------------
# try: ... finally:
#   "try"     = run the code inside it.
#   "finally" = ALWAYS run this part at the end, even if a check failed.
#
# We use it so Chrome does NOT close by itself. The "finally" part at
# the bottom waits for you to press Enter, so you can look at the page
# even when something fails.
# ---------------------------------------------------------------------

try:

    # =================================================================
    # PART A: LOG IN
    # =================================================================

    driver.get("https://www.saucedemo.com/")
    # get() opens a web address, like typing it in the address bar and
    # pressing Enter.

    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
    # Read this line from the inside out:
    #   (By.ID, "user-name")
    #       -> "the element whose id is user-name" (the username box)
    #   EC.visibility_of_element_located(...)
    #       -> "the condition: that element is visible on the page"
    #   wait.until(...)
    #       -> "wait until that is true (maximum 10 seconds), then give
    #           me the element"
    #   .send_keys("standard_user")
    #       -> "type this text into the element", like a keyboard
    #
    # NOTE the double brackets (( )): the locator (By.ID, "user-name") is
    # ONE pair of values, so it has its own brackets inside the call.

    wait.until(EC.visibility_of_element_located((By.ID, "password"))).send_keys("secret_sauce")
    # Same idea: wait for the password box, then type the password.

    wait.until(EC.element_to_be_clickable((By.ID, "login-button"))).click()
    # element_to_be_clickable = visible AND able to be clicked.
    # Use it for buttons and links. .click() clicks the Login button.

    wait.until(EC.url_contains("inventory"))
    # After clicking Login the page takes a moment to change.
    # This waits until the web address contains the word "inventory".
    # (The Products page is https://www.saucedemo.com/inventory.html)
    # Without this wait, the next line might run too early.

    print(">> Logged in. Look at the cart icon: no number on it yet.")
    time.sleep(PAUSE)


    # =================================================================
    # PART B: ADD A PRODUCT TO THE CART
    # =================================================================

    wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))).click()
    # Waits until the "Add to cart" button of the Sauce Labs Backpack can
    # be clicked, then clicks it.
    #
    # Where does this id come from? Right-click the button in Chrome,
    # choose Inspect, and read the id in the HTML. Every product follows
    # the same pattern:  add-to-cart-<product-name-with-hyphens>

    print(">> Backpack added. LOOK: red 1 on the cart icon, button says Remove.")
    time.sleep(PAUSE)


    # =================================================================
    # PART C: CHECK THE CART BADGE SHOWS 1
    # The "badge" is the small red number on the cart icon. It only
    # appears AFTER you add something, so we must WAIT for it.
    # =================================================================

    badge = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
    # Wait until the badge is visible, and save it in a variable "badge"
    # so we can use it below.

    print("Cart badge:", badge.text)
    # badge.text is the text you can SEE inside that element ("1").

    assert badge.text == "1", f"Expected badge '1' but got '{badge.text}'"
    # assert = the CHECK. This is what makes the script a real TEST.
    #   - If the condition is True, the script quietly continues.
    #   - If it is False, the script stops with an AssertionError and
    #     shows the message after the comma.
    #
    # Why "1" in quotes? Text from a web page is always a string (text),
    # not a number, so we compare with the text "1".
    #
    # The f before the message lets us put variables inside { }, so a
    # failure shows exactly what the page displayed, for example:
    #   Expected badge '1' but got '2'


    # =================================================================
    # PART D: CHECK THE BUTTON NOW SAYS "Remove"
    # =================================================================

    remove_button = wait.until(EC.visibility_of_element_located((By.ID, "remove-sauce-labs-backpack")))
    # After we clicked "Add to cart", the website changed this button.
    # Its id changed from add-to-cart-... to remove-...
    # So we look for the NEW id. If the website did not change the
    # button, this line would time out and fail. That would be a bug.

    assert remove_button.text == "Remove", f"Expected 'Remove' but got '{remove_button.text}'"
    # The visible text of the button must be exactly "Remove".


    # =================================================================
    # PART E: OPEN THE CART PAGE
    # =================================================================

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    # find_element finds ONE element on the page right now (no waiting).
    # Here it is the cart icon, which is a link. .click() opens the cart.

    wait.until(EC.url_contains("cart"))
    # Wait until the address contains "cart"
    # (https://www.saucedemo.com/cart.html).

    cart_title = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='title']")))
    # [data-test='title'] means: "the element that has the attribute
    # data-test equal to title".
    # Developers add data-test attributes on purpose to make testing
    # easier, which is why they are a good locator choice.

    assert cart_title.text == "Your Cart", f"Expected 'Your Cart' but got '{cart_title.text}'"
    # Confirm we are really on the cart page by checking its heading.

    print(">> Cart page is open. LOOK: the backpack is listed.")
    time.sleep(PAUSE)


    # =================================================================
    # PART F: CHECK THE RIGHT PRODUCT IS IN THE CART
    # =================================================================

    item_names = [el.text for el in driver.find_elements(By.CLASS_NAME, "inventory_item_name")]
    # find_elements (with an s) returns a LIST of ALL matching elements,
    # not just the first one.
    # The part in [ ] is a "list comprehension". In plain words:
    #   "for every element (el) found, take its visible text, and put all
    #    those texts into a new list".
    # So item_names becomes something like ["Sauce Labs Backpack"].

    print("Items in cart:", item_names)

    assert item_names == ["Sauce Labs Backpack"], f"Unexpected cart contents: {item_names}"
    # We expect exactly ONE item with exactly this name. This would catch
    # bugs like: wrong product, two products, or an empty cart.


    # =================================================================
    # PART G: REMOVE THE PRODUCT AND CHECK THE CART IS EMPTY
    # =================================================================

    driver.find_element(By.ID, "remove-sauce-labs-backpack").click()
    # Click the Remove button inside the cart.

    wait.until(EC.invisibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
    # When the cart is empty the red badge DISAPPEARS (it does not show 0).
    # invisibility_of_element_located waits until the element is gone.

    print(">> Item removed. LOOK: empty cart and no red badge.")
    time.sleep(PAUSE)

    remaining = driver.find_elements(By.CLASS_NAME, "inventory_item_name")
    # find_elements returns an EMPTY list [] when nothing matches.
    # (find_element, without s, would crash instead.)

    assert len(remaining) == 0, "Cart should be empty after removing the item"
    # len() counts the items in the list. It must be 0.

    print("TEST PASSED: add to cart and remove from cart work")
    # We only reach this line if every assert above passed.


# ---------------------------------------------------------------------
# finally: this part ALWAYS runs, whether the test passed or failed.
# ---------------------------------------------------------------------
finally:

    input("Press Enter here to close Chrome...")
    # input() stops the script and waits for you to press Enter in the
    # terminal. Chrome stays open, so you can look at the page.

    driver.quit()
    # Close Chrome and end the Selenium session.
    # Always close the browser at the end, or old Chrome windows pile up.