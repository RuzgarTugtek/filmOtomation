import os
import time
from moviepy.editor import VideoFileClip, AudioFileClip, CompositeVideoClip
from moviepy.video.fx.all import crop
import moviepy.video.fx.all as vfx
from config import SES_DOSYASI, FRAGMAN_DOSYASI
from altyazi import capcut_stili_altyazi_olustur

def video_montaj_ve_render(word_timings, film_title):
    print(f"🎬 [VİDEO] Montaj ve RTX Render başlıyor...")
    ses = None; video_ham = None; final_video = None
    try:
        ses = AudioFileClip(SES_DOSYASI)
        video_ham = VideoFileClip(FRAGMAN_DOSYASI)
        
        video_cut = video_ham.subclip(0, video_ham.duration)
        if video_cut.duration < ses.duration:
            video_cut = video_cut.fx(vfx.loop, duration=ses.duration)
        else:
            video_cut = video_cut.subclip(0, ses.duration)
            
        target_w = int(video_cut.h * 9 / 16)
        video_cropped = crop(video_cut, width=target_w, height=video_cut.h, x_center=video_cut.w/2, y_center=video_cut.h/2)
        
        # DEĞİŞİKLİK BURADA: Yazıların konumunu ayarlamak için video yüksekliğini (video_cropped.h) gönderdik
        altyazi_klipleri = capcut_stili_altyazi_olustur(word_timings, video_cropped.duration, video_cropped.h)
        
        clips = [video_cropped] + altyazi_klipleri
        final_video = CompositeVideoClip(clips).set_audio(ses)
        
        temiz_isim = "".join([c for c in film_title if c.isalpha() or c.isdigit()]).rstrip()
        zaman = int(time.time())
        cikti_dosyasi = f"output/{temiz_isim}_{zaman}.mp4"
        
        final_video.write_videofile(cikti_dosyasi, fps=30, codec="h264_nvenc", audio_codec="aac", threads=8, logger=None)
        print(f"🚀 [BAŞARILI] Video oluşturuldu: {cikti_dosyasi}")
        
    except Exception as e:
        print(f"❌ Render Hatası: {e}")
    finally:
        if ses: ses.close()
        if video_ham: video_ham.close()
        if final_video: final_video.close()