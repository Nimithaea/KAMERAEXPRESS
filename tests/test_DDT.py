
from playwright.sync_api import Page, expect
import pytest

import csv

def get_csv_data():
   data = []
   with open("./test_data/Book1.csv", newline="") as csvfile:
       reader = csv.DictReader(csvfile)
       for row in reader:
           data.append(row)
   return data

@pytest.mark.parametrize(
    "username,password,expected",
    [
        (row["username"], row["password"], row["expected"].strip().upper() == "TRUE")
        for row in get_csv_data()
    ]
)

# @pytest.mark.parametrize(
#     "username,password,expected",
#     [
#         ("Admin", "admin123", True),
#         ("User1", "admin123", False)
#     ]
# )
def test_example(page: Page, username, password, expected) -> None:
    page.context.clear_cookies()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    expect(page.get_by_role("textbox", name="Username")).to_be_visible()

    page.get_by_role("textbox", name="Username").fill(username)
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("textbox", name="Password").press("Enter")

    if expected:
        expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()
        expect(page.get_by_text("Time at Work")).to_be_visible()
        expect(page.get_by_text("My Actions")).to_be_visible()
    else:
        expect(page.get_by_text("Invalid credentials")).to_be_visible()




from playwright.sync_api import Page, expect
import pytest
import json


# Read test data from JSON
def get_json_data():
    with open("./test_data/login_data.json", "r") as jsonfile:
        data = json.load(jsonfile)

    return data


# Parameterize test cases using JSON data
@pytest.mark.parametrize(
    "username,password,expected",
    [
        (row["username"], row["password"], row["expected"])
        for row in get_json_data()
    ]
)
def test_example(page: Page, username, password, expected) -> None:

    # Clear browser cookies
    page.context.clear_cookies()

    # Open OrangeHRM login page
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    # Verify login page is displayed
    expect(page.get_by_role("textbox", name="Username")).to_be_visible()

    # Enter username and password
    page.get_by_role("textbox", name="Username").fill(username)
    page.get_by_role("textbox", name="Password").fill(password)

    # Click Login
    page.get_by_role("textbox", name="Password").press("Enter")

    # Validate login result
    if expected:
        expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()
        expect(page.get_by_text("Time at Work")).to_be_visible()
        expect(page.get_by_text("My Actions")).to_be_visible()

    else:
        expect(page.get_by_text("Invalid credentials")).to_be_visible()
