
import os
from datetime import datetime, timedelta

start_date = datetime.today().date()
print("Start Date:", start_date)

date = '31-12-2026'
end_date = datetime.strptime(date, '%d-%m-%Y').date()
print("End Date:", end_date)

base_dir = r"C:\Users\kishankumar.nayi\Desktop\DateTime"
os.makedirs(base_dir, exist_ok=True)

current_date = start_date
folder_count = 0

while current_date <= end_date:
    folder_name = current_date.strftime('%d%m%Y')
    folder_path = os.path.join(base_dir, folder_name)
    os.makedirs(folder_path, exist_ok=True)

    # file content with current time
    timestamp = datetime.now().strftime('%d-%m-%Y %H:%M:%S')
    file_content = f"File was created at {timestamp}"

    # create files
    for ext in ['txt', 'json', 'py']:
        file_path = os.path.join(folder_path, f'{folder_name}.{ext}')
        with open(file_path, "w", encoding='utf-8') as f:
            f.write(file_content)

    folder_count += 1
    current_date += timedelta(days=1)

print(f"Folders created: {folder_count}")
print(f"Folder and files created successfully inside '{base_dir}'")
