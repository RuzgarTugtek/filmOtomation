import asyncio
import time
import os
from config import SES_DOSYASI, FRAGMAN_DOSYASI
from scraper import get_new_movie, download_trailer, mark_movie_done
from ai_engine import generate_script
from tts_engine import create_audio_and_timings
from video_engine import video_montaj_ve_render

def master_otomasyon():
    print("\n" + "="*50 + "\n🤖 TIKTOK OTOMASYON (MODÜLER) BAŞLADI\n" + "="*50)
    try:
        # 1. Film Seç
        film = get_new_movie()
        if not film: 
            print("❌ Yeni film yok.")
            return 

        print(f"🎬 Seçilen: {film['title']}")
        
        # 2. Senaryo Yaz (Gemini -> Groq -> Orijinal Özet)
        senaryo = generate_script(film['title'], film.get('overview', ''))
        
        # 3. Sesi ve Altyazı Zamanlamalarını Çıkar (Tüm kelime zamanları değişkene atılır)
        loop = asyncio.get_event_loop()
        word_timings = loop.run_until_complete(create_audio_and_timings(senaryo, SES_DOSYASI))
        
        time.sleep(1) # Windows dosya kilitlenme koruması

        # 4. Fragman İndir
        download_trailer(film['title'], film.get('original_title', ''))
        
        # 5. Kurgula ve Renderla (Zamanları paslıyoruz)
        video_montaj_ve_render(word_timings)

        # 6. Temizlik ve Kayıt
        try:
            if os.path.exists(SES_DOSYASI): os.remove(SES_DOSYASI)
            if os.path.exists(FRAGMAN_DOSYASI): os.remove(FRAGMAN_DOSYASI)
            mark_movie_done(film['id'])
        except: 
            pass
        
        print("\n🎉 OTONOM SİSTEM DÖNGÜSÜNÜ TAMAMLADI!")

    except Exception as e: 
        print(f"\n❌ ÇÖKTÜ: {e}")

if __name__ == "__main__":
    master_otomasyon()