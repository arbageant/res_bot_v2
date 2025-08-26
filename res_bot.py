from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from random import randint
import datetime
import os
import time
import pandas as pd

def click_element_by_xpath(driver, xpath, time_delay=3):
    """
    Finds an element by XPath and clicks it after waiting for time_delay seconds.
    """
    selectElem = driver.find_element(By.XPATH, xpath)
    driver.execute_script("arguments[0].scrollIntoView(true);", selectElem)
    time.sleep(time_delay)
    selectElem.click()
    time.sleep(time_delay)

url = 'https://www.hotplate.com/butterandcrumble'

current_time = datetime.datetime.now()
current_time.strftime("%m/%d/%Y")

chromedriver_path = r"D:\abageant_dev2\res_bot_v2\chromedriver-win64\chromedriver.exe"
# ua = UserAgent()
# userAgent = ua.random
# print(userAgent)

options = Options()
# options.add_argument(f'user-agent={userAgent}')
options.add_experimental_option("detach", True)

service = Service(chromedriver_path)
driver = webdriver.Chrome(service=service, options=options)
time_delay = 3
camping_availability_dictionary={}
driver.get(url)

# # Find all button elements on the page
# buttons = driver.find_elements(By.TAG_NAME, "button")

# # Iterate through each button and print its XPath
# for index, button in enumerate(buttons):
#     # Construct a basic XPath based on tag name and index
#     # This is a simple example; for more complex cases,
#     # you might need to use attributes or parent-child relationships
#     xpath = f"//button[{index + 1}]" 
#     print(f"XPath for button {index + 1}: {xpath}")

# # Close the browser
# driver.quit()

# driver.implicitly_wait(5)
# driver.execute_script("window.scrollBy(0, 500);") # Scrolls down by 500 pixels
# time.sleep(time_delay)

# iframe_element = driver.find_element(By.TAG_NAME, "iframe")
# driver.switch_to.frame(iframe_element)

time.sleep(time_delay)

buttons = {}
buttons['preorder'] = '//*[@id="storefront-container"]/div/div[4]/div[2]/div[1]'
buttons['small_box'] = '//*[@id="sectionContainer_0"]/div/button[2]'
buttons['big_box'] = '//*[@id="sectionContainer_0"]/div/button[1]'
buttons['add_pastry'] = '//*[@id="Slot_VgFGKuS8ic"]/button'

time.sleep(time_delay)

click_element_by_xpath(driver, buttons['preorder'], time_delay)
click_element_by_xpath(driver, buttons['big_box'], time_delay)
click_element_by_xpath(driver, buttons['add_pastry'], time_delay)
