from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

# 🔧 Setup driver
driver = webdriver.Chrome()

# 🌐 Open website
driver.get("https://www.bikedekho.com/electric-scooters")

time.sleep(5)  # initial load

# 🔁 Scroll to load all items (IMPORTANT)
for _ in range(3):  # scroll multiple times
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

# 📦 Get all scooter blocks
rows = driver.find_elements(By.XPATH, "//div[contains(@class,'listItem')]")

print("Total scooters found:", len(rows))

# 📊 Extract data
data = []

for r in rows:
    try:
        name = r.find_element(By.XPATH, ".//a[contains(@class,'model-name')]").text
    except:
        name = None

    try:
        price = r.find_element(By.XPATH, ".//div[contains(@class,'price')]").text
    except:
        price = None

    try:
        specs = r.find_element(By.XPATH, ".//div[contains(@class,'specifications')]").text
    except:
        specs = None

    data.append({
        "name": name,
        "price": price,
        "specs": specs
    })

# 🧾 Convert to DataFrame
df = pd.DataFrame(data)

print(df.head())

# 💾 Save file
df.to_csv("ev_scooters.csv", index=False)

# ❌ Close browser
driver.quit()