from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# ---- PAGE OBJECT ----
class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    def login(self, email, password):
        self.driver.find_element(By.ID, "email").send_keys(email)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "loginBtn").click()


# ---- LOGGING FUNCTION ----
def log_step(step, success=True, detail=""):
    """Logs test step result with status icons."""
    status = "✅ SUCCESS" if success else "❌ FAILED"
    print(f"{status}: {step} {detail}")


# ✅ Only execute when this file is run directly
if __name__ == "__main__":
    driver = webdriver.Chrome()
    driver.get("https://clockin.arnatech.id")

    try:
        # ---- PAGE AVAILABILITY CHECK ----
        assert "Sign in to your account" in driver.page_source
        log_step("ArnaTech Clockin - Login Page Successfully Loaded")

        # ---- LOGIN TEST ----
        login = LoginPage(driver)
        login.login("exopro018@gmail.com", "@Arna098")
        time.sleep(3)

        assert "Welcome!" in driver.page_source
        log_step("ArnaTech Login Test Success")

    except AssertionError as e:
        log_step("Assertion failed", False, str(e))
    except Exception as e:
        log_step("Unexpected error during test", False, str(e))
    finally:
        driver.quit()
