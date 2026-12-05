# conftest.py : shared setup for ALL tests.
# pytest loads this file automatically. You never run it yourself.

import time
# time gives us time.sleep(), used only so YOU can watch the browser.

import pytest
# pytest gives us the @pytest.fixture tool used below.

from selenium import webdriver
# webdriver lets Python control a real Chrome browser.


WATCH_SECONDS = 3
# How many seconds Chrome stays open after each test, so you can look at it.
# Make it 5 to go slower. Set it to 0 when you no longer need to watch.


@pytest.fixture
# A FIXTURE is setup + cleanup code.
# Any test that has "driver" as a parameter receives the browser from here.
def driver():

    browser = webdriver.Chrome()
    # SETUP: open a new Chrome window. Every test gets its own fresh one.

    browser.maximize_window()
    # Same window size every time.

    yield browser
    # The test runs HERE.
    # Above this line = before the test. Below it = after the test.

    time.sleep(WATCH_SECONDS)
    # Pause so you can see the final page (for example, the red error message).

    browser.quit()
    # CLEANUP: close Chrome, even if the test failed.