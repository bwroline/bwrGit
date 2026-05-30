
from selenium import webdriver

bwrdriveropt = webdriver.ChromeOptions()
bwrdriveropt.add_argument("--headless=new")
bwrdrver = webdriver.Chrome(options=bwrdriveropt)


