import asyncio
import time
import os
from config import SES_DOSYASI, FRAGMAN_DOSYASI
from scraper import get_new_movie, download_trailer, mark_movie_done
from ai_engine import generate_script
from tts_engine import create_audio_and_timings
from video_engine import video_montaj_ve_render

def master_otomasyon():
    print("\n" + "="*50 + "\n🤖 TIKTOK OTOMASYON (V2 - PRO) BAŞLADI\n" + "="*50)
    try:
        film = get_new_movie()
        if not film: 
            print("❌ Yeni film yok."); return 
        print(f"🎬 Seçilen Film: {film['title']}")
        
        senaryo = generate_script(film['title'], film.get('overview', ''))
        
        loop = asyncio.get_event_loop()
        word_timings = loop.run_until_complete(create_audio_and_timings(senaryo, SES_DOSYASI))
        time.sleep(1) 

        download_trailer(film['title'], film.get('original_title', ''))
        
        # Filmin adını da gönderiyoruz ki çıktıya yazsın
        video_montaj_ve_render(word_timings, film['title'])

        try:
            if os.path.exists(SES_DOSYASI): os.remove(SES_DOSYASI)
            if os.path.exists(FRAGMAN_DOSYASI): os.remove(FRAGMAN_DOSYASI)
            mark_movie_done(film['id'])
        except: pass
        
        print("\n🎉 İŞLEM TAMAM! OUTPUT KLASÖRÜNÜ KONTROL ET!")

    except Exception as e: 
        print(f"\n❌ SİSTEM ÇÖKTÜ: {e}")

if __name__ == "__main__":
    master_otomasyon()