from fastapi import FastAPI
from routers import blog_router

app=FastAPI()

app.include_router(blog_router.router)

@app.get('/')
def read_root():
    return "Server us up and running"

# @app.get('/blogs')
# def get_blogs():
#     return {"hello":"Welcome"}