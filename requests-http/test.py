from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import Keys
# from selenium.webdriver.support.ui import WebDriverWait
from time import sleep


driver = webdriver.Chrome()

driver.get('https://www.google.com/')
# wait = WebDriverWait(driver, 10)
driver.find_element(by=By.TAG_NAME, value='textarea') .send_keys('Italian Food' + Keys.ENTER)  # noqa
sleep(10)
