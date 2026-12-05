# test_open_site.py : our first pytest test.
# pytest only runs files named test_*.py and functions named test_*.


def test_site_opens(driver):
    # "driver" is the fixture from conftest.py.
    # pytest opens Chrome, gives it to us, and closes it afterwards.

    driver.get("https://www.saucedemo.com/")
    # ACT: open the website.

    assert "Swag Labs" in driver.title, f"Unexpected title: {driver.title}"
    # VERIFY: True = the test passes. False = it fails and shows this message.