import time
import requests
from newspaper import Article, Config
from duckduckgo_search import DDGS

def get_real_news_image(query: str, article_url: str = None):
    # Strategy 1: Source Extraction
    if article_url:
        try:
            config = Config()
            config.browser_user_agent = 'Mozilla/5.0'
            article = Article(article_url, config=config)
            article.download()
            article.parse()
            if article.top_image: return article.top_image
        except: pass

    # Strategy 2: Tactical Search with 2.5s Delay
    strategies = [f"{query} portrait", f"{query} news photo"]
    for q in strategies:
        try:
            time.sleep(2.5) 
            with DDGS() as ddgs:
                results = ddgs.images(q, max_results=3)
                for r in results:
                    if is_live(r['image']): return r['image']
        except: continue
    return "https://images.unsplash.com/photo-1495020689067-958852a7765e?auto=format"

def is_live(url):
    try:
        r = requests.head(url, timeout=2, allow_redirects=True)
        return r.status_code == 200 and 'image' in r.headers.get('Content-Type', '').lower()
    except: return False

def fetch_article_text(url):
    try:
        article = Article(url)
        article.download()
        article.parse()
        return {"title": article.title, "text": article.text}
    except: return None