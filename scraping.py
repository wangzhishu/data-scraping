'''
import time
import pandas as pd
from selenium import webdriver
from bs4 import BeautifulSoup


driver = webdriver.Chrome()

url = "https://www.tokopedia.com/search?st=product&q=kaos%20kaki%20lucu"
driver.get(url)

time.sleep(3)

# scroll biar load banyak data
for i in range(5):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

soup = BeautifulSoup(driver.page_source, "html.parser")

data = []

items = soup.find_all('div', class_='y-oybT3IAd310DVdH3OwVg==')[:20]

for item in items:
    try:
        nama = item.find('span', class_='+tnoqZhn89+NHUA43BpiJg==')
        harga = item.find('div', class_='urMOIDHH7I0Iy1Dv2oFaNw==')
        terjual = item.find('span', class_='u6SfjDD2WiBlNW7zHmzRhQ==')

        data.append({
            "Nama Produk": nama.text if nama else None,
            "Harga": harga.text if harga else None,
            "Terjual": terjual.text if terjual else None
        })

    except:
        continue

driver.quit()

df = pd.DataFrame(data)
df.to_csv("tokopedia_data.csv", index=False)

print("Data telah disimpan!")
'''

import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

url = "https://www.lazada.co.id/tag/kaos-kaki-lucu/?spm=a2o4j.searchlist.search.d_go.522b7d77bD7o7x&q=kaos%20kaki%20lucu&catalog_redirect_tag=true"
driver.get(url)

time.sleep(5)

# scroll
for i in range(5):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

data = []

items = driver.find_elements(By.CSS_SELECTOR, ".buTCk")

for item in items[:20]:
    try:
        nama = item.find_element(By.CSS_SELECTOR, ".RfADt").text
        harga = item.find_element(By.CSS_SELECTOR, ".aBrP0").text
        terjual = item.find_element(By.CSS_SELECTOR, "._1cEkb").text

        data.append({
            "Nama Produk": nama,
            "Harga": harga,
            "Terjual": terjual
        })
    except:
        continue

driver.quit()

df = pd.DataFrame(data)
df.to_csv("lazada_data.csv", index=False)

print("Jumlah data:", len(data))
print("Data berhasil disimpan!")

