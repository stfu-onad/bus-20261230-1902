import os

sentence = (
    "Look, I saw you waving, but seat 9 had already pulled my cord "
    "twice as a joke, and at three minutes behind the 8:14 timetable "
    "I was not stopping for what looked like his encore."
)

output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_directory, exist_ok=True)
with open(
    os.path.join(output_directory, "entry.txt"), "w", encoding="utf-8"
) as entry:
    entry.write(sentence)
