import os
import re
import shutil

# directory where this script is
current_directory = os.path.dirname(os.path.abspath(__file__))

# only consider folders named dayXX, sorted by their number
day_numbers = sorted(
    int(m.group(1))
    for f in os.listdir(current_directory)
    if os.path.isdir(os.path.join(current_directory, f))
    and (m := re.fullmatch(r"day(\d{2})", f))
)

next_number = day_numbers[-1] + 1 if day_numbers else 1
new_folder_name = f"day{next_number:02d}"
new_folder_path = os.path.join(current_directory, new_folder_name)

if day_numbers:
    last_folder_path = os.path.join(current_directory, f"day{day_numbers[-1]:02d}")
    # copy the previous folder but leave out puzzle data (input/example)
    shutil.copytree(
        last_folder_path,
        new_folder_path,
        ignore=shutil.ignore_patterns("input*.txt", "example*.txt", "__pycache__"),
    )
else:
    os.makedirs(new_folder_path)

# create empty data files to fill in
for name in ("input.txt", "example.txt"):
    open(os.path.join(new_folder_path, name), "a").close()

print("Created", new_folder_name)
