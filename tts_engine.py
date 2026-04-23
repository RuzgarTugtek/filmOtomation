import edge_tts
import os

async def create_audio_and_timings(metin, dosya_adi):
    print(f"🎙️ Seslendiriliyor ve zaman kodları çıkarılıyor...")
    if not metin or len(metin) < 5:
        metin = "Bu filmi kesinlikle izlemelisiniz, detaylar fragmanda."
    
    word_timings = []
    communicate = edge_tts.Communicate(metin, "tr-TR-AhmetNeural")
    
    if os.path.exists(dosya_adi): 
        os.remove(dosya_adi)
    
    with open(dosya_adi, "wb") as file:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                file.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                start_t = chunk["offset"] / 10000000.0
                duration_t = chunk["duration"] / 10000000.0
                word_timings.append({
                    "word": chunk["text"],
                    "start": start_t,
                    "end": start_t + duration_t
                })
    
    # Kelimeler arası boşlukları doldur
    for i in range(len(word_timings) - 1):
        if word_timings[i]["end"] < word_timings[i+1]["start"]:
            word_timings[i]["end"] = word_timings[i+1]["start"]
    
    if not os.path.exists(dosya_adi) or os.path.getsize(dosya_adi) < 100:
        raise Exception("Ses dosyası oluşturulamadı veya boş!")
        
    return word_timings