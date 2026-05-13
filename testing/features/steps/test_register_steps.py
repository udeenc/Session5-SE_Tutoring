# File: features/steps/test_register_steps.py

import pytest
import time
from pytest_bdd import scenario, given, when, then, parsers
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

"""
PARABANK TUTORIAL ASSIGNMENT:
1. Website: https://parabank.parasoft.com/parabank/index.htm
2. Libraries: selenium, pytest, webdriver-manager
3. Scenarios: 1 Positive, 2 Negative (Embedded via Gherkin)
"""

# WebDriver Fixture
@pytest.fixture
def browser():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

# Scenario Mappings
@scenario('../register.feature', 'Successful registration with valid data')
def test_positive_registration():
    pass

@scenario('../register.feature', 'Registration fails due to password mismatch')
def test_negative_registration_mismatch():
    pass

@scenario('../register.feature', 'Registration fails due to empty required fields')
def test_negative_registration_empty_fields():
    pass

# Step Definitions
@given("the user opens the ParaBank registration page")
def open_url(browser):
    browser.get("https://parabank.parasoft.com/parabank/register.htm")

@when("the user enters all valid registration details")
def enter_valid_details(browser):
    # Generating a unique username to ensure test repeatability
    timestamp = int(time.time())
    browser.find_element(By.ID, "customer.firstName").send_keys("John")
    browser.find_element(By.ID, "customer.lastName").send_keys("Doe")
    browser.find_element(By.ID, "customer.address.street").send_keys("123 Test St")
    browser.find_element(By.ID, "customer.address.city").send_keys("Test City")
    browser.find_element(By.ID, "customer.address.state").send_keys("Test State")
    browser.find_element(By.ID, "customer.address.zipCode").send_keys("12345")
    browser.find_element(By.ID, "customer.phoneNumber").send_keys("0812345678")
    browser.find_element(By.ID, "customer.ssn").send_keys("555-666")
    browser.find_element(By.ID, "customer.username").send_keys(f"user_{timestamp}")
    browser.find_element(By.ID, "customer.password").send_keys("Secret123")
    browser.find_element(By.ID, "repeatedPassword").send_keys("Secret123")

@when("the user enters mismatched passwords")
def enter_mismatched_passwords(browser):
    browser.find_element(By.ID, "customer.username").send_keys("mismatch_test")
    browser.find_element(By.ID, "customer.password").send_keys("Password1")
    browser.find_element(By.ID, "repeatedPassword").send_keys("Password2")

@when("the user leaves the First Name field empty")
def empty_field(browser):
    browser.find_element(By.ID, "customer.firstName").send_keys("")
    browser.find_element(By.ID, "customer.lastName").send_keys("Doe")

@when("the user clicks the Register button")
def click_register(browser):
    browser.find_element(By.CSS_SELECTOR, "input[value='Register']").click()

@then(parsers.parse('the system displays the success message "{message}"'))
def check_success(browser, message):
    result_text = browser.find_element(By.XPATH, "//div[@id='rightPanel']/p").text
    assert message in result_text

@then(parsers.parse('the system displays the error message "{message}"'))
def check_error(browser, message):
    error_msg = browser.find_element(By.XPATH, f"//*[contains(text(), '{message}')]")
    assert error_msg.is_displayed()