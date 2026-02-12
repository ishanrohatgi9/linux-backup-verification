import os
import time
from datetime import datetime

BACKUP_FILE_PATH = "sample_backup/backup_file.tar.gz"
MAX_BACKUP_AGE_HOURS = 24  # Backup must not be older than 24 hours

def check_file_exists(path):
    if os.path.exists(path):
        print("Backup file exists.")
        return True
    else:
        print("Backup file does NOT exist.")
        return False

def check_file_size(path):
    size = os.path.getsize(path)
    if size > 0:
        print(f"Backup file size is valid ({size} bytes).")
        return True
    else:
        print("Backup file is empty.")
        return False

def check_backup_age(path):
    file_mod_time = os.path.getmtime(path)
    current_time = time.time()

    age_in_hours = (current_time - file_mod_time) / 3600

    if age_in_hours <= MAX_BACKUP_AGE_HOURS:
        print(f"Backup is recent ({age_in_hours:.2f} hours old).")
        return True
    else:
        print(f"Backup is too old ({age_in_hours:.2f} hours old).")
        return False

if __name__ == "__main__":
    print("Starting Backup Verification...\n")

    if check_file_exists(BACKUP_FILE_PATH):
        check_file_size(BACKUP_FILE_PATH)
        check_backup_age(BACKUP_FILE_PATH)

    print("\nBackup verification completed.")
