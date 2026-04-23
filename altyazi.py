import os
from moviepy.config import change_settings

# ImageMagick ayarı (Senin bilgisayarında sorunsuz çalışan motor)
change_settings({"IMAGEMAGICK_BINARY": r"C:\Program Files\ImageMagick-7.1.2-Q16-HDRI\magick.exe"})
from moviepy.editor import TextClip

def capcut_stili_altyazi_olustur(word_timings, video_duration, video_h):
    print(f"✍️ [ALTYAZI] Kelimeler estetik fontla 2'li gruplar halinde hazırlanıyor...")
    clips = []

    # 1. KELİMELERİ GRUPLA (CHUNKING SİSTEMİ)
    chunks = []
    grup_boyutu = 2 # Burayı 3 yaparsan 3'erli çıkar
    
    # Sadece temiz kelimeleri al (noktalama işaretlerini es geçmiyoruz ki anlam bozulmasın)
    temiz_timings = []
    for t in word_timings:
        word = t['word'].strip()
        if word:
            temiz_timings.append({'word': word, 'start': t['start'], 'end': t['end']})

    for i in range(0, len(temiz_timings), grup_boyutu):
        grup = temiz_timings[i:i+grup_boyutu]
        if not grup:
            continue
        
        # Kelimeleri birleştir, başlangıç ve bitiş zamanlarını hesapla
        metin = " ".join([k['word'] for k in grup])
        start_t = grup[0]['start']
        end_t = grup[-1]['end'] + 0.1 # Okuma payı
        
        chunks.append({'text': metin, 'start': start_t, 'end': min(end_t, video_duration)})

    # 2. VİDEOYA BASMA
    for chunk in chunks:
        start_t = chunk['start']
        end_t = chunk['end']

        if start_t < video_duration and end_t > start_t:
            try:
                # YENİ TASARIM BURADA
                txt_clip = TextClip(chunk['text'].upper(), 
                                    fontsize=100,           # Gruplu olduğu için hafif küçülttük
                                    font='Impact',          # TikTok'un en şık ve net fontu
                                    color='white',          # Bembeyaz yazı
                                    stroke_color='black',   # Patlayan siyah dış hat
                                    stroke_width=10,
                                    method='caption',       # Yanlardan taşarsa otomatik alt satıra indirir
                                    size=(950, None),       # Kutu genişliği (Ekrana tam otursun diye)
                                    align='center')
                
                # Ekranın tam ortası değil, ortanın altı (Yüksekliğin %70'ine denk gelen piksel)
                y_pozisyonu = video_h * 0.70
                
                txt_clip = txt_clip.set_position(('center', y_pozisyonu)).set_start(start_t).set_end(end_t)
                clips.append(txt_clip)
            except Exception as e:
                print(f"Atlanan grup ({chunk['text']}): {e}")

    print(f"✍️ [ALTYAZI] {len(clips)} gruplu altyazı katmanı başarıyla hazırlandı!")
    return clips