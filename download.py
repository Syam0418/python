import yt_dlp

url = input("Enter playlist URL: ")

ydl_opts = {
    'format': 'best',
    'outtmpl': '%(playlist_title)s/%(title)s.%(ext)s',
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])