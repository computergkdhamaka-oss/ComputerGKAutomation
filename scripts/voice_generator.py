import asyncio
import edge_tts

VOICE = "hi-IN-SwaraNeural"

with open(
"quiz_script.txt",
"r",
encoding="utf-8"
) as f:
 text = f.read()

print("\n===== SCRIPT PREVIEW =====")
print(text[:300])
print("==========================\n")

async def main():


 communicate = edge_tts.Communicate(
    text=text,
    voice=VOICE,
    rate="+15%"
)

 await communicate.save(
    "quiz_voice.mp3"
)

print("Natural Hindi voice created successfully!")


asyncio.run(main())
