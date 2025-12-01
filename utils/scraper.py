from base64 import BeautifulSoup

class YouTubeScraper:
    def extract_comments(self, html):
        soup = BeautifulSoup(html, 'html.parser')
        comment_threads = soup.find_all('ytd-comment-thread-renderer')
        comments = []

        for thread in comment_threads:
            try:
                comment = thread.find('ytd-comment-renderer', id='content-text').text.strip()
            except:
                comment = None

            try:
                author = thread.find('a', id='author-text').text.strip()
            except:
                author = None
            
            comments.append({
                "author": author,
                "comment": comment
            })  
        return comments