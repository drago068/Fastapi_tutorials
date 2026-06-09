from fastapi import FastAPI,HTTPException
from schema import postcreate,postresponse
app = FastAPI()

text_post={
  1: {"title": "Morning vibes", "caption": "Starting the day with positivity 🌅"},
  2: {"title": "Code life", "caption": "Debugging today, succeeding tomorrow 💻"},
  3: {"title": "Chill evening", "caption": "Relaxing after a long day 😌"},
  4: {"title": "Fitness grind", "caption": "No pain, no gain 💪"},
  5: {"title": "Foodie mood", "caption": "Good food = good mood 🍔"},
  6: {"title": "Study time", "caption": "Focus now, shine later 📚"},
  7: {"title": "Weekend fun", "caption": "Enjoying every moment 🎉"},
  8: {"title": "Travel diaries", "caption": "Exploring new places ✈️"},
  9: {"title": "Night thoughts", "caption": "Thinking under the stars 🌙"},
  10: {"title": "Goal setting", "caption": "Dream big, work hard 🚀"}
}

@app.get("/posts")
def view_post(limit : int = None):
    return list(text_post.values())[:limit]

@app.get("/posts/{id}")
def view_post_by_id(id:int) -> postresponse:
    if id not in text_post.keys():
        raise HTTPException(status_code=404, detail="post not found")
    return text_post.get(id)

@app.post("/posts")
def create_post(post:postcreate) -> postresponse:
    new_post = {"title":post.title, "caption":post.caption}
    text_post[max(text_post.keys())+1]=new_post
    return new_post
