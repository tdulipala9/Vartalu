from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
# Ensure get_real_news_image is imported from your updated scout.py
from scout import fetch_article_text, get_real_news_image 
from summarizer import get_smart_summary, get_deep_explanation 

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True, 
    allow_methods=["*"],
    allow_headers=["*"],
)

class URLRequest(BaseModel):
    url: str

class ExplainRequest(BaseModel):
    term: str
    context: str

@app.post("/simplify")
async def simplify_api(req: URLRequest):
    print(f"🔥 Vartalu Request: {req.url}")
    
    # 1. Scrape
    article_data = fetch_article_text(req.url)
    if not article_data or not article_data.get('text'):
        # Return a 200 with an error message instead of a 400 to keep the UI alive
        return {"error": "Scraper blocked. Try a different source."}
    
    try:
        # 2. Brain
        enriched_data = get_smart_summary(article_data['text'])
        
        # 3. Visuals - Safety check to ensure 'entities' is a list
        entities = enriched_data.get('entities', [])
        if isinstance(entities, list):
            for ent in entities:
                query = ent.get('visual_query', ent.get('name', 'news'))
                ent['image_url'] = get_real_news_image(query, article_url=req.url)
            
        return enriched_data
    except Exception as e:
        print(f"❌ AI ERROR: {str(e)}")
        return {"error": "Intelligence engine timeout. Please retry."}
@app.post("/explain")
async def explain_api(req: ExplainRequest):
    print(f"Rabbit Hole: {req.term}")
    try:
        detail = get_deep_explanation(req.term, req.context)
        # Also fetch a deep-dive image for the sidebar
        detail['image_url'] = get_real_news_image(detail.get('visual_query', req.term))
        return detail
    except Exception as e:
        return {"name": req.term, "context": "Error loading detail."}

@app.get("/")
async def health():
    return {"status": "Vartalu Engine Online"}