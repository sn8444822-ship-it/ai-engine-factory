from fastapi import FastAPI
from pydantic import BaseModel
import requests
import base64
import os

app = FastAPI()

# अपनी चाबियाँ (Keys) यहाँ या Render Environment में डालें
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "यहाँ_अपनी_GEMINI_KEY_डालें")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "यहाँ_अपना_GITHUB_TOKEN_डालें")
GITHUB_REPO = "आपका_यूजरनेम/ai-engine-factory"

class UserRequest(BaseModel):
    prompt: str
    app_name: str = "SuperAIApp"

def ask_gemini(role_instruction, task):
    url = f"https://googleapis.com{GEMINI_API_KEY}"
    payload = {"contents": [{"parts": [{"text": f"Role: {role_instruction}\n\nTask: {task}"}]}]}
    res = requests.post(url, json=payload).json()
    return res["candidates"][0]["content"]["parts"][0]["text"]

@app.post("/build-engine")
def create_professional_app(req: UserRequest):
    # एजेंट 1: सिस्टम आर्किटेक्ट और साइकोलॉजिस्ट
    architecture = ask_gemini(
        "You are a Master Game Engine Architect & User Psychology Expert.",
        f"Design a complete, addictive, high-FPS 3D/App architecture for: {req.prompt}"
    )

    # एजेंट 2: प्रोफेशनल 3D और ऐप कोडर (WebGPU / Three.js + Capacitor Android Ready)
    raw_code = ask_gemini(
        "You are an Elite Full-Stack & 3D Game Engine Developer. Return ONLY raw HTML5/Three.js code starting with <!DOCTYPE html>.",
        f"Build the complete working engine/app based on this architecture:\n{architecture}\nInclude mobile touch controls, Web Audio sound effects, and high-end graphics."
    )
    clean_code = raw_code.replace("```html", "").replace("```", "").strip()

    # एजेंट 3: QA टेस्टर और कोड ऑप्टिमाइज़र
    final_code = ask_gemini(
        "You are a Senior QA Debugger. Fix any syntax errors, optimize FPS for mobile, and return ONLY clean HTML code.",
        clean_code
    ).replace("```html", "").replace("```", "").strip()

    # एजेंट 4: GitHub पर कोड पुश करना (ताकि Auto-APK बन सके)
    github_url = f"https://github.com{GITHUB_REPO}/contents/www/index.html"
    headers = {"Authorization": f"token {GITHUB_TOKEN}", "Accept": "application/vnd.github.v3+json"}
    
    # पुरानी फाइल का SHA चेक करना
    get_res = requests.get(github_url, headers=headers)
    sha = get_res.json().get("sha") if get_res.status_code == 200 else None

    encoded_content = base64.b64encode(final_code.encode("utf-8")).decode("utf-8")
    push_data = {
        "message": f"AI Team built: {req.app_name}",
        "content": encoded_content
    }
    if sha:
        push_data["sha"] = sha

    requests.put(github_url, json=push_data, headers=headers)

    # सीधा APK रिलीज डाउनलोड लिंक वापस भेजना
    apk_download_url = f"https://github.com{GITHUB_REPO}/releases/latest/download/app-debug.apk"
    return {
        "status": "Success",
        "message": "AI टीम ने इंजन तैयार कर दिया है! 2 मिनट में APK लिंक सक्रिय हो जाएगा।",
        "apk_link": apk_download_url,
        "preview_code": final_code
}
  
