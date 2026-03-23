from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
from datetime import datetime

print("Crypto Tracker Started...")

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://coinmarketcap.com/")

time.sleep(5)

rows = driver.find_elements(By.XPATH, "//tbody/tr")

data = []

time_now = datetime.now()

for row in rows[:15]:

    name = row.find_element(By.XPATH, ".//td[3]").text
    price = row.find_element(By.XPATH, ".//td[4]").text
    change = row.find_element(By.XPATH, ".//td[5]").text

    data.append([name, price, change, time_now])

driver.quit()

df = pd.DataFrame(data,
columns=["Coin","Price","24h Change","Time"])

df.to_excel("my_crypto_data.xlsx", index=False)

print("Crypto Data Collection Finished")