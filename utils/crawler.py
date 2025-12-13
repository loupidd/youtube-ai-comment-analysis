import time
import getpass
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


class YoutubeCrawler:
    def __init__(self):
        self.options = Options()

        username = getpass.getuser()
        self.options.add_argument(
            f"--user-data-dir=/Users/{username}/selenium-chrome-profile"
        )

        self.options.add_argument("--start-maximized")
        self.options.add_argument("--disable-notifications")
        self.options.add_argument("--disable-infobars")

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=self.options
        )

        self.wait = WebDriverWait(self.driver, 20)

    def load_video(self, url):
        self.driver.get(url)

        # Wait for page body
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        time.sleep(2)

        # Scroll to trigger comments section
        self.driver.execute_script("window.scrollTo(0, 600);")
        time.sleep(3)

        # Wait until comments container exists
        try:
            self.wait.until(
                EC.presence_of_element_located(
                    (By.TAG_NAME, "ytd-comment-thread-renderer")
                )
            )
        except:
            print("Comments not detected yet, continuing scroll...")

        # Scroll to load more comments
        last_height = 0
        for _ in range(10):
            self.driver.execute_script(
                "window.scrollTo(0, document.documentElement.scrollHeight);"
            )
            time.sleep(2)

            new_height = self.driver.execute_script(
                "return document.documentElement.scrollHeight;"
            )

            if new_height == last_height:
                break
            last_height = new_height

        return self.driver.page_source
