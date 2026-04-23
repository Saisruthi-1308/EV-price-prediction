from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

base_url = "https://www.bikedekho.com/electric-scooters"
driver.get(base_url)
time.sleep(5)

# Get scooter links
links = driver.find_elements(By.CSS_SELECTOR, "a.model-name")
urls = [link.get_attribute("href") for link in links]

data = []

for url in urls[:10]:  # limit to 10 for testing
    driver.get(url)
    time.sleep(3)

    try:
        name = driver.find_element(By.TAG_NAME, "h1").text
    except:
        name = None

    try:
        price = driver.find_element(By.CLASS_NAME, "price").text
    except:
        price = None

    specs_text = driver.page_source

    def extract(keyword):
        try:
            return specs_text.split(keyword)[1].split("<")[0]
        except:
            return None

    range_km = extract("Range")
    battery = extract("Battery Capacity")
    charging = extract("Charging Time")
    speed = extract("Top Speed")
    motor = extract("Motor Power")
    weight = extract("Kerb Weight")

    data.append([
        name, price, range_km, battery,
        charging, speed, motor, weight
    ])

driver.quit()

df = pd.DataFrame(data, columns=[
    "Model Name", "Price", "Range",
    "Battery Capacity", "Charging Time",
    "Top Speed", "Motor Power", "Kerb Weight"
])

print(df.head())
df.to_excel("final_ev_data.xlsx", index=False)