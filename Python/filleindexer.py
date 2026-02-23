from pathlib import Path
import pickle
import os

JARVIS = '\033[96m' # Cyan
USER = '\033[92m'   # Green
SYSTEM = '\033[93m' # Yellow
RESET = '\033[0m'

all_drives = os.listdrives() # Lists all available drives on the system (Windows)
master_list = [] # This will hold all folder paths from all drives
print("Available drives:", all_drives)


#indexes each of the drives then writes it to the master list before adding it to the .pkl index file
for drive in all_drives:
    print(f"Indexing drive {drive}...")
    try:
        drive_folders = [str(p) for p in Path(drive).rglob('*') if p.is_dir()] # Recursively find all folders in the drive
        master_list.extend(drive_folders) # Add the drive's folders to the master list
        print(f"Indexed {len(drive_folders)} folders in drive {drive}.")
    except Exception as e:
        print(f"Error indexing drive {drive}, skipping: {e}")

with open("folder_index.pkl", "wb") as f:
    pickle.dump(master_list, f) # Save the master list to a .pkl file for later searching

print(f"Indexing complete. Total folders indexed: {len(master_list)}. Saved to folder_index.pkl.")