import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import selenium.webdriver.common.by as By

class YoutubeCrawler:
    def __init__(self):
        self.options = Options()
        self.options.binary_location = "/Applications/Arc.app/Contents/MacOS/Arc"
        self.options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=self.options
        )
    
    def load_video(self, url):
        self.driver.get(url)
        time.sleep(5)  # delay
        
        # Scroll to load comments
        last_height = 0
        while True:
            self.driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")
            time.sleep(3)  #loading
            new_height = self.driver.execute_script("return document.documentElement.scrollHeight;")
            # Break if no new content is loaded
            if new_height == last_height:
                break
            last_height = new_height
        return self.driver.page_source