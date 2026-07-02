import json
import os

with open(
    "selected_questions.json",
    "r",
    encoding="utf-8"
) as f:
    questions = json.load(f)

with open(
    "../templates/question_template.html",
    "r",
    encoding="utf-8"
) as f:
    template = f.read()

os.makedirs(
    "../temp/html",
    exist_ok=True
)

for i, q in enumerate(questions, start=1):

    html = template

    html = html.replace(
        "{{QUESTION}}",
        str(q["Question"])
    )

    html = html.replace(
        "{{A}}",
        str(q["A"])
    )

    html = html.replace(
        "{{B}}",
        str(q["B"])
    )

    html = html.replace(
        "{{C}}",
        str(q["C"])
    )

    html = html.replace(
        "{{D}}",
        str(q["D"])
    )

    with open(
        f"../temp/html/q{i}.html",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(html)

    print(f"Created q{i}.html")

print("HTML files created successfully!")