import requests
import os
import yt_dlp
from config import TMDB_API_KEY, HAFIZA_DOSYASI, FRAGMAN_DOSYASI

def get_new_movie():
    url = f"https://api.themoviedb.org/3/movie/popular?api_key={TMDB_API_KEY}&language=tr-TR&page=1"
    filmler = requests.get(url).json().get('results', [])
    
    if not os.path.exists(HAFIZA_DOSYASI): 
        open(HAFIZA_DOSYASI, 'w').close()
        
    with open(HAFIZA_DOSYASI, 'r') as f: 
        islenenler = f.read().splitlines()
    
    film = next((f for f in filmler if str(f['id']) not in islenenler), None)
    return film

def mark_movie_done(film_id):
    with open(HAFIZA_DOSYASI, 'a') as f: 
        f.write(str(film_id) + "\n")

def download_trailer(f_adi, o_adi):
    if os.path.exists(FRAGMAN_DOSYASI): os.remove(FRAGMAN_DOSYASI)
        
    # En yüksek kaliteyi (1080p veya üstü) bulmaya zorluyoruz
    ydl_opts = {
        'format': 'bestvideo[height>=1080][ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best', 
        'outtmpl': FRAGMAN_DOSYASI, 
        'noplaylist': True, 
        'quiet': True
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try: 
            ydl.download([f"ytsearch1:{o_adi} official trailer 1080p"])
        except: 
            ydl.download([f"ytsearch1:{f_adi} fragman HD"])
            
    return FRAGMAN_DOSYASI