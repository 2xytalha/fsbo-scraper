import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import time

options = uc.ChromeOptions()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.binary_location = "/var/lib/flatpak/app/com.google.Chrome/x86_64/stable/active/files/extra/chrome"

driver = uc.Chrome(options=options)
try:
    print("Navigating...")
    driver.get("https://www.sahibinden.com/ilan/emlak-konut-satilik-ornek-ilan-1153723707/detay")
    time.sleep(5)
    print("Saving HTML...")
    with open("sahibinden_detail.html", "w") as f:
        f.write(driver.page_source)
    print("Done")
except Exception as e:
    print("Error:", e)
finally:
    driver.quit()
