from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import hashlib

app = FastAPI()
users = {}

@app.get("/", response_class=HTMLResponse)
def home():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

@app.post("/api/register")
def api_register(data: dict):
    username = data.get("username")
    password = data.get("password")
    if not username or not password:
        return {"success": False, "message": "Username and password required"}
    if username in users:
        return {"success": False, "message": "Username already exist"}
    hashed = hash_password(password)
    users[username] = hashed
    return {"success": True, "message": "Account created!"}

@app.post("/api/login")
def api_login(data: dict):
    username = data.get("username")
    password = data.get("password")
    if not username or not password:
        return {"success": False, "message": "Username and password required"}
    if username not in users:
        return {"success": False, "message": "User not found!"}
    hashed = hash_password(password)
    if users[username] != hashed:
        return {"success": False, "message": "Wrong password!"}
    return {"success": True, "message": "Login ok!"}
# --- V21 FEED ---
videos = [
    {"id": 1, "username": "ronald", "title": "Bafoussam Dance 🔥", "video_url": "https://www.w3schools.com/html/mov_bbb.mp4", "likes": 12, "comments": ["Nice! 🔥", "Wooo!"]},
    {"id": 2, "username": "afrotok", "title": "Afrobeats Challenge 💃", "video_url": "https://www.w3schools.com/html/movie.mp4", "likes": 45, "comments": ["Love this!"]},
    {"id": 3, "username": "cameroon_star", "title": "Douala Vibes 🇨🇲", "video_url": "https://www.w3schools.com/html/mov_bbb.mp4", "likes": 89, "comments": []},
]

@app.get("/api/videos")
def get_videos():
    return videos

@app.post("/api/like")
def like_video(data: dict):
    vid_id = data.get("id")
    for v in videos:
        if v["id"] == vid_id:
            v["likes"] += 1
            return {"success": True, "likes": v["likes"]}
    return {"success": False}
@app.post("/api/upload")
def upload_video(data: dict):
    new_id = len(videos) + 1
    new_video = {
        "id": new_id,
        "username": data.get("username", "ronald"),
        "title": data.get("title", "My Video"),
        "video_url": data.get("video_url"),
        "likes": 0,
        "comments": []
    }
    videos.insert(0, new_video)
    return {"success": True, "message": "Video posted!"}