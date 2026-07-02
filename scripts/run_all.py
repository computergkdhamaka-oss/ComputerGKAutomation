import subprocess

print("Step 1: Questions Fetching...")
subprocess.run(["python", "test_sheet.py"])

print("Step 2: HTML Creating...")
subprocess.run(["python", "generate_images_html.py"])

print("Step 3: PNG Creating...")
subprocess.run(["python", "render_html.py"])

print("Step 4: Voice Creating...")
subprocess.run(["python", "voice_generator.py"])

print("Step 5: Video Creating...")
subprocess.run(["python", "generate_video.py"])

print("Step 6: Uploading To YouTube...")
subprocess.run(["python", "youtube_upload.py"])

print("All Done!")