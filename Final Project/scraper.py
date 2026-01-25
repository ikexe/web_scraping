import numpy as np
from scrapy.selector import Selector
from selenium import webdriver 
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
from tqdm import tqdm
import warnings
import json
warnings.filterwarnings("ignore")
chrome_options = Options()
chrome_options.add_argument("--window-size=1920,1080")
chrome_options.add_argument("--headless=new")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows Phone 10.0; Android 4.2.1; Microsoft; Lumia 640 XL LTE) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/42.0.2311.135 Mobile Safari/537.36 Edge/12.10166")
driver = webdriver.Chrome(options=chrome_options)
url = 'https://www.imdb.com/search/title/?groups=top_100&sort=user_rating,desc'
driver.get(url)
time.sleep(5)
load_more = '//*[@id="__next"]/main/div[2]/div[3]/section/section/div/section/section/div[2]/div/section/div[2]/div[2]/div[2]/div/span/button'
driver.execute_script("window.scrollBy(0, 9000);")
time.sleep(2)
driver.find_element(By.XPATH, load_more).click()
time.sleep(3)
driver.execute_script("window.scrollBy(0, -8800);")
time.sleep(2)

movies = []

# Locate all movie containers
movie_containers = driver.find_elements(By.CSS_SELECTOR, "#__next > main > div.ipc-page-content-container.ipc-page-content-container--center.sc-b8154748-0.fAXDUN > div.ipc-page-content-container.ipc-page-content-container--center > section > section > div > section > section > div:nth-child(2) > div > section > div.ipc-page-grid.ipc-page-grid--bias-left.ipc-page-grid__item.ipc-page-grid__item--span-2 > div.ipc-page-grid__item.ipc-page-grid__item--span-2 > ul > li")

for container in movie_containers:
    try:
        # Title
        title = container.find_element(By.CSS_SELECTOR, "h3.ipc-title__text").text.strip()
    except:
        title = None

    try:
        # Year
        year = container.find_element(By.CSS_SELECTOR, 'div > div > div > div.sc-fc35a1ef-0.hTMtRz > div.sc-b4f120f6-0.bQhtuJ > div.sc-b4f120f6-6.kprlzj.dli-title-metadata > span:nth-child(1)').text.strip()
    except:
        year = None

    try:
        # Summary
        summary = container.find_element(By.CSS_SELECTOR, "div.ipc-html-content-inner-div").text.strip()
    except:
        summary = None

    try:
        # Runtime
        runtime = container.find_element(By.CSS_SELECTOR, 'div > div > div > div.sc-fc35a1ef-0.hTMtRz > div.sc-b4f120f6-0.bQhtuJ > div.sc-b4f120f6-6.kprlzj.dli-title-metadata > span:nth-child(2)').text.strip()
    except:
        runtime = None

    try:
        # certification
        certification = container.find_element(By.CSS_SELECTOR, 'div > div > div > div.sc-fc35a1ef-0.hTMtRz > div.sc-b4f120f6-0.bQhtuJ > div.sc-b4f120f6-6.kprlzj.dli-title-metadata > span:nth-child(3)').text.strip()
    except:
        certification = None

    try:
        # Rating
        rating = container.find_element(By.CSS_SELECTOR, 'div > div > div > div.sc-fc35a1ef-0.hTMtRz > div.sc-b4f120f6-0.bQhtuJ > span > div > span > span.ipc-rating-star--rating').text.strip()
    except:
        rating = None

    try:
        # Poster image URL
        poster = container.find_element(By.CSS_SELECTOR, 'div > div > div > div.sc-fc35a1ef-0.hTMtRz > div.sc-d0224b4e-0.jfogmY.dli-poster-container > div > div.ipc-media.ipc-media--poster-27x40.ipc-image-media-ratio--poster-27x40.ipc-media--media-radius.ipc-media--base.ipc-media--poster-s.ipc-poster__poster-image.ipc-media__img > img').get_attribute("src")
    except:
        poster = None

    # Cast & Director, Genre text and Trailer URL
    director = []
    cast = []
    genre = []
    try:
        # Click to expand cast & director (on the i)
        container.find_element(By.CSS_SELECTOR, 'div > div > div > div.sc-fc35a1ef-0.hTMtRz > div.sc-fc35a1ef-2.ejpVMt.dli-post-element > button').click()
        time.sleep(1)
        genre_list = driver.find_element(By.CSS_SELECTOR, 'body > div.ipc-promptable-base.ipc-promptable-dialog.sc-6ef24fae-3.ezaawL.enter-done > div.ipc-promptable-base__panel.ipc-promptable-base__panel--baseAlt > div > div.ipc-promptable-base__auto-focus > div > div > div.sc-5b5e8697-1.epAXgE.baseAlt > div.sc-5b5e8697-2.eyorye > ul:nth-child(3)')
        director_list = driver.find_element(By.CSS_SELECTOR, 'body > div.ipc-promptable-base.ipc-promptable-dialog.sc-6ef24fae-3.ezaawL.enter-done > div.ipc-promptable-base__panel.ipc-promptable-base__panel--baseAlt > div > div.ipc-promptable-base__auto-focus > div > div > div.sc-5858bc53-3.eLqqbX > div:nth-child(1) > ul')
        cast_list = driver.find_element(By.CSS_SELECTOR, 'body > div.ipc-promptable-base.ipc-promptable-dialog.sc-6ef24fae-3.ezaawL.enter-done > div.ipc-promptable-base__panel.ipc-promptable-base__panel--baseAlt > div > div.ipc-promptable-base__auto-focus > div > div > div.sc-5858bc53-3.eLqqbX > div:nth-child(2) > ul')
        for genre_item in genre_list.find_elements(By.TAG_NAME, 'li'):
            genre.append(genre_item.text.strip())
        for director_item in director_list.find_elements(By.TAG_NAME, 'li'):
            director.append(director_item.text.strip())
        for cast_item in cast_list.find_elements(By.TAG_NAME, 'li'):
            cast.append(cast_item.text.strip())
        # Trailer URL
        trailer = driver.find_element(By.CSS_SELECTOR, 'body > div.ipc-promptable-base.ipc-promptable-dialog.sc-6ef24fae-3.ezaawL.enter-done > div.ipc-promptable-base__panel.ipc-promptable-base__panel--baseAlt > div > div.ipc-promptable-base__auto-focus > div > div > div.sc-6ef24fae-1.iGbvQa > a').get_attribute("href")
        #To close the pop-up
        driver.find_element(By.XPATH, '/html/body/div[4]/div[2]/div/div[1]/button').click()
        time.sleep(1)
    except:
        director = ""
        cast = ""
        genre = None
        trailer = None

    driver.execute_script("window.scrollBy(0, 180);")
    time.sleep(0.5)

    movies.append({
        "title": title,
        "year": year,
        "genre": genre,
        "summary": summary,
        "runtime": runtime,
        "certification": certification,
        "rating": rating,
        "poster_url": poster,
        "trailer_url": trailer,
        "director": director,
        "cast": cast
    })

driver.quit()
with open(r'C:\Users\Ishan\Ishan_25b1074\web_scraping\Final Project\movies.json', "w", encoding="utf-8") as f:
    json.dump(movies, f, ensure_ascii=False, indent=4)

print("Data saved to movies.json")
