<<<<<<< HEAD
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow requests from anywhere (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later replace "*" with your Vercel URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ViralScore data endpoint
@app.get("/api/viral_scores")
def get_viral_scores():
    return [
        {"video_id": "vid001", "title": "Funny Cat Video", "score": 120, "likes": 50, "shares": 20, "comments": 10},
        {"video_id": "vid002", "title": "Epic Fail Compilation", "score": 110, "likes": 80, "shares": 30, "comments": 15},
        {"video_id": "vid003", "title": "Top 10 Hacks", "score": 95, "likes": 40, "shares": 25, "comments": 5},
        {"video_id": "vid004", "title": "Travel Vlog", "score": 88, "likes": 70, "shares": 40, "comments": 20},
        {"video_id": "vid005", "title": "Cooking Tutorial", "score": 76, "likes": 60, "shares": 15, "comments": 8}
=======
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow requests from anywhere (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later replace "*" with your Vercel URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ViralScore data endpoint
@app.get("/api/viral_scores")
def get_viral_scores():
    return [
        {"video_id": "vid001", "title": "Funny Cat Video", "score": 120, "likes": 50, "shares": 20, "comments": 10},
        {"video_id": "vid002", "title": "Epic Fail Compilation", "score": 110, "likes": 80, "shares": 30, "comments": 15},
        {"video_id": "vid003", "title": "Top 10 Hacks", "score": 95, "likes": 40, "shares": 25, "comments": 5},
        {"video_id": "vid004", "title": "Travel Vlog", "score": 88, "likes": 70, "shares": 40, "comments": 20},
        {"video_id": "vid005", "title": "Cooking Tutorial", "score": 76, "likes": 60, "shares": 15, "comments": 8}
>>>>>>> da464c6 (Add FastAPI backend)
    ]