import os
import re
import sys
import time
from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import SessionNotCreatedException
from selenium.webdriver.common.by import By

def find_chrome_binary():
    candidates = [
        os.path.expandvars(r"%ProgramFiles%\Google\Chrome Beta\Application\chrome.exe"),
        os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
        os.path.expandvars(r"%ProgramFiles(x86)%\Google\Chrome Beta\Application\chrome.exe"),
        os.path.expandvars(r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"),
        os.path.expanduser(r"~\AppData\Local\Google\Chrome Beta\Application\chrome.exe"),
        os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    return ""


def find_user_data_dir():
    candidates = [
        os.path.expanduser(r"~\AppData\Local\Google\Chrome Beta\User Data"),
        os.path.expanduser(r"~\AppData\Local\Google\Chrome\User Data"),
    ]
    for path in candidates:
        if os.path.isdir(path):
            return path
    return ""


def list_chrome_profiles(user_data_root):
    profiles = []
    for name in os.listdir(user_data_root):
        if name in ("Guest Profile", "System Profile", "System"):
            continue
        pref = os.path.join(user_data_root, name, "Preferences")
        if os.path.isfile(pref):
            profiles.append(name)

    def sort_key(n):
        if n == "Default":
            return (0, -1)
        m = re.fullmatch(r"Profile (\d+)", n)
        return (1, int(m.group(1)) if m else -1)

    return sorted(profiles, key=sort_key)


detected_binary = find_chrome_binary()
detected_profile = find_user_data_dir()

print("\033[1;36;40m === YouTube Auto Upload Bot ===\033[0m")

binary_location = input(
    "\033[1;33;40m Enter the path to chrome.exe" + (f" [detected: {detected_binary}]" if detected_binary else "") + ": "
).strip() or detected_binary

if not binary_location:
    print("\033[1;31;40m Could not find chrome.exe. Enter its full path when prompted.")
    sys.exit(1)

profile_arg = None
if detected_profile:
    profiles = list_chrome_profiles(detected_profile)
    print("\033[1;32;40m Chrome profiles found:")
    for i, p in enumerate(profiles, 1):
        print(f"\033[1;33;40m   [{i}] {p}")
    print("\033[1;36;40m   [n] Create a NEW empty profile for the bot (recommended - never conflicts with your open Chrome)")
    choice = input("\033[1;33;40m Choose a profile number (Enter = default, n = new): ").strip().lower()
    if choice == "n":
        user_data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bot_profile")
        print(f"\033[1;32;40m Using new bot profile: {user_data_dir}")
        print("\033[1;32;40m The first time it opens, log into YouTube once inside that browser - the session is then saved.\033[0m")
    elif choice.isdigit() and 0 < int(choice) <= len(profiles):
        profile_arg = profiles[int(choice) - 1]
        user_data_dir = detected_profile
        print(f"\033[1;32;40m Using Chrome profile: {profile_arg}\033[0m")
    else:
        profile_arg = profiles[0]
        user_data_dir = detected_profile
        print(f"\033[1;32;40m Using default Chrome profile: {profile_arg}\033[0m")
else:
    user_data_dir = input("\033[1;33;40m Enter your Chrome user-data-dir folder: ").strip()


options = webdriver.ChromeOptions()
options.add_experimental_option('excludeSwitches', ['enable-logging'])
options.add_argument("--log-level=3")
options.add_argument(f"user-data-dir={user_data_dir}")
if profile_arg:
    options.add_argument(f"--profile-directory={profile_arg}")
options.binary_location = binary_location
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--no-first-run")
options.add_argument("--no-default-browser-check")


def make_options(profile_dir, profile_arg, binary):
    fresh = webdriver.ChromeOptions()
    fresh.add_experimental_option('excludeSwitches', ['enable-logging'])
    fresh.add_argument("--log-level=3")
    fresh.add_argument(f"user-data-dir={profile_dir}")
    if profile_arg:
        fresh.add_argument(f"--profile-directory={profile_arg}")
    fresh.binary_location = binary
    fresh.add_argument("--no-sandbox")
    fresh.add_argument("--disable-dev-shm-usage")
    fresh.add_argument("--no-first-run")
    fresh.add_argument("--no-default-browser-check")
    fresh.add_argument("--remote-debugging-port=0")
    return fresh


def is_chrome_running():
    return os.system('tasklist /FI "IMAGENAME eq chrome.exe" | findstr /i chrome.exe >nul 2>&1') == 0


def close_chrome():
    print("\033[1;33;40m Closing Chrome so the bot can start its own session...\033[0m")
    if not is_chrome_running():
        print("\033[1;32;40m Chrome closed (nothing was running).\033[0m")
        return
    os.system("taskkill /F /IM chrome.exe 2>&1")
    for _ in range(40):
        time.sleep(0.5)
        if not is_chrome_running():
            print("\033[1;32;40m Chrome closed.\033[0m")
            return
    print("\033[1;31;40m Warning: Chrome is still running (it may need Administrator to be closed). Trying anyway...\033[0m")


def wait_for_upload(bot):
    print("\033[1;33;40m Opening YouTube Studio...")
    for _ in range(10):
        time.sleep(3)
        try:
            if bot.find_element(By.XPATH, '//*[@id="upload-icon"]'):
                return
        except NoSuchElementException:
            pass
        if "accounts.google.com" in bot.current_url or "signin" in bot.current_url.lower():
            input("\033[1;31;40m You are not signed in. Log into YouTube in the opened browser window, then press Enter here to continue...\033[0m")
    try:
        bot.find_element(By.XPATH, '//*[@id="upload-icon"]')
    except NoSuchElementException:
        print("\033[1;31;40m Could not reach YouTube Studio (not signed in). Close this window and run the bot again after signing in.\033[0m")
        sys.exit(1)


def launch_chrome():
    close_chrome()
    try:
        return webdriver.Chrome(options=options)
    except SessionNotCreatedException:
        print("\033[1;31;40m Chrome could not start with the selected profile. Trying an isolated fresh profile instead...\033[0m")
        fresh_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bot_profile")
        try:
            bot = webdriver.Chrome(options=make_options(fresh_dir, None, binary_location))
            print(f"\033[1;32;40m Using fresh bot profile: {fresh_dir}. If asked, log into YouTube once.\033[0m")
            return bot
        except SessionNotCreatedException:
            print("\033[1;31;40m Chrome still could not start. Run 'start.bat' as Administrator (it asks automatically), close all Chrome windows in Task Manager, then try again.\033[0m")
            sys.exit(1)


def normalize_videos():
    video_exts = {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v"}
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "videos")
    if not os.path.isdir(folder):
        os.makedirs(folder)
    files = sorted(
        f for f in os.listdir(folder)
        if os.path.isfile(os.path.join(folder, f))
        and os.path.splitext(f)[1].lower() in video_exts
    )

    used = set()
    for f in files:
        m = re.match(r"vid(\d+)\.mp4$", f, re.IGNORECASE)
        if m:
            used.add(int(m.group(1)))

    def next_free():
        n = 1
        while n in used:
            n += 1
        return n

    renamed = []
    for f in files:
        if re.match(r"vid\d+\.mp4$", f, re.IGNORECASE):
            continue
        slot = next_free()
        used.add(slot)
        src = os.path.join(folder, f)
        target = os.path.join(folder, "vid{}.mp4".format(slot))
        os.rename(src, target)
        renamed.append("{} -> vid{}.mp4".format(f, slot))
    return renamed


renamed = normalize_videos()
if renamed:
    print("\033[1;32;40m Normalized video names in the 'videos' folder:")
    for r in renamed:
        print("   " + r)

print("\033[1;31;40m IMPORTANT: Put one or more videos in the *videos* folder in the bot directory. The bot automatically names them vid1.mp4, vid2.mp4, vid3.mp4 etc..")
time.sleep(6)
answer = input("\033[1;32;40m Press 1 if you want to spam the same video or Press 2 if you want to upload multiple videos: ")

if int(answer) == 1:
    nameofvid = input("\033[1;33;40m Put the name of the video you want to upload (Ex: vid.mp4 or myshort.mp4 etc..) ---> ")
    howmany = input("\033[1;33;40m How many times you want to upload this video ---> ")
    base_title = input("\033[1;33;40m Enter the base title for the video (default is 'Life Changing Hindi Motivational speech Part'): ") or "Life Changing Hindi Motivational speech Part"
    start_part = input("\033[1;33;40m Enter the starting part number for the title (default is 1): ") or "1"
    delay_minutes = float(input("\033[1;33;40m Delay between uploads in minutes (0 = no delay, e.g. 10 = wait 10 min after each upload): ") or "0")

    for i in range(int(start_part), int(start_part) + int(howmany)):
        bot = launch_chrome()

        bot.get("https://studio.youtube.com")
        wait_for_upload(bot)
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

        if i < int(start_part) + int(howmany) - 1 and delay_minutes > 0:
            print(f"\033[1;36;40m Waiting {delay_minutes} minutes before the next upload...")
            time.sleep(delay_minutes * 60)

elif int(answer) == 2:
    howmany = input("\033[1;33;40m How many videos you want to upload? ---> ")
    start_from_video = input("\033[1;33;40m Enter the number to start from (controls the file vidN.mp4 AND the title part number, default is 1): ") or "1"
    default_title = input("\033[1;33;40m Enter the default title for the videos (default is 'Life Changing Hindi Motivational speech Part'): ") or "Life Changing Hindi Motivational speech Part"
    delay_minutes = float(input("\033[1;33;40m Delay between uploads in minutes (0 = no delay, e.g. 10 = wait 10 min after each upload): ") or "0")
    print("\033[1;31;40m IMPORTANT: The bot uploads videos/vid1.mp4, vid2.mp4, vid3.mp4 ... etc in order.")
    dir_path = '.\\videos'
    count = 0

    for i in range(int(start_from_video), int(start_from_video) + int(howmany)):
        bot = launch_chrome()

        bot.get("https://studio.youtube.com")
        wait_for_upload(bot)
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

        if i < int(start_from_video) + int(howmany) - 1 and delay_minutes > 0:
            print(f"\033[1;36;40m Waiting {delay_minutes} minutes before the next upload...")
            time.sleep(delay_minutes * 60)
