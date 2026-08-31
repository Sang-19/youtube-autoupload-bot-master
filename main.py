import time
import os
from selenium import webdriver
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.add_experimental_option('excludeSwitches', ['enable-logging'])
options.add_argument("--log-level=3")
options.add_argument("user-data-dir=C:\\Users\\Sangbed\\AppData\\Local\\Google\\Chrome Beta\\User Data\\")
options.binary_location = "C:\\Program Files\\Google\\Chrome Beta\\Application\\chrome.exe"

print("\033[1;31;40m IMPORTANT: Put one or more videos in the *videos* folder in the bot directory. Please make sure to name the video files like this --> Ex: vid1.mp4 vid2.mp4 vid3.mp4 etc..")
time.sleep(6)
answer = input("\033[1;32;40m Press 1 if you want to spam the same video or Press 2 if you want to upload multiple videos: ")

if int(answer) == 1:
    nameofvid = input("\033[1;33;40m Put the name of the video you want to upload (Ex: vid.mp4 or myshort.mp4 etc..) ---> ")
    howmany = input("\033[1;33;40m How many times you want to upload this video ---> ")
    base_title = input("\033[1;33;40m Enter the base title for the video (default is 'Life Changing Hindi Motivational speech Part'): ") or "Life Changing Hindi Motivational speech Part"
    start_part = input("\033[1;33;40m Enter the starting part number (default is 1): ") or "1"
    start_from_video = input("\033[1;33;40m Enter the number of the video to start from (default is 1): ") or "1"

    for i in range(int(start_part), int(start_part) + int(howmany)):
        bot = webdriver.Chrome(options=options)

        bot.get("https://studio.youtube.com")
        time.sleep(3)
        upload_button = bot.find_element(By.XPATH, '//*[@id="upload-icon"]')
        upload_button.click()
        time.sleep(1)

        file_input = bot.find_element(By.XPATH, '//*[@id="content"]/input')
        simp_path = 'videos/{}'.format(str(nameofvid))
        abs_path = os.path.abspath(simp_path)
        file_input.send_keys(abs_path)

        time.sleep(7)

        # Set the title
        title_input = bot.find_element(By.XPATH, '//*[@id="textbox"]')
        title_input.send_keys(f"{base_title} {i}")

        time.sleep(2)  # Add a delay before clicking the "Next" button to ensure the page loads completely

        next_button = bot.find_element(By.XPATH, '//*[@id="next-button"]')
        for i in range(3):
            next_button.click()
            time.sleep(1)

        time.sleep(2)  # Add a delay before clicking the "Done" button to ensure the page loads completely

        done_button = bot.find_element(By.XPATH, '//*[@id="done-button"]')
        done_button.click()
        time.sleep(5)
        bot.quit()

elif int(answer) == 2:
    howmany = input("\033[1;33;40m How many videos you want to upload? ---> ")
    start_part = input("\033[1;33;40m Enter the starting part number (default is 1): ") or "1"
    start_from_video = input("\033[1;33;40m Enter the number of the video to start from (default is 1): ") or "1"
    default_title = input("\033[1;33;40m Enter the default title for the videos (default is 'Life Changing Hindi Motivational speech Part'): ") or "Life Changing Hindi Motivational speech Part"
    print("\033[1;31;40m IMPORTANT: Please make sure the name of the videos are like this: vid1.mp4, vid2.mp4, vid3.mp4 ...  etc")
    dir_path = '.\\videos'
    count = 0

    for i in range(int(start_from_video), int(start_from_video) + int(howmany)):
        bot = webdriver.Chrome(options=options)

        bot.get("https://studio.youtube.com")
        time.sleep(3)
        upload_button = bot.find_element(By.XPATH, '//*[@id="upload-icon"]')
        upload_button.click()
        time.sleep(1)

        file_input = bot.find_element(By.XPATH, '//*[@id="content"]/input')
        simp_path = 'videos/vid{}.mp4'.format(str(i))
        abs_path = os.path.abspath(simp_path)

        file_input.send_keys(abs_path)

        time.sleep(7)

        # Set the title
        title_input = bot.find_element(By.XPATH, '//*[@id="textbox"]')
        title_input.send_keys(f"{default_title} {i}")

        time.sleep(2)  # Add a delay before clicking the "Next" button to ensure the page loads completely

        next_button = bot.find_element(By.XPATH, '//*[@id="next-button"]')
        for i in range(3):
            next_button.click()
            time.sleep(1)

        time.sleep(2)  # Add a delay before clicking the "Done" button to ensure the page loads completely

        done_button = bot.find_element(By.XPATH, '//*[@id="done-button"]')
        done_button.click()
        time.sleep(5)
        bot.quit()
