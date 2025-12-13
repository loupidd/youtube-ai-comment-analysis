from selenium.webdriver.common.by import By
import time

class YouTubeScraper:
    def __init__(self, driver):
        self.driver = driver

    def extract_comments(self, limit=300):
        comments_data = []

        # give YouTube time to fully render comments
        time.sleep(3)

        comment_elements = self.driver.find_elements(
            By.CSS_SELECTOR,
            "ytd-comment-thread-renderer"
        )

        for comment in comment_elements[:limit]:
            try:
                author = comment.find_element(
                    By.CSS_SELECTOR,
                    "#author-text span"
                ).text.strip()
            except:
                author = None

            try:
                text = comment.find_element(
                    By.CSS_SELECTOR,
                    "#content-text"
                ).text.strip()
            except:
                text = None

            try:
                likes = comment.find_element(
                    By.CSS_SELECTOR,
                    "#vote-count-middle"
                ).text.strip()
            except:
                likes = "0"

            if text:
                comments_data.append({
                    "author": author,
                    "comment": text,
                    "likes": likes
                })

        return comments_data
