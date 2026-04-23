import moviepy.video.fx.all as vfx # Loop (başa sarma) efekti için eklendi

# ... (create_word_clip fonksiyonu aynı kalacak) ...

def video_montaj_ve_render(word_timings):
    print(f"🎬 Montaj ve RTX Render başlıyor...")
    ses = None; video_ham = None; final_video = None
    try:
        if not os.path.exists(SES_DOSYASI) or os.path.getsize(SES_DOSYASI) < 1000:
            print("❌ Ses dosyası bozuk, render iptal."); return

        ses = AudioFileClip(SES_DOSYASI)
        video_ham = VideoFileClip(FRAGMAN_DOSYASI)
        
        start_cut = 10
        if video_ham.duration < 15: start_cut = 0
        
        # --- KESİLME SORUNU ÇÖZÜMÜ ---
        video_cut = video_ham.subclip(start_cut, video_ham.duration)
        if video_cut.duration < ses.duration:
            # İndirilen video sesten kısaysa, videoyu sese eşitlenene kadar döngüye al
            video_cut = video_cut.fx(vfx.loop, duration=ses.duration)
        else:
            video_cut = video_cut.subclip(0, ses.duration)
            
        target_w = int(video_cut.h * 9 / 16)
        video_cropped = crop(video_cut, width=target_w, height=video_cut.h, x_center=video_cut.w/2, y_center=video_cut.h/2)
        
        clips = [video_cropped]
        for timing in word_timings:
            if timing['start'] < video_cropped.duration:
                t_end = min(timing['end'], video_cropped.duration)
                if t_end > timing['start']:
                    clips.append(create_word_clip(timing['word'], timing['start'], t_end, video_cut.h))
        
        final_video = CompositeVideoClip(clips).set_audio(ses)
        final_video.write_videofile(CIKTI_DOSYASI, fps=30, codec="h264_nvenc", audio_codec="aac", threads=8, logger=None)
        print(f"🚀 [BAŞARILI] Video hazır: {CIKTI_DOSYASI}")
    except Exception as e:
        print(f"❌ Render Hatası: {e}")
    finally:
        if ses: ses.close()
        if video_ham: video_ham.close()
        if final_video: final_video.close()