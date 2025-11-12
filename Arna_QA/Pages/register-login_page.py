from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://clockin.arnatech.id")

# Confirmation Log
def log_step(step, success=True, detail=""):
    status = "✅ SUCCESS" if success else "❌ FAILED"
    print(f"{status}: {step} {detail}")

try:
    # To Check Page Availability
    assert "Sign in to your account" in driver.page_source
    log_step("ArnaTech Clockin - Login Page Successfully Loaded")
    time.sleep(2)
except Exception as e:
    log_step("Page failed to load", False, str(e))
    driver.quit()

# Access Register Page
try:
    # To Check Page Availability
    register_button = driver.find_element(By.ID, "registerTabBtn")
    register_button.click()
    assert "Create new account" in driver.page_source
    log_step("ArnaTech Clockin - Register Successfully Loaded")
    time.sleep(2)
except Exception as e:
    log_step("Page failed to load", False, str(e))
    driver.quit()
