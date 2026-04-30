import undetected_chromedriver as uc
from selenium.webdriver.common.by import By

options = uc.ChromeOptions()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
driver = uc.Chrome(options=options)
try:
    driver.get("https://www.sahibinden.com/kategori/emlak")
    import time; time.sleep(5)
    html = driver.page_source
    if "searchResultsItem" in html:
        print("FOUND searchResultsItem")
    else:
        print("NOT FOUND searchResultsItem")
    with open("sahibinden_source.html", "w") as f:
        f.write(html)
except Exception as e:
    print(e)
finally:
    driver.quit()
