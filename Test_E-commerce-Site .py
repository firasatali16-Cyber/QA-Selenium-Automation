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
print("Website open ho gayi!")

driver.find_element(By.ID, "user-name").send_keys("standard_user")
print("Username enter ho gaya.")

driver.find_element(By.ID, "password").send_keys("secret_sauce")
print("Password enter ho gaya.")

driver.find_element(By.ID, "login-button").click()
print("Login button par click kar diya!")

driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
print("Product cart mein add ho gaya!")

driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
print("Cart page open ho gaya!")

driver.find_element(By.ID, "checkout").click()
print("Checkout form khul gaya!")

driver.find_element(By.ID, "first-name").send_keys("Firasat")
driver.find_element(By.ID, "last-name").send_keys("Ali")
driver.find_element(By.ID, "postal-code").send_keys("74200") # Pakistan ka postal code
print("User details enter ho gayin!")

driver.find_element(By.ID, "continue").click()

driver.find_element(By.ID, "finish").click()
print("Order successfully place ho gaya! Test Complete.")

time.sleep(10)

driver.quit()