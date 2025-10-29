from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.get("http://127.0.0.1:5000")
    driver.find_element(By.ID, "name").send_keys("Alice Doe")
    driver.find_element(By.ID, "email").send_keys("alice@example.com")
    driver.find_element(By.ID, "password").send_keys("testpassword")
    driver.find_element(By.XPATH, "//input[@type='submit']").click()
    time.sleep(1)
    body_text = driver.find_element(By.TAG_NAME, 'body').text
    assert "Thank you for registering, Alice Doe!" in body_text
    print("Test passed: Confirmation found.")
except AssertionError:
    print("Test failed: Confirmation message not found.")
finally:
    driver.quit()
