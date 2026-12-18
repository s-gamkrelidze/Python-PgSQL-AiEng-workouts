
from httpx2 import head

from practicing.client.ai_review import request_review, review_after_run


# Task 1 — Log File Creator (Easy)
# Goal: Practice creating, writing, and appending to files.

# Create a script that:
# 1. Creates a folder called logs.
# 2. Creates application.log.
# 3. Writes 5 log entries.
# 4. Appends 3 additional entries without deleting existing content.
# 5. Reads and prints the entire file.
# Example output file:
# 2026-12-18 INFO Application started
# 2026-12-18 INFO Database connected
# 2026-12-18 ERROR Connection timeout


'''
import os
from pathlib import Path

folder_path = Path(__file__).resolve().parents[3] / "data" 
folder_path.mkdir(parents=True, exist_ok=True)
file_path = folder_path / "test_file.txt"
file_path.touch(exist_ok=True)


for i in range(10):
    
    with open(file_path, 'a', encoding='utf-8-sig') as f:
        f.write(f"log num: {i};\n")

print(file_path.read_text())

'''



# Requirements: Use with open().
# Task 2 — Log Analyzer (Easy–Medium)
# Goal: Read and process files.

# Create a script that reads application.log and:
# 1. Counts total lines.
# 2. Counts INFO, WARNING, and ERROR entries.
# 3. Extracts all ERROR messages.
# 4. Saves the extracted errors into errors.log.
# Expected output:
# Total entries: 100
# INFO: 70
# WARNING: 20
# ERROR: 10
# Errors saved to errors.log


# import os 
# from pathlib import Path

# folder_path = Path(__file__).resolve().parents[3] / "data" 
# folder_path.mkdir(parents=True, exist_ok=True)

# file_path = folder_path / "test_file.txt"

# info_logs = folder_path / "info.logs"
# info_logs.touch(exist_ok=True)

# with open(file_path, 'r') as f:
#     line = [line.strip() for line in f]

#     line_count = sum(1 for ln in line if ln.endswith(";"))
#     info_count = sum(1 for ln in line if "info" in ln.lower())


#     print(f"line count: {line_count}")
#     print(f"INFO count {info_count}")

#     with open(info_logs, "a") as fa:
#         [fa.write(f'{ln}\n') for ln in line if "info" in ln.lower()]
    


# Requirement: Don't load the entire file into memory. Process it line by line.
# Task 3 — Automatic File Organizer (Medium)
# Goal: Practice filesystem automation.

# Create a folder containing different file types:
# downloads/
#     report.pdf
#     image.png
#     data.csv
#     model.py
#     config.json
#     notes.txt


# Write a script that automatically organizes files:
# downloads/
#     documents/
#         report.pdf
#         notes.txt
#     images/
#         image.png
#     data/
#         data.csv
#     code/
#         model.py
#     configs/
#         config.json


# Requirements:
# - Use pathlib.
# - Create directories automatically.
# - Move files based on extensions.
# - Don't overwrite files if a filename already exists.

# from pathlib import Path

# read_file = ["txt", "pdf", "word", ]
# visual_file = ["png", "jpg"]
# data_file = ["json", "csv", "xlx"]
# code_file = ["py", "html", "css"]

# folder_glob_path = Path(r"C:\Users\Shalva\Desktop\test")

# for type in [read_file, visual_file, data_file, code_file]:
#      for fil in type: 
#         print(fil)  
#         files_path = Path(folder_glob_path / f"test.{fil}" )
#         files_path.touch(exist_ok=True)

#         print(files_path)



# import shutil
# from pathlib import Path

# EXTENSIONS = {
#     "read": {"txt", "pdf", "docx", "doc"},
#     "visual": {"png", "jpg", "jpeg"},
#     "data": {"json", "csv", "xlsx", "xls"},
#     "code": {"py", "html", "css"},
# }

# folder_glob_path = Path(r"C:\Users\Shalva\Desktop\test")


# for item in folder_glob_path.iterdir():

#     for exten, end_with in EXTENSIONS.items():

#         if item.suffix.strip(".") in end_with:

#             destination = Path(folder_glob_path / exten)
#             destination.mkdir(exist_ok=True)
#             shutil.move(item,destination / item.name)
#             print("file moved {item}")



# Task 4 — CSV Data Processor (Medium–Hard)
# Goal: Practice handling structured data.

# Create server_metrics.csv:
# timestamp,cpu,memory
# 12:00,45,60
# 12:01,90,75
# 12:02,30,55
# 12:03,95,88
# 12:04,70,65


# Write a script that:
# 1. Reads the CSV.
# 2. Finds average CPU and memory usage.
# 3. Finds records where CPU exceeds 80%.
# 4. Saves those records into high_usage.csv.
# 5. Creates summary.txt containing average values.
# Expected summary:
# Average CPU: 66%
# Average Memory: 68.6%
# High CPU records: 2


import pandas as pd
from pathlib import Path
import numpy as np

folder= Path(r"C:\Users\Shalva\Desktop\machine_learnings\ai_engenering\practicing\data")


destination = Path(folder / "cevece.csv")

data = pd.read_csv(destination, header=0)

print(data.columns)

print(f"Average cpu {np.max(data["cpu"])}")




# Requirements: Use Python's csv module. Don't use Pandas.
# Task 5 — Automated Log Rotation (Hard)
# Goal: Simulate a basic production log-management system.

# Create a script that monitors an application log and rotates it when it exceeds a specified size.

# Requirements:
# 1. Create application.log.
# 2. Append new log entries.
# 3. When the file exceeds 1 KB:
#    - Rename it to application_YYYYMMDD_HHMMSS.log.
#    - Create a fresh application.log.
# 4. Compress rotated logs into .zip archives.
# 5. Keep only the latest 5 rotated archives.
# 6. Delete older archives automatically.
# Expected structure:
# logs/
#     application.log
#     archives/
#         application_20261218_120000.zip
#         application_20261218_121000.zip


# Requirements:
# - Use pathlib, zipfile, and datetime.
# - Handle missing directories.
# - Avoid deleting the active log.
# - Use functions to separate responsibilities.
# Recommended order
# Task	Main skill	Difficulty
# 1	Read / write / append	Easy
# 2	Reading and filtering	Easy
# 3	File and directory operations	Medium
# 4	CSV processing	Medium
# 5	Automation and log rotation	Hard