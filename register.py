from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Path to your ChromeDriver
service = Service(r"F:\\drivers\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service)

try:
    # 1. Open the website
    driver.get("https://demo.nopcommerce.com/register?returnUrl=%2F")
    driver.maximize_window()

    # Create WebDriverWait object
    wait = WebDriverWait(driver, 10)

    # Select gender (Male)
    gender_male = wait.until(EC.element_to_be_clickable((By.ID, "gender-male")))
    gender_male.click()

    # Fill first name
    first_name_input = wait.until(EC.presence_of_element_located((By.ID, "FirstName")))
    first_name_input.send_keys("Admin")

    # Fill last name
    last_name_input = wait.until(EC.presence_of_element_located((By.ID, "LastName")))
    last_name_input.send_keys("User")

    # Fill email
    email_input = wait.until(EC.presence_of_element_located((By.ID, "Email")))
    email_input.send_keys("admin123@test.com")

    # company name
    first_name_input = wait.until(EC.presence_of_element_located((By.ID, "Company")))
    first_name_input.send_keys("tiger-it")

    # Wait for password input and send keys
    password_input = wait.until(EC.presence_of_element_located((By.NAME, "Password")))
    password_input.send_keys("admin123")

    # Wait for confirm password input and send keys
    password_input = wait.until(EC.presence_of_element_located((By.NAME, "ConfirmPassword")))
    password_input.send_keys("admin123")

    # Wait for the login button and click it
    login_button = wait.until(EC.element_to_be_clickable((By.NAME, "register-button")))
    login_button.click()

    time.sleep(5)  # Just to see result before closing

finally:
    # 3. Close the browser
    driver.quit()
