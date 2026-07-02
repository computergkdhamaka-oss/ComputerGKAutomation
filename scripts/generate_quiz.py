import subprocess
import sys

steps = [
    ("Fetching Questions", "test_sheet.py"),
    ("Generating Audio", "voice_generator.py"),
    ("Generating Images", "generate_images.py"),
    ("Creating Video", "generate_video.py")
]

for i, (title, file) in enumerate(steps, start=1):
    print(f"\nStep {i}/4 - {title}...")

    result = subprocess.run(["python", file])

    if result.returncode != 0:
        print(f"\nERROR in {file}")
        sys.exit(1)

print("\nFinal Quiz Video Created Successfully!")

print("Step 5/5 - Uploading To YouTube...")
subprocess.run(["python", "youtube_upload.py"])