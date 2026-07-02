from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from glob import glob
import os
import json

# =========================
# Load YouTube Credentials
# =========================

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload"
]

creds = Credentials.from_authorized_user_file(
    "token.json",
    SCOPES
)

youtube = build(
    "youtube",
    "v3",
    credentials=creds
)

# =========================
# Find Latest Video
# =========================

video_files = glob("../output/*.mp4")

if not video_files:
    print("No video found in output folder!")
    exit()

latest_video = max(
    video_files,
    key=os.path.getctime
)

print("\nLatest video selected:")
print(latest_video)

# =========================
# Dynamic Title
# =========================

try:
    with open(
        "selected_questions.json",
        "r",
        encoding="utf-8"
    ) as f:
        questions = json.load(f)

    first_question = questions[0]["Question"]

except:
    first_question = "Computer GK Quiz"

title = f"{first_question} | Computer GK Quiz #Shorts"

# =========================
# Description
# =========================

description = """
Computer GK Quiz #Shorts

Daily Computer GK Questions
Useful for:
✔ CCC
✔ O Level
✔ Competitive Exams
✔ General Knowledge

Like 👍
Share 🔁
Subscribe 🔔

#ComputerGK
#GKQuiz
#Shorts
"""

# =========================
# Upload Request
# =========================

request_body = {
    "snippet": {
        "title": title,
        "description": description,
        "tags": [
            "computer gk",
            "computer quiz",
            "gk quiz",
            "computer awareness",
            "computer knowledge",
            "ccc exam",
            "o level",
            "shorts",
            "viral quiz"
        ],
        "categoryId": "27"
    },
    "status": {
        "privacyStatus": "public"
    }
}

media = MediaFileUpload(
    latest_video,
    resumable=True
)

request = youtube.videos().insert(
    part="snippet,status",
    body=request_body,
    media_body=media
)

response = request.execute()

print("\nUPLOAD SUCCESSFUL!")
print("VIDEO ID:", response["id"])
print("TITLE:", title)


video_id = response["id"]

thumbnail_file = "../temp/q1.png"

if os.path.exists(thumbnail_file):

    youtube.thumbnails().set(
        videoId=video_id,
        media_body=MediaFileUpload(thumbnail_file)
    ).execute()

    print("Thumbnail Uploaded Successfully!")

else:
    print("Thumbnail file not found!")