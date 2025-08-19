import time
import undetected_chromedriver as uc
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
from pystyle import Colorate, Center
from pystyle import Colors, System
import sys

logo = r""""
┌┬┐┌┬┐  ┌─┐┬ ┬┌┬┐┌─┐   ┌─┐┌─┐┬─┐┌─┐┬  ┬  
 │  │   ├─┤│ │ │ │ │───└─┐│  ├┬┘│ ││  │  
 ┴  ┴   ┴ ┴└─┘ ┴ └─┘   └─┘└─┘┴└─└─┘┴─┘┴─┘
"""

logo = print(Colorate.Vertical(Colors.red_to_purple, Center.XCenter(logo)))

print(Colorate.Horizontal(Colors.red_to_purple, Center.XCenter("TikTok Auto Scroll Made By Lucas")))
print(Colorate.Horizontal(Colors.red_to_purple, Center.XCenter("Chrome Will Be Opened Please Wait")))
print(Colorate.Horizontal(Colors.red_to_purple, Center.XCenter("GitHub = bptzd")))
print(Colorate.Horizontal(Colors.red_to_purple, Center.XCenter("Free TikTok Bots In My Discord Server")))
print(Colorate.Horizontal(Colors.red_to_purple, Center.XCenter("NOTE: Sometimes When You Login Youll Get A Captcha If You Do Restart Program And Dont Login (if you get a captcha just restart the program and dont login and try login the next day or so)")))
print(Colorate.Horizontal(Colors.red_to_purple, Center.XCenter("Dm Me If You Want Discord Server Invite Link (Dm On Discord (@bpztd))")))
choice = input(Colorate.Horizontal(Colors.yellow_to_red, Center.XCenter("Want To Login To TikTok y|n:  "))).strip().lower()

def login(driver):
    ChromeOptions = uc.ChromeOptions()
    ChromeOptions.add_argument("--start-maximized")
    driver.get("https://www.tiktok.com/login/phone-or-email/email")
    time.sleep(5)
    user_input = input(Colorate.Horizontal(Colors.yellow_to_red, Center.XCenter ("Enter your TikTok email|Username Here: ")))
    xpath = '//*[@id="loginContainer"]/div[1]/form/div[1]/input'
    element = driver.find_element(By.XPATH, xpath)
    element.send_keys(user_input)
    print(Colorate.Horizontal(Colors.yellow_to_red, Center.XCenter("Username Or Email Entered Successfully")))
    time.sleep(3)
    user_input2 = input(Colorate.Horizontal(Colors.yellow_to_red, Center.XCenter ("Enter your TikTok Password Here: ")))
    xpath = '//*[@id="loginContainer"]/div[1]/form/div[2]/div/input'
    element = driver.find_element(By.XPATH, xpath)
    element.send_keys(user_input2)
    print(Colorate.Horizontal(Colors.yellow_to_red, Center.XCenter("Password Entered Successfully")))
    time.sleep(5)
    driver.find_element(By.XPATH, '//*[@id="loginContainer"]/div[1]/form/button').click()
    time.sleep(25)
    for _ in range(10000000000):
        driver.find_element(By.XPATH, '//*[@id="main-content-homepage_hot"]/aside/div/div[2]/button').click()
        time.sleep(10.5)
    breakpoint
    driver.quit()
    print(Colorate.Horizontal(Colors.yellow_to_red, Center.XCenter("TikTok Auto Scrolling Finished")))

def no_login(driver):
    ChromeOptions = uc.ChromeOptions()
    ChromeOptions.add_argument("--start-maximized")
    driver.get("https://www.tiktok.com/")
    time.sleep(5)
    foryou_xpath = '//*[@id="app"]/div[2]/div/div/div[3]/div[1]/h2[1]/div/a/button'
    scroll_button_xpath = '//*[@id="main-content-homepage_hot"]/aside/div/div[2]/button'
    popup_xpath = '//*[@id="loginContainer"]/div[1]/div/div[3]/div/button[1]'
    try:
        driver.find_element(By.XPATH, foryou_xpath).click()
    except Exception as e:
        print("For You Page button not found or not clickable:", e)
    time.sleep(5)
    for _ in range(10000000000):
        try:
            popup = WebDriverWait(driver, 0.5).until(
                EC.element_to_be_clickable((By.XPATH, popup_xpath))
            )
            popup.click()
        except Exception:
            pass 
        try:
            driver.find_element(By.XPATH, scroll_button_xpath).click()
        except Exception as e:
            print("Scroll button not found or not clickable:", e)
        time.sleep(10)

if __name__ == "__main__":
    driver = uc.Chrome()
    if choice == "y":
        login(driver)
    else:
        no_login(driver)