import edge_tts
import os
from faster_whisper import WhisperModel

async def create_audio_and_timings(metin, dosya_adi):
    print(f"🎙️ [SES] Ahmet'in sesi oluşturuluyor...")
    if not metin or len(metin) < 5:
        metin = "Bu filmi kesinlikle izlemelisiniz, detaylar fragmanda."
    
    # 1. SADECE SESİ OLUŞTUR (Zamanlamayı Edge-TTS'den beklemiyoruz)
    communicate = edge_tts.Communicate(metin, "tr-TR-AhmetNeural")
    
    if os.path.exists(dosya_adi): 
        os.remove(dosya_adi)
        
    await communicate.save(dosya_adi)
    
    if not os.path.exists(dosya_adi) or os.path.getsize(dosya_adi) < 100:
        raise Exception("Ses dosyası oluşturulamadı!")

    print("🧠 [YAPAY ZEKA] OpenAI Whisper devrede! RTX gücüyle kelimeler salisesine kadar analiz ediliyor...")
    
    # 2. WHISPER İLE KUSURSUZ ZAMANLAMA ÇIKAR
    # "base" modeli hem çok hızlıdır hem de kelime senkronu için fazlasıyla yeterlidir.
    model = WhisperModel("base", device="cpu", compute_type="int8")    
    # word_timestamps=True sayesinde kelimeleri tek tek koparıyoruz
    segments, info = model.transcribe(dosya_adi, word_timestamps=True, language="tr")
    
    word_timings = []
    for segment in segments:
        for word in segment.words:
            # Sadece geçerli kelimeleri al
            temiz_kelime = word.word.strip()
            if temiz_kelime:
                word_timings.append({
                    "word": temiz_kelime,
                    "start": word.start,
                    "end": word.end
                })
                
    print(f"✅ [BAŞARILI] Whisper {len(word_timings)} kelimenin zamanlamasını kusursuz şekilde çıkardı!")
    return word_timings