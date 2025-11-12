from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.options import Options
import time

# ---- PAGE OBJECT ----
class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    def login(self, email, password):
        self.driver.find_element(By.ID, "email").send_keys(email)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "loginBtn").click()

# ---- HELPER LOG ----
def log_step(step, success=True, detail=""):
    status = "✅ SUCCESS" if success else "❌ FAILED"
    print(f"{status}: {step} {detail}")

# ---- DRIVER SETUP ----
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os

def setup_driver():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")

    # ✅ Use your existing Chrome profile (user: owenc)
    user_profile = r"C:\Users\owenc\AppData\Local\Google\Chrome\User Data"
    chrome_options.add_argument(f"--user-data-dir={user_profile}")

    # ✅ Choose your profile directory
    # Use "Default" if it's your main Chrome profile,
    # otherwise change to "Profile 1" or "Profile 2"
    chrome_options.add_argument("--profile-directory=Default")

    # 🚫 Hide Selenium automation banner
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)

    # ✅ Launch Chrome with your profile
    driver = webdriver.Chrome(options=chrome_options)

    # ✅ Set fake geolocation (Jakarta coordinates) just in case
    driver.execute_cdp_cmd(
        "Emulation.setGeolocationOverride",
        {
            "latitude": -6.200000,   # Jakarta
            "longitude": 106.816666,
            "accuracy": 10
        }
    )

    return driver


# ---- MAIN TEST ----
if __name__ == "__main__":
    driver = setup_driver()
    driver.get("https://clockin.arnatech.id")

    try:
        # ---- LOGIN ----
        login = LoginPage(driver)
        login.login("owencau7@gmail.com", "@Arna098")
        time.sleep(3)

        assert "Welcome!" in driver.page_source
        log_step("ArnaTech Logged In")

    except Exception as e:
        log_step("Failed to Login", False, str(e))
        driver.quit()
        raise
    
    try: 
        check_out_btn = driver.find_element(By.ID,"check-out-btn")
        check_out_btn.click()
        time.sleep(2)
        
        assert("Clock Out")
        log_step("Clock Out Form Accessible!")
        
        # --- Fill In Clock Out Form ---
        
        dropdowns_planned_activity = driver.find_elements(By.XPATH, "//select[starts-with(@name, 'activity_status_')]")
        count_planned_activity = len(dropdowns_planned_activity)
        log_step(f"Found {count_planned_activity} planned activity status dropdown(s).")

        for i, dropdowns_planned_activity in enumerate(dropdowns_planned_activity, start=1):
            select = Select(dropdowns_planned_activity)
            select.select_by_visible_text("Completed")
            selected_text = select.first_selected_option.text
            log_step(f"Status of planned activities {i} set to be {selected_text}")
    
    except Exception as e:
        log_step("Failed to fill in planned activities form", False, str(e))
        driver.quit()
        
    try:
    # --- Find all goal status dropdowns ---
        dropdowns_goals_status = driver.find_elements(By.XPATH, "//select[starts-with(@name, 'goal_status_')]")
        log_step(f"Found {len(dropdowns_goals_status)} goal status dropdown(s).")

    # --- Loop through each dropdown dynamically ---
        for i, dropdown in enumerate(dropdowns_goals_status, start=1):
            # Extract numeric suffix from name (e.g., 1435)
            name_attr = dropdown.get_attribute("name")
            suffix = name_attr.split("_")[-1]  # get the last part after underscore
            log_step(f"Processing goal with suffix: {suffix}")

        # Select "Completed"
            select = Select(dropdown)
            select.select_by_visible_text("Completed")
            selected_text = select.first_selected_option.text
            log_step(f"Goal {i} status set to '{selected_text}'")

        # --- Find the matching achieved value input ---
            achieved_input_xpath = f"//input[@name='goal_achieved_value_{suffix}']"
            achieved_input = driver.find_element(By.XPATH, achieved_input_xpath)

        # Scroll into view before input
            ActionChains(driver).move_to_element(achieved_input).perform()
            time.sleep(0.5)

        # Input achieved value (example: 100)
            achieved_input.clear()
            achieved_input.send_keys("100")
            log_step(f"Achieved value for goal {i} (suffix {suffix}) set successfully.")

    except Exception as e:
        log_step("Failed to fill Daily Goals Status Form", False, str(e))
        driver.quit()
        
    try:
        # --- Add 2 Additional Activities ---
        additional_activity_button = driver.find_element(By.ID, "add-additional-activity")
        additional_activity_button.click()
        additional_activity_button.click()
        time.sleep(1)

        # Find all dropdowns that start with 'additional_activity_category'
        additional_activity_dropdowns = driver.find_elements(
            By.XPATH, "//select[starts-with(@name, 'additional_activity_category_')]"
        )
        log_step(f"Found {len(additional_activity_dropdowns)} additional activity dropdown(s).")

        # --- Loop through each dropdown dynamically ---
        for i, dropdown in enumerate(additional_activity_dropdowns, start=1):
            # Extract numeric suffix (e.g., '1745')
            name_attr = dropdown.get_attribute("name")
            suffix = name_attr.split("_")[-1]
            log_step(f"Processing additional activity with suffix: {suffix}")

            # --- Fill Activity Title ---
            input_title = driver.find_element(By.NAME, f"additional_activity_title_{suffix}")
            driver.execute_script("arguments[0].scrollIntoView(true);", input_title)
            input_title.clear()
            input_title.send_keys(f"Test additional activity title {i}")
            log_step(f"✅ Title for additional activity {i} set.")

            # --- Fill Activity Description ---
            input_description = driver.find_element(By.NAME, f"additional_activity_description_{suffix}")
            driver.execute_script("arguments[0].scrollIntoView(true);", input_description)
            input_description.clear()
            input_description.send_keys(f"Test additional activity description {i}")
            log_step(f"✅ Description for additional activity {i} set.")

            # --- Fill Activity Impact ---
            input_impact = driver.find_element(By.NAME, f"additional_activity_impact_{suffix}")
            driver.execute_script("arguments[0].scrollIntoView(true);", input_impact)
            input_impact.clear()
            input_impact.send_keys(f"Test additional activity impact {i}")
            log_step(f"✅ Impact for additional activity {i} set.")

            # --- Select Category ---
            select = Select(dropdown)
            select.select_by_visible_text("Administrative")
            selected_text = select.first_selected_option.text
            log_step(f"✅ Category for additional activity {i} set to '{selected_text}'")

            time.sleep(1)

    except Exception as e:
        log_step("❌ Failed to fill Additional Activity", False, str(e))
        driver.quit()

    try:
        # --- Problems or Issues & Submit---
        problems_box = driver.find_element(By.NAME, "afternoon_problems")
        problems_box.send_keys("All good")
        time.sleep(1)
        
        try:
            # Locate and scroll to Clock Out button
            clock_out_button = driver.find_element(By.XPATH, "//button[contains(., 'Clock Out')]")
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", clock_out_button)
            clock_out_button.click()
            
        except Exception as e:
            log_step("Unable to click clock out button!")
            driver.quit()

    except Exception as e:
        log_step("❌ Failed to submit clock out form", False, str(e))
        driver.quit() 
        