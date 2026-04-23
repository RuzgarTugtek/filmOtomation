import requests
from config import GEMINI_API_KEY, GROQ_API_KEY

def generate_script(film_title, fallback_overview):
    prompt = f"""Sen viral videolar üreten bir Türk TikToker'sın. '{film_title}' filmi için ortalama 45 saniye sürecek bir özet metni yaz. 
    KURALLAR:
    1. DİL: KESİNLİKLE %100 KUSURSUZ TÜRKÇE OLMALI. İngilizce veya devrik cümle kullanma. Tıpkı bir Türk gibi doğal ve akıcı konuş.
    2. İZLEYİCİYİ YAKALA: İlk cümlede filmin adını hemen verme, merak uyandır. (Örn: "Bu film size kafayı yedirtecek...")
    3. Konuyu sıkıcı bir şekilde değil, en can alıcı yerinden anlat.
    4. Metnin sonunda 'Filmin adı: {film_title}' de ve takip etmelerini iste.
    5. SADECE METNİ VER: Başlık, emoji veya 'Tamam, işte metin:' gibi giriş cümleleri yazma.
    Filmin Orijinal Konusu: {fallback_overview}"""

    # 1. Groq (Çok daha hızlı ve akıllı model)
    try:
        headers = {"Authorization": f"Bearer {GROQ_API_KEY}"}
        payload = {"model": "llama-3.3-70b-versatile", "messages": [{"role": "user", "content": prompt}]}
        res = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=payload, timeout=15).json()
        senaryo = res['choices'][0]['message']['content'].strip()
        if len(senaryo) > 50:
            print("✅ Groq Başarılı (Kusursuz Türkçe).")
            return senaryo
    except: 
        print("⚠️ Groq Hatası.")

    # 2. Gemini Deneme
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
        res = requests.post(url, json={"contents": [{"parts":[{"text": prompt}]}]}, timeout=15).json()
        senaryo = res['candidates'][0]['content']['parts'][0]['text'].strip()
        if len(senaryo) > 50:
            print("✅ Gemini Başarılı.")
            return senaryo
    except: 
        print("⚠️ Gemini Hatası.")

    # 3. Plan C (Akıllı Geri Dönüş)
    print("🔥 Plan C Devrede: Orijinal özet dinamikleştiriliyor.")
    if fallback_overview and len(fallback_overview) > 20:
        return f"Bugün size izlerken ekrana kilitleneceğiniz bir filmden bahsedeceğim. Hikayemiz şöyle başlıyor: {fallback_overview} Daha fazla film önerisi için takipte kalın! Bu arada filmin adı: {film_title}."
    else:
        return f"{film_title}... Sinema dünyasında uzun süre konuşulan ve mutlaka izleme listenizde olması gereken bir yapım. Görsel şöleni ve hikayesiyle sizi içine çekecek. Daha fazlası için takip edin!"