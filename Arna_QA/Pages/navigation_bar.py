from selenium import webdriver
from selenium.webdriver.common.by import By
from Functionalities.test_login import LoginPage
import time

driver = webdriver.Chrome()
driver.get("https://clockin.arnatech.id")

# ---- PAGE OBJECT ----
class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    def login(self, email, password):
        self.driver.find_element(By.ID, "email").send_keys(email)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "loginBtn").click()

# Confirmation Log
def log_step(step, success=True, detail=""):
    status = "✅ SUCCESS" if success else "❌ FAILED"
    print(f"{status}: {step} {detail}")

try:
    # ---- LOGIN TEST ----
    login = LoginPage(driver)
    login.login("owensmith.va@gmail.com", "@Arna098")
    time.sleep(3)

    assert "Welcome!" in driver.page_source
    log_step("ArnaTech Logged In")

except Exception as e:
    log_step("Failed to Login", False, str(e))
    driver.quit()
    
try:
    # --- Dashboard Page Availability ---
    assert "Welcome!" in driver.page_source
    log_step("ArnaTech Clockin - Dashboard Page Successfully Loaded")
    time.sleep(2)
except Exception as e:
    log_step("Page failed to load", False, str(e))
    driver.quit()

try:
    # --- History Page Availability ---
    history_button = driver.find_element(By.CSS_SELECTOR, ".fas.fa-history.text-sm")
    history_button.click()
    assert "Activity History" in driver.page_source
    log_step("ArnaTech Clockin - History Page Successfully Loaded")
    time.sleep(2)
except Exception as e:
    log_step("Page failed to load", False, str(e))
    driver.quit()
    
try:
    # --- Profile Page Availability ---
    profile_down_arrow = driver.find_element(By.CSS_SELECTOR, ".fas.fa-chevron-down.text-sm")
    profile_down_arrow.click()
    profile_button = driver.find_element(By.CSS_SELECTOR, ".fas.fa-user.mr-2")
    profile_button.click()
    
    assert "My Profile" in driver.page_source
    log_step("ArnaTech Clockin - Profile Page Successfully Loaded")
    time.sleep(2)
except Exception as e:
    log_step("Page failed to load", False, str(e))
    driver.quit()
    
try:
    # --- Log Out Button ---
    profile_down_arrow = driver.find_element(By.CSS_SELECTOR, ".fas.fa-chevron-down.text-sm")
    profile_down_arrow.click()
    logout_button = driver.find_element(By.CSS_SELECTOR, ".fas.fa-sign-out-alt.mr-2")
    logout_button.click()
    
    assert "Sign in to your account" in driver.page_source
    log_step("ArnaTech Clockin - Log out Button Success")
    time.sleep(2)
except Exception as e:
    log_step("Page failed to load", False, str(e))
    driver.quit()

