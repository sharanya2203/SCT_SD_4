from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import csv
import time

# Ask the user for the product to search
search_item = input("Enter product to search on Flipkart: ")

# Setup Chrome browser
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")  # Opens browser in full screen
options.add_argument("--disable-notifications")  # Avoid popup notifications

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Open Flipkart and search
driver.get("https://www.flipkart.com/")
time.sleep(2)

# Close login popup if it appears
try:
    close_btn = driver.find_element(By.XPATH, "//button[contains(text(),'✕')]")
    close_btn.click()
except:
    pass

# Find search box and search for the item
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys(search_item)
search_box.submit()
time.sleep(3)

# Prepare CSV file
filename = f"{search_item}_flipkart.csv"
file = open(filename, "w", newline="", encoding="utf-8")
writer = csv.writer(file)
writer.writerow(["Product Name", "Price (₹)", "Rating"])

# Scroll and extract products from multiple pages
page = 1
while page <= 3:  # scrape first 3 pages
    print(f"Scraping page {page}...")
    time.sleep(3)

    # Collect products, prices, and ratings
    products = driver.find_elements(By.CLASS_NAME, "_4rR01T")
    prices = driver.find_elements(By.CLASS_NAME, "_30jeq3")
    ratings = driver.find_elements(By.CLASS_NAME, "_3LWZlK")

    # Store data in CSV
    for i in range(len(products)):
        name = products[i].text
        price = prices[i].text if i < len(prices) else "N/A"
        rating = ratings[i].text if i < len(ratings) else "No rating"
        writer.writerow([name, price, rating])

    # Go to the next page
    try:
        next_button = driver.find_element(By.XPATH, "//span[text()='Next']")
        next_button.click()
        page += 1
    except:
        print("No more pages available.")
        break

print(f"✅ Data saved successfully in {filename}")
file.close()
driver.quit()
