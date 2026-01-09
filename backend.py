# from fastapi import FastAPI
# from transformers import pipeline

# app = FastAPI()

# # Load Hugging Face model locally
# generator = pipeline("text-generation", model="gpt2")

# @app.get("/")
# def root():
#     return {"message": "Hugging Face GPT-2 app is running"}

# @app.post("/generate")
# def generate_text(prompt: str):
#     result = generator(
#         prompt,
#         max_new_tokens=30,
#         truncation=True
#     )
#     return result
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from transformers import pipeline

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

generator = pipeline("text-generation", model="gpt2")

@app.get("/")
def root():
    return {"message": "Backend is running"}

@app.post("/generate")
def generate_text(prompt: str):
    result = generator(
        prompt,
        max_new_tokens=30,
        truncation=True
    )
    return result

