# Required imports from Selenium and Python
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import os

# Configure Chrome options to disable search engine prompt and set download directory
chrome_options = Options()
chrome_options.add_argument("--disable-search-engine-choice-screen")
download_path = os.getcwd()  # Set current working directory as download folder
prefs = {'download.default_directory': download_path}
chrome_options.add_experimental_option('prefs', prefs)

# Setup ChromeDriver path and launch browser
service = Service('chromedriver-win64/chromedriver.exe')
driver = webdriver.Chrome(service=service, options=chrome_options)

# Step 1: Navigate to the login page
driver.get('https://demoqa.com/login')

# Step 2: Log in using username and password
username_field = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.ID, 'userName')))
password_field = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.ID, 'password')))
login_button = driver.find_element(By.ID, 'login')

username_field.send_keys("rameel123")
password_field.send_keys("A@bcdef1")
driver.execute_script("arguments[0].click();", login_button)

# Step 3: Click on the "Elements" section from the left panel
elements = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.XPATH, '//*[@id="app"]/div/div/div/div[1]/div/div/div[1]/span/div'))
)
elements.click()

# Step 4: Navigate to the "Text Box" form
text_box = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.ID, 'item-0')))
text_box.click()

# Step 5: Fill out the text box form
fullname_field = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.ID, 'userName')))
email_field = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.ID, 'userEmail')))
current_address_field = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.ID, 'currentAddress')))
permanent_address_field = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.ID, 'permanentAddress')))
submit_button = driver.find_element(By.ID, 'submit')

fullname_field.send_keys("Rameel Ahmed")
email_field.send_keys("testing@testing.com")
permanent_address_field.send_keys("Cure MD Davis Road")
current_address_field.send_keys("Cure MD Davis Road")
driver.execute_script("arguments[0].click();", submit_button)

# Step 6: Remove any banner/pop-up ad
try:
    driver.execute_script("document.getElementById('fixedban').remove();")
except:
    pass

# Step 7: Go to the "Upload and Download" section
upload_download = WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.ID, 'item-7'))
)
upload_download.click()

# Step 8: Download a sample file from the page
download_button = driver.find_element(By.ID, 'downloadButton')
driver.execute_script("arguments[0].click();", download_button)

# Step 9: Wait for user input before closing the browser
input('Press Enter to close the browser')

# Close the browser session
driver.quit()
