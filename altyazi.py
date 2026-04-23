import os
from moviepy.config import change_settings

# Senin bilgisayarında çalışan o efsane ImageMagick motorunu tekrar devreye sokuyoruz
change_settings({"IMAGEMAGICK_BINARY": r"C:\Program Files\ImageMagick-7.1.2-Q16-HDRI\magick.exe"})
from moviepy.editor import TextClip

def capcut_stili_altyazi_olustur(word_timings, video_duration):
    print(f"✍️ [ALTYAZI] Ses analiz edildi, {len(word_timings)} kelime ekrana basılacak...")
    clips = []

    for timing in word_timings:
        word = timing['word'].strip()
        # Virgül, nokta gibi renderı bozan işaretleri temizle
        word = "".join([c for c in word if c.isalnum() or c in "ÇçĞğIıİiÖöŞşÜü"])
        if not word: 
            continue

        start_t = timing['start']
        # Kelimenin okunabilirliği artsın diye ekranda kalma süresini çok hafif uzatıyoruz
        end_t = min(timing['end'] + 0.15, video_duration)

        if start_t < video_duration and end_t > start_t:
            try:
                # HORMOZİ / CAPCUT STİLİ BURADA YARATILIYOR
                txt_clip = TextClip(word.upper(), 
                                    fontsize=140,            # Devasa TikTok boyutu
                                    font='Arial-Bold',       # Kalın ve net font
                                    color='#FFE800',         # CapCut Sarısı
                                    stroke_color='black',    # Siyah dış hat
                                    stroke_width=12)         # Kalın çerçeve
                
                # Ekranın tam göbeğine milisaniyelik yerleştirme
                txt_clip = txt_clip.set_position(('center', 'center')).set_start(start_t).set_end(end_t)
                clips.append(txt_clip)
            except Exception as e:
                print(f"Atlanan kelime ({word}): {e}")

    print(f"✍️ [ALTYAZI] {len(clips)} kelimelik görsel katman başarıyla hazırlandı!")
    return clips