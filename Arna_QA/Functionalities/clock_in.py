from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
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
def setup_driver():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--use-fake-ui-for-media-stream")  # auto-allow camera/mic if needed
    
    # ✅ This part makes Chrome always allow geolocation automatically
    prefs = {
        "profile.default_content_setting_values.geolocation": 1,  # 1 = allow, 2 = block
        "profile.default_content_setting_values.notifications": 1,
        "profile.managed_default_content_settings.geolocation": 1
    }
    chrome_options.add_experimental_option("prefs", prefs)
    
    driver = webdriver.Chrome(options=chrome_options)
    return driver

# ---- TEST FUNCTIONS ----
def add_planned_activity(driver, index, title, priority_text):
    try:
        activity_input = driver.find_element(By.NAME, f"planned_activity_title_{index}")
        activity_input.send_keys(title)
        log_step(f"Activity {index} title entered: {title}")

        priority_dropdown = Select(driver.find_element(By.NAME, f"planned_activity_priority_{index}"))
        priority_dropdown.select_by_visible_text(priority_text)
        log_step(f"Activity {index} priority set to: {priority_text}")
        time.sleep(1)

    except Exception as e:
        log_step(f"Failed to add planned activity {index}", False, str(e))
        driver.quit()
        raise

def remove_planned_activity(driver, index):
    try:
        activity_items = driver.find_elements(By.CSS_SELECTOR, ".planned-activity-item")
        if index <= 0 or index > len(activity_items):
            raise IndexError(f"No activity found at index {index}")
        trash_button = activity_items[index - 1].find_element(By.CSS_SELECTOR, "button.remove-activity")
        trash_button.click()
        log_step(f"Planned Activity {index} deleted successfully")
    except Exception as e:
        log_step(f"Failed to delete planned activity {index}", False, str(e))
        driver.quit()
        raise

def add_daily_goal(driver, index, title, target, priority_text):
    try:
        daily_goal = driver.find_element(By.NAME, f"daily_goal_title_{index}")
        daily_goal.send_keys(title)
        log_step(f"Daily Goal {index} title entered: {title}")

        target_daily_goal = driver.find_element(By.NAME, f"daily_goal_target_{index}")
        target_daily_goal.send_keys(target)
        log_step(f"Daily Goal {index} target entered: {target}")

        target_dropdown = Select(driver.find_element(By.NAME, f"daily_goal_priority_{index}"))
        target_dropdown.select_by_visible_text(priority_text)
        log_step(f"Daily Goal {index} priority set to: {priority_text}")
        time.sleep(1)
    except Exception as e:
        log_step(f"Failed to add daily goal {index}", False, str(e))
        driver.quit()
        raise

# ---- MAIN TEST ----
if __name__ == "__main__":
    driver = setup_driver()
    driver.get("https://clockin.arnatech.id")

    try:
        # ---- LOGIN ----
        login = LoginPage(driver)
        login.login("owencau8@gmail.com", "@Arna098")
        time.sleep(3)

        assert "Welcome!" in driver.page_source
        log_step("ArnaTech Logged In")
        
        # ---- VIEW HISTORY ----
        try: 
            history_button = driver.find_element(By.LINK_TEXT, "History")
            history_button.click()
            log_step("Activity History Accessible!")
            time.sleep(1)
            
            # --- Check Initial Number of History ---
            
            initial_activity_history_data = driver.find_elements(By.LINK_TEXT, "View Details")
            count_initial_history_data = len(initial_activity_history_data)
            log_step(f"Found {count_initial_history_data} History Data.")
            dashboard_button = driver.find_element(By.LINK_TEXT,"Dashboard").click()
        
        except Exception as e:
            log_step("Failed to count initial historical data", False, str(e))
            driver.quit()
        
        # ---- CLOCK IN ----
        clock_in_button = driver.find_element(By.ID, "check-in-btn")
        clock_in_button.click()
        time.sleep(2)
        log_step("Clock In button clicked")

        # ---- PLANNED ACTIVITIES ----
        add_planned_activity(driver, 1, "Test-only", "Low")
        driver.find_element(By.ID, "add-activity").click()
        time.sleep(1)
        add_planned_activity(driver, 2, "Test-only-2", "Medium")
        driver.find_element(By.ID, "add-activity").click()
        time.sleep(1)
        add_planned_activity(driver, 3, "Test-only-3", "High")
        remove_planned_activity(driver, 3)

        # ---- DAILY GOALS ----
        add_daily_goal(driver, 1, "Sukses", "80", "Critical")
        driver.find_element(By.ID, "add-goal").click()
        time.sleep(1)
        add_daily_goal(driver, 2, "Kerja", "100", "High")

        # ---- PROBLEMS ----
        problems_text = driver.find_element(By.NAME, "morning_problems")
        problems_text.send_keys("Nothing")
        log_step("Problems text entered")
        time.sleep(2)

        # ---- SUBMIT ----
        submit_clock_in_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        submit_clock_in_button.click()
        log_step("Submit Clock In button clicked")
        time.sleep(5)
        
        try:     
            # --- Check Post Clock In Data ---
            driver.find_element(By.LINK_TEXT,"History")
            final_activity_history_data = driver.find_elements(By.LINK_TEXT, "View Details")
            count_final_history_data = len(final_activity_history_data)
            log_step(f"Found {count_final_history_data} History Data.")
        
            if(count_initial_history_data < count_final_history_data):
                log_step("Clock In Records Successfully Inserted")
            
            elif(count_final_history_data == count_final_history_data):
                log_step("Clock In Records does not successfully Inserted")
                
            else:
                log_step("Records Page Error / Database could not fetch data")
                
        except Exception as e:
            log_step("Failed to count final historical data", False, str(e))
            driver.quit()
        
    except Exception as e:
        log_step("Test Execution Failed", False, str(e))
    finally:
        time.sleep(3)
        driver.quit()
