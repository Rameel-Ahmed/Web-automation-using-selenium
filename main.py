from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import os

chrome_options = Options()
chrome_options.add_argument("--disable-search-engine-choice-screen")

download_path = os.getcwd()
prefs = {'download.default_directory': download_path}
chrome_options.add_experimental_option('prefs', prefs)

service = Service('chromedriver-win64/chromedriver.exe')
driver = webdriver.Chrome(service=service, options=chrome_options)
driver.get('https://demoqa.com/login')

username_field = WebDriverWait(driver,5).until(EC.visibility_of_element_located((By.ID, 'userName')))
password_field = WebDriverWait(driver,5).until(EC.visibility_of_element_located((By.ID, 'password')))
login_button = driver.find_element(By.ID, 'login')

username_field.send_keys("aliRaza123")
password_field.send_keys("A@bcdef1")
driver.execute_script("arguments[0].click();", login_button)

elements = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.XPATH, '//*[@id="app"]/div/div/div/div[1]/div/div/div[1]/span/div'))
)
elements.click()

text_box =  WebDriverWait(driver,5).until(EC.visibility_of_element_located((By.ID, 'item-0')))
text_box.click()

fullname_field =  WebDriverWait(driver,5).until(EC.visibility_of_element_located((By.ID, 'userName')))
email_field =  WebDriverWait(driver,5).until(EC.visibility_of_element_located((By.ID, 'userEmail')))
current_address_field =  WebDriverWait(driver,5).until(EC.visibility_of_element_located((By.ID, 'currentAddress')))
permanent_address_field =  WebDriverWait(driver,5).until(EC.visibility_of_element_located((By.ID, 'permanentAddress')))

submit_button = driver.find_element(By.ID, 'submit')


fullname_field.send_keys("Ali Raza")
email_field.send_keys("testing@testing.com")
permanent_address_field.send_keys("Cure MD Davis Road")
current_address_field.send_keys("Cure MD Davis Road")
driver.execute_script("arguments[0].click();", submit_button)

try:
    driver.execute_script("document.getElementById('fixedban').remove();")
except:
    pass

upload_download = WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.ID, 'item-7'))
)
upload_download.click()

download_button = driver.find_element(By.ID, 'downloadButton')
driver.execute_script("arguments[0].click();", download_button)



input('Press Enter to close the browser')

driver.quit()
