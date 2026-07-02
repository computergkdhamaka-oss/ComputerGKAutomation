import json
import gspread
import random

gc = gspread.service_account(
    filename="tribal-pillar-435708-j7-0edbe52c536e.json"
)

sheet = gc.open_by_key(
    "1qHzZ-l-n7dNPFKgm76JNl17G96HUbLzHiA4AJClxQFc"
)

worksheet = sheet.sheet1
rows = worksheet.get_all_records()

import os

used_file = "used_questions.json"

if os.path.exists(used_file):
    with open(used_file, "r", encoding="utf-8") as f:
        used_questions = json.load(f)
else:
    used_questions = []

available_questions = [
    q for q in rows
    if q["Question"] not in used_questions
]

# Agar remaining questions 5 se kam hain
# to history reset kar do

if len(available_questions) < 5:
    used_questions = []
    available_questions = rows

questions = random.sample(
    available_questions,
    5
)

# Save newly used questions

used_questions.extend(
    [q["Question"] for q in questions]
)

with open(
    used_file,
    "w",
    encoding="utf-8"
) as f:
    json.dump(
        used_questions,
        f,
        ensure_ascii=False,
        indent=2
    )
# Save selected questions
with open("selected_questions.json", "w", encoding="utf-8") as f:
    json.dump(questions, f, ensure_ascii=False, indent=2)

for q in questions:
    print(q)

question_names = [
    "Pehla",
    "Dusra",
    "Tisra",
    "Chautha",
    "Panchvan"
]

script_text = ""

for i, q in enumerate(questions):

    script_text += f"{question_names[i]} sawaal.\n\n"
    script_text += f"{q['Question']}\n\n"

    script_text += f"A. {q['A']}\n"
    script_text += f"B. {q['B']}\n"
    script_text += f"C. {q['C']}\n"
    script_text += f"D. {q['D']}\n\n"

    script_text += f"Sahi jawab hai {q['Ans.']}.\n\n"

with open("quiz_script.txt", "w", encoding="utf-8") as f:
    f.write(script_text)

print("quiz_script.txt successfully created!")