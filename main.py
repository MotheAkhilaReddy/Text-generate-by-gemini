import os
from fastapi import FastAPI,HTTPException
from dotenv import load_dotenv
import google.generativeai as genai
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
#configuare .env
load_dotenv()
app = FastAPI()
#middleware
app.add_middleware(CORSMiddleware,
                   allow_origins=["*"],
                   allow_methods=["*"]
                   )
#static files
app.mount("/static",StaticFiles(directory="static"),name="static")
generative_config = {
    "temperature":1.2,
    "max_output_tokens":50
}
#genai config

api_key = os.getenv("GEMINI_API_KEy")
if not api_key:
    print("Api key is not working")

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-flash-latest",generation_config=generative_config)
@app.post("/")
async def quote_generate():
    try:
        prompt=("what is python")
        response = model.generate_content(prompt)
        if not response:
            raise ValueError("Gemini return empty response")
        return {"quote":response.text}
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))