from datetime import datetime
from moviepy import *
import os

images = [
    "../temp/q1.png",
    "../temp/q2.png",
    "../temp/q3.png",
    "../temp/q4.png",
    "../temp/q5.png"
]

audio = AudioFileClip("quiz_voice.mp3")
audio = audio.with_volume_scaled(2.0)

audio_duration = audio.duration
per_image_duration = audio_duration / len(images)

clips = []

for img in images:

    print("Using:", img)

    clip = (
        ImageClip(img)
        .with_duration(per_image_duration)
        .resized(
            lambda t: 1 + 0.08 * (t / per_image_duration)
        )
    )

    clips.append(clip)

video = concatenate_videoclips(
    clips,
    method="compose"
)

video = video.with_audio(audio)

os.makedirs("../output", exist_ok=True)

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

output_file = f"../output/quiz_{timestamp}.mp4"

video.write_videofile(
    output_file,
    fps=30,
    codec="libx264",
    audio_codec="aac"
)

print("Video Created Successfully!")
print(f"Saved as: {output_file}")