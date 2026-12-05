# Shared encode profile so every lesson piece can be concatenated with -c copy.
VENC="-c:v libx264 -preset medium -crf 23 -profile:v high -pix_fmt yuv420p -r 25 -g 50 -video_track_timescale 12800"
AENC="-c:a aac -b:a 160k -ar 48000 -ac 2"
