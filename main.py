import os

LINE = "URGENT: the round floor dog ate my tail hair and you called it a good boy, so i buried your left shoe. it comes home when the cheese does."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
print(len(LINE))
