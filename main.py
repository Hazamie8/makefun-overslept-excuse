import os

LINE = "I set 12 alarms, snoozed them in my dream, and woke up applauding my own punctuality."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
