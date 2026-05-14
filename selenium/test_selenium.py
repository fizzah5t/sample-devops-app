from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)

driver.get("http://host.docker.internal:5000")

title = driver.find_element(By.TAG_NAME, "h1").text

assert title == "Hello DevOps"

print("Selenium Test Passed")

driver.quit()