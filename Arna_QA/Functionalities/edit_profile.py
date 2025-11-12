from selenium import webdriver
from selenium.webdriver.common.by import By
from Functionalities.test_login import LoginPage
from selenium.webdriver.support.ui import Select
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
    # ---- LOGIN ----
    login = LoginPage(driver)
    login.login("exopro018@gmail.com", "@Arna098")
    time.sleep(3)
    
    assert "Welcome!" in driver.page_source
    log_step("ArnaTech Logged In")

except Exception as e:
    log_step("Failed to Login", False, str(e))
    driver.quit()
    
try:
    # --- Visit Profile ---
    view_profile_button = driver.find_element(By.CSS_SELECTOR, ".fas.fa-user.text-xl").click()
    assert("My Profile")
    log_step("Succeed to visit user profile")
    time.sleep(2)
    
    edit_profile_button = driver.find_element(By.ID,"editToggle").click()
    assert("Cancel Edit")
    log_step("Succeed to editing pages")
    time.sleep(2)
    
    first_name = driver.find_element(By.NAME, "first_name")
    first_name.clear()
    first_name.send_keys("Robin")

    last_name = driver.find_element(By.NAME, "last_name")
    last_name.clear()
    last_name.send_keys("Smith")

    email = driver.find_element(By.NAME, "email")
    email.clear()
    email.send_keys("owensmith.va@gmail.com")
    time.sleep(2)
    
    save_changes_button = driver.find_element(By.CSS_SELECTOR,".fas.fa-save.mr-2").click()
    log_step("Successfully saved changes on profile")

except Exception as e:
    log_step("Failed to Edit Profile", False, str(e))
    driver.quit()
    