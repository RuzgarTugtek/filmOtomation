import requests
from config import GEMINI_API_KEY, GROQ_API_KEY

def generate_script(film_title, fallback_overview):
    # AI'a filmin internetteki orijinal konusunu da veriyoruz ki ne hakkında olduğunu bilsin
    prompt = f"Sen profesyonel bir sinema eleştirmenisin. '{film_title}' filmi için TikTok'ta paylaşılacak, yaklaşık 40-50 saniye sürecek akıcı ve merak uyandırıcı bir inceleme metni yaz. \nFilmin konusu şu: {fallback_overview}\nSadece seslendirilecek metni ver, başlık veya emoji ekleme."
    
    # 1. Gemini Deneme
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
        res = requests.post(url, json={"contents": [{"parts":[{"text": prompt}]}]}, timeout=15).json()
        senaryo = res['candidates'][0]['content']['parts'][0]['text'].strip()
        print("✅ Gemini Başarılı.")
        return senaryo
    except Exception as e: 
        print(f"⚠️ Gemini Hatası: API yanıt vermedi veya kota doldu.")

    # 2. Groq Deneme
    try:
        headers = {"Authorization": f"Bearer {GROQ_API_KEY}"}
        payload = {"model": "llama-3.1-70b-versatile", "messages": [{"role": "user", "content": prompt}]}
        res = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=payload, timeout=15).json()
        senaryo = res['choices'][0]['message']['content'].strip()
        print("✅ Groq Başarılı.")
        return senaryo
    except Exception as e: 
        print(f"⚠️ Groq Hatası: API yanıt vermedi.")

    # 3. Plan C: İnternetten Çekilen Orijinal Özet
    print("🔥 Plan C Devrede: İnternetten orijinal özet çekiliyor.")
    if fallback_overview and len(fallback_overview) > 20:
        return f"{film_title} kesinlikle şans vermeniz gereken bir yapım. Hikayeye gelirsek: {fallback_overview} Filmin tamamı ve daha fazlası için bizi takip etmeyi unutmayın!"
    else:
        return f"{film_title}, sinema dünyasında dikkat çeken yapımlardan biri. Bu eşsiz hikayeyi ve görsel şöleni kaçırmamanızı tavsiye ederim."