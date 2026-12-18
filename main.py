import os
import cv2
import yt_dlp

youtube_url = "https://www.youtube.com/watch?v=OxYhCy9M-x8&list=PLxM8jKVqYOFQZ9ppD0jHJhwcSmSfJZdMd&index=8"  # YouTube linki
video_dir = "indirilen_videolar"                          # Videonun ineceği klasör
output_dir = "cikarilan_fotolar"                          # Fotoların kaydedileceği klasör
interval_seconds = 2                                      # Kaç saniyede bir foto alınacağı
os.makedirs(video_dir, exist_ok=True)
os.makedirs(output_dir, exist_ok=True)

ydl_opts = {
    "format": (
        "bestvideo[ext=mp4][vcodec^=avc1][height<=1080]/"
        "bestvideo[ext=mp4][height<=1080]/"
        "best[ext=mp4][height<=1080]/"
        "best[height<=1080]"
    ),
    "outtmpl": os.path.join(video_dir, "%(id)s.%(ext)s"),
    "noplaylist": True,
    "quiet": True,
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(youtube_url, download=True)
    video_path = ydl.prepare_filename(info)
    video_id = info.get("id", "video")
cap = cv2.VideoCapture(video_path)
if not cap.isOpened():
    raise RuntimeError(f"Video açılamadı: {video_path}")
fps = cap.get(cv2.CAP_PROP_FPS)
if fps <= 0:
    cap.release()
    raise RuntimeError("Videonun FPS değeri okunamadı.")

step = max(1, round(fps * interval_seconds))
frame_idx = 0
saved_count = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break

    if frame_idx % step == 0:
        filename = os.path.join(output_dir, f"{video_id}_{saved_count + 1:04d}.jpg")
        if cv2.imwrite(filename, frame):
            saved_count += 1

    frame_idx += 1

cap.release()
print(f"Tamamlandı: {saved_count} foto kaydedildi -> {output_dir}")