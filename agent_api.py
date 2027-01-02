from pathlib import Path
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
NOTES_DIR = Path.home() / "my-ai-agent" / "notes"

class SearchReq(BaseModel):
    query: str

@app.post("/search-notes")
def search_notes(req: SearchReq):
    q = req.query.lower()
    hits = []
    if NOTES_DIR.exists():
        for p in NOTES_DIR.rglob("*.md"):
            text = p.read_text(errors="ignore")
            if q in text.lower():
                hits.append({"file": str(p.name), "snippet": text[:300]})
    return {"matches": hits[:5]}
