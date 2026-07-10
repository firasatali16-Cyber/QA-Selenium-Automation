from selenium import webdriver
from selenium.webdriver.common.by import By
import time

options = webdriver.ChromeOptions()
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")

driver = webdriver.Chrome(options=options)
driver.set_page_load_timeout(15)

driver.get("https://www.saucedemo.com/")

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("wrong_password") # Galat password

driver.find_element(By.ID, "login-button").click()
print("Galat details ke sath login click kiya.")

time.sleep(2) # 2 second wait taake error dikhe
error_element = driver.find_element(By.CSS_SELECTOR, '[data-test="error"]')

if error_element.is_displayed():
    print("Negative Test Pass! Website ne error dikhaya: " + error_element.text)
else:
    print("Negative Test Fail! Website ne error nahi dikhaya.")

time.sleep(5)
driver.quit()